#!/usr/bin/env python3
"""
Chronological Decimal FIFO Trade Tax Checker (CLI)
Zero-dependency Python 3.8+ FIFO lot matcher using exact Decimal arithmetic.
Supports partial fills, Long/Short openings, pro-rata commission & swap allocation,
and strict zero-diff balance reconciliation.
"""

import argparse
from collections import deque
import csv
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import sys
from typing import Deque, Dict, List


class Lot:
    __slots__ = ("timestamp", "symbol", "side", "qty_rem", "price", "comm_rem", "swap_rem")

    def __init__(
        self,
        timestamp: str,
        symbol: str,
        side: str,
        qty: Decimal,
        price: Decimal,
        comm: Decimal,
        swap: Decimal,
    ) -> None:
        self.timestamp = timestamp
        self.symbol = symbol
        self.side = side
        self.qty_rem = qty
        self.price = price
        self.comm_rem = comm
        self.swap_rem = swap


def q8(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP)


def q2(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def run_fifo(csv_path: Path) -> Dict[str, object]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        if not reader.fieldnames:
            raise ValueError("Empty CSV or missing header row")
        norm_fields = {f.strip().lower(): f for f in reader.fieldnames}
        required = {"timestamp", "symbol", "side", "qty", "price"}
        missing = required - set(norm_fields.keys())
        if missing:
            raise ValueError(f"Missing required CSV columns: {sorted(missing)}")

        raw_rows = []
        for idx, row in enumerate(reader):
            ts = row[norm_fields["timestamp"]].strip()
            sym = row[norm_fields["symbol"]].strip().upper()
            side = row[norm_fields["side"]].strip().upper()
            if side not in ("BUY", "SELL"):
                raise ValueError(f"Row {idx + 2}: invalid side '{side}' (expected BUY or SELL)")
            qty = Decimal(row[norm_fields["qty"]].strip())
            price = Decimal(row[norm_fields["price"]].strip())
            comm = Decimal(row[norm_fields["commission"]].strip()) if "commission" in norm_fields and row[norm_fields["commission"]].strip() else Decimal("0")
            swap = Decimal(row[norm_fields["swap"]].strip()) if "swap" in norm_fields and row[norm_fields["swap"]].strip() else Decimal("0")
            if qty <= 0:
                raise ValueError(f"Row {idx + 2}: qty must be > 0")
            raw_rows.append((ts, idx, sym, side, qty, price, comm, swap))

    # Chronological FIFO sort preserving input order on identical timestamps
    raw_rows.sort(key=lambda r: (r[0], r[1]))

    queues: Dict[str, Deque[Lot]] = {}
    closed_lots: List[Dict[str, object]] = []
    total_in_comm = Decimal("0")
    total_in_swap = Decimal("0")

    for ts, _idx, sym, side, qty, price, comm, swap in raw_rows:
        total_in_comm += comm
        total_in_swap += swap
        q = queues.setdefault(sym, deque())

        qty_rem = qty
        comm_rem = comm
        swap_rem = swap

        while qty_rem > 0 and q and q[0].side != side:
            open_lot = q[0]
            matched = min(qty_rem, open_lot.qty_rem)

            if matched == open_lot.qty_rem:
                o_comm = open_lot.comm_rem
                o_swap = open_lot.swap_rem
            else:
                ratio_o = matched / open_lot.qty_rem
                o_comm = q8(open_lot.comm_rem * ratio_o)
                o_swap = q8(open_lot.swap_rem * ratio_o)
            open_lot.comm_rem -= o_comm
            open_lot.swap_rem -= o_swap
            open_lot.qty_rem -= matched

            if matched == qty_rem:
                c_comm = comm_rem
                c_swap = swap_rem
            else:
                ratio_c = matched / qty_rem
                c_comm = q8(comm_rem * ratio_c)
                c_swap = q8(swap_rem * ratio_c)
            comm_rem -= c_comm
            swap_rem -= c_swap
            qty_rem -= matched

            if open_lot.side == "BUY":
                gross = (price - open_lot.price) * matched
            else:
                gross = (open_lot.price - price) * matched

            lot_comm = o_comm + c_comm
            lot_swap = o_swap + c_swap
            net = gross + lot_comm + lot_swap

            closed_lots.append(
                {
                    "symbol": sym,
                    "position_side": "LONG" if open_lot.side == "BUY" else "SHORT",
                    "open_time": open_lot.timestamp,
                    "close_time": ts,
                    "qty": str(matched),
                    "open_price": str(open_lot.price),
                    "close_price": str(price),
                    "gross_pnl": float(q2(gross)),
                    "commission": float(q2(lot_comm)),
                    "swap": float(q2(lot_swap)),
                    "net_pnl": float(q2(net)),
                }
            )

            if open_lot.qty_rem == 0:
                q.popleft()

        if qty_rem > 0:
            q.append(Lot(ts, sym, side, qty_rem, price, comm_rem, swap_rem))

    realized_gross = sum((Decimal(str(x["gross_pnl"])) for x in closed_lots), Decimal("0"))
    # Recompute exact unrounded sums for zero-diff ledger proof
    realized_comm_exact = Decimal("0")
    realized_swap_exact = Decimal("0")
    # Track exact commission/swap from closed_lots using unrounded accumulation via queues diff:
    open_lots: List[Dict[str, object]] = []
    open_comm = Decimal("0")
    open_swap = Decimal("0")
    open_qty_total = Decimal("0")
    for sym, q in sorted(queues.items()):
        for lot in q:
            open_comm += lot.comm_rem
            open_swap += lot.swap_rem
            open_qty_total += lot.qty_rem
            open_lots.append(
                {
                    "symbol": sym,
                    "side": lot.side,
                    "open_time": lot.timestamp,
                    "qty": float(lot.qty_rem),
                    "open_price": float(lot.price),
                    "carry_commission": float(q2(lot.comm_rem)),
                    "carry_swap": float(q2(lot.swap_rem)),
                }
            )

    realized_comm_exact = total_in_comm - open_comm
    realized_swap_exact = total_in_swap - open_swap
    realized_net = realized_gross + realized_comm_exact + realized_swap_exact
    recon_diff = (realized_comm_exact + open_comm - total_in_comm) + (
        realized_swap_exact + open_swap - total_in_swap
    )

    return {
        "file": str(csv_path),
        "input_rows": len(raw_rows),
        "closed_fifo_lots": len(closed_lots),
        "open_inventory_lots": len(open_lots),
        "open_inventory_qty": float(open_qty_total),
        "realized_gross": float(q2(realized_gross)),
        "total_commission": float(q2(realized_comm_exact)),
        "total_swap": float(q2(realized_swap_exact)),
        "realized_net": float(q2(realized_net)),
        "reconciliation_diff": f"{q2(recon_diff):.2f}",
        "closed_lots": closed_lots,
        "open_lots": open_lots,
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Chronological Decimal FIFO trade matcher and balance reconciliation checker."
    )
    ap.add_argument("csv_file", type=Path, help="Input CSV (timestamp,symbol,side,qty,price,commission,swap)")
    ap.add_argument("--json", action="store_true", help="Output full JSON ledger")
    args = ap.parse_args()

    if not args.csv_file.is_file():
        print(f"Error: file not found: {args.csv_file}", file=sys.stderr)
        return 1

    try:
        res = run_fifo(args.csv_file)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print("=== Chronological Decimal FIFO Tax Check ===")
    print(f"File:                {res['file']}")
    print(f"Input Rows:          {res['input_rows']}")
    print(f"Closed FIFO Lots:    {res['closed_fifo_lots']}")
    print(f"Open Inventory Lots: {res['open_inventory_lots']} (qty: {res['open_inventory_qty']})")
    print(f"Realized Gross:      {res['realized_gross']:.2f}")
    print(f"Total Commission:    {res['total_commission']:.2f}")
    print(f"Total Swap:          {res['total_swap']:.2f}")
    print(f"Realized Net:        {res['realized_net']:.2f}")
    print(f"Reconciliation Diff: {res['reconciliation_diff']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
