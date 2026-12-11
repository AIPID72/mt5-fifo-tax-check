# Chronological Decimal FIFO Trade Tax Checker (Python)

A zero-dependency Python 3.8+ CLI utility that matches closed trades chronologically using strict First-In, First-Out (FIFO) queues and exact `Decimal` arithmetic.

## Key Features

![Chronological Decimal FIFO Trade Tax Checker Demo](assets/demo_fifo_tax_check.gif)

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

## AI Agent Skills (Agensi.io)

- **Creator Storefront:** [AIPID on Agensi.io](https://www.agensi.io/creators/aipid)
- **Related Live Skills:** [Trading Strategy Overfitting & DSR Validator (`$0`)](https://www.agensi.io/skills/trading-strategy-overfitting-dsr-validator) | [MT5 Backtest ECN Auditor (`$12`)](https://www.agensi.io/skills/mt5-backtest-ecn-auditor) | [Python AI-Code Security & AST Forensic Gate (`$7`)](https://www.agensi.io/skills/python-ai-code-security-ast-forensic-gate)

## Full Offline Tax & Prop Payout Ledger + Windows Suite (Microsoft Store Live `5/5`)

Need native MetaTrader 5 HTML, MetaTrader 4 Statement (EN/ES/DE/RU), and cTrader CSV parsing with an embedded daily ECB and Federal Reserve H.10 FX dataset (2015-01-02 to 2026-12-02), separated Prop Firm payout and reset fee tracking, and a 7-tab CPA Excel workbook?

![MT4/MT5/cTrader Tax FIFO & Prop Payout Ledger](preview_fifo_reconciliation.png)

- **Web Utilities Hub (`100%` Client-Side):** [mt5-forensics-tools.pages.dev](https://mt5-forensics-tools.pages.dev)

| Windows Offline Utility (by AIPID) | Microsoft Store (Live) | Gumroad Free |
| :--- | :--- | :--- |
| **MT4/MT5/cTrader Tax FIFO & Prop Payout Ledger** | [Microsoft Store (`9NVSWJXGX051`)](https://apps.microsoft.com/detail/9NVSWJXGX051) | [Gumroad](https://aipid.gumroad.com/l/tradetax-ledger-free) |
| **MT5/MT4 Backtest & Portfolio Forensics** | [Microsoft Store (`9P76PR240BHM`)](https://apps.microsoft.com/detail/9P76PR240BHM) | [Gumroad](https://aipid.gumroad.com/l/aipid-forensics-free) |
| **PDF Bank Statement to XLSX & QBO Offline** | [Microsoft Store (`9P7ZL1J95X1X`)](https://apps.microsoft.com/detail/9P7ZL1J95X1X) | [Gumroad](https://aipid.gumroad.com/l/statement-reconcile-free) |
| **Futures Backtest & Prop Firm Evaluator** | [Microsoft Store (`9NP8DQZ70T4V`)](https://apps.microsoft.com/detail/9NP8DQZ70T4V) | [Gumroad](https://aipid.gumroad.com/l/tv-futures-prop-free) |
| **DemoForge Offline** | [Microsoft Store (`9P4XTPWSZ0N5`)](https://apps.microsoft.com/detail/9P4XTPWSZ0N5) | [Gumroad](https://aipid.gumroad.com/l/demoforge-offline-free) |

## Recommended GitHub Topics SEO

`agent-skills`, `claude-code`, `fifo`, `trading-tax`, `metatrader5`, `prop-firm`, `python`

## Feedback, Broken Formats & Ratings

- **Report a broken MT5/MT4 HTML or cTrader/Prop CSV:** Open a [Broken Format Issue](.github/ISSUE_TEMPLATE/broken_format.md) with the sanitized header row (no account numbers) or a [Feature Request](.github/ISSUE_TEMPLATE/feature_request.md).
- **Found this useful?** Star this repository so other quants can find it, and if you use the Windows offline utility (**MT4/MT5/cTrader Tax FIFO & Prop Payout Ledger**), an honest rating on [Microsoft Store (`9NVSWJXGX051`)](https://apps.microsoft.com/detail/9NVSWJXGX051) helps guide the next release.
- **Windows Terminal Install (WinGet / Microsoft Store):** `winget install 9NVSWJXGX051 --source msstore`
