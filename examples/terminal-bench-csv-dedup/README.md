# Sample Task: `csv-order-reconcile`

A self-contained, Python stdlib-only benchmark task sample demonstrating task design, realistic edge cases, a buggy starter script, a reference solution, and a deterministic automated verifier.

## Prompt

Fix `reconcile.py` so it reads `orders.csv` and `refunds.csv` and writes exact cent-accurate reconciliation totals to `summary.json`:

```bash
python3 reconcile.py <orders.csv> <refunds.csv> <summary.json>
```

## Rules / Acceptance Criteria

1. Handle UTF-8 BOM headers, quoted commas (e.g. `"Acme, Inc."`), and whitespace padding.
2. Parse currency amounts with exact decimal arithmetic (`Decimal`, rounded half-up to 2 decimal places — no float drift).
3. Treat rows with missing required fields or invalid/negative amounts as invalid: increment `invalid_rows` and ignore them.
4. Deduplicate orders by `order_id` (keep the first valid occurrence; record duplicates in sorted `duplicate_order_ids`).
5. Count only orders whose normalized status is `paid` in `paid_order_count` and `gross_paid`.
6. Match refunds against valid `paid` order IDs:
   - Sum multiple refunds for the same order ID.
   - Ignore refunds without a matching `paid` order and list them in sorted `orphan_refund_ids`.
   - Cap applied refund per order at that order's paid amount; record exceeded orders in sorted `over_refunded_order_ids`.
7. Write JSON with keys:
   `paid_order_count`, `duplicate_order_ids`, `invalid_rows`, `gross_paid`, `total_refunds`, `net_revenue`, `orphan_refund_ids`, `over_refunded_order_ids`.
8. Standard library only (no third-party packages).

## Verification

```bash
# Buggy starter must fail:
python3 verify.py starter/reconcile.py

# Reference solution must pass both default fixture and hidden edge cases:
python3 verify.py solution/reconcile.py
```
