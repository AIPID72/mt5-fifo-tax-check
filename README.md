# Chronological Decimal FIFO Trade Tax Checker (Python)

A zero-dependency Python 3.8+ CLI utility that matches closed trades chronologically using strict First-In, First-Out (FIFO) queues and exact `Decimal` arithmetic.

## Key Features

- **Strict Chronological FIFO:** Matches Long and Short openings across partial closes in exact timestamp order.
- **Pro-Rata Fee Allocation:** Splits opening and closing commissions and swaps proportionally across partial lots without penny drift.
- **Zero-Diff Reconciliation Proof:** Verifies that realized fees plus open inventory carry fees equal total input fees (`Reconciliation Diff: 0.00`).
- **JSON Ledger Export:** Pass `--json` to inspect every closed FIFO lot and remaining open inventory lot.

## Quick Start

```bash
python fifo_check.py sample_trades.csv
```

JSON output:

```bash
python fifo_check.py sample_trades.csv --json
```

## Full Offline Tax & Prop Payout Ledger for Windows

Need native MetaTrader 5 HTML, MetaTrader 4 Statement (EN/ES/DE/RU), and cTrader CSV parsing with an embedded daily ECB and Federal Reserve H.10 FX dataset (2015-01-02 to 2026-12-02), separated Prop Firm payout and reset fee tracking, and a 7-tab CPA Excel workbook?

![MT4/MT5/cTrader Tax FIFO & Prop Payout Ledger](preview_fifo_reconciliation.png)

| Edition | Cost | Scope | Link |
| :--- | :--- | :--- | :--- |
| **This CLI (`fifo_check.py`)** | Free (MIT) | Generic CSV FIFO matcher in `Decimal`, partial fills, `0.00` reconciliation proof | Included in this repo |
| **Windows Desktop App (`MT4/MT5/cTrader Tax FIFO & Prop Payout Ledger`)** | Freemium | Native MT5/MT4/cTrader parsers, offline ECB/Fed FX rates (EUR/USD/GBP/CAD/AUD), Prop payouts, 7-tab `.xlsx` + `.pdf` | [Microsoft Store](https://apps.microsoft.com/detail/9NVSWJXGX051) / [Gumroad Free](https://aipid.gumroad.com/l/tradetax-ledger-free) |
