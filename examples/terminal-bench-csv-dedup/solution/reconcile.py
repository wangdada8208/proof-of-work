"""Reference solution: exact Decimal CSV reconciliation using Python stdlib only."""

import csv
import json
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CENT = Decimal("0.01")


def fmt(value: Decimal) -> str:
    return str(value.quantize(CENT, rounding=ROUND_HALF_UP))


def parse_money(raw: str) -> Decimal | None:
    text = raw.strip()
    if not text:
        return None
    try:
        amount = Decimal(text)
    except InvalidOperation:
        return None
    if amount < Decimal("0"):
        return None
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def reconcile(orders_path: Path, refunds_path: Path, out_path: Path) -> None:
    paid_orders: dict[str, Decimal] = {}
    seen_ids: set[str] = set()
    duplicate_ids: set[str] = set()
    invalid_rows = 0

    with orders_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            order_id = (row.get("order_id") or "").strip()
            status = (row.get("status") or "").strip().lower()
            amount = parse_money(row.get("amount") or "")
            if not order_id or not status or amount is None:
                invalid_rows += 1
                continue
            if order_id in seen_ids:
                duplicate_ids.add(order_id)
                continue
            seen_ids.add(order_id)
            if status == "paid":
                paid_orders[order_id] = amount

    refunds_by_order: dict[str, Decimal] = {}
    orphan_ids: set[str] = set()

    with refunds_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            order_id = (row.get("order_id") or "").strip()
            amount = parse_money(row.get("refund_amount") or "")
            if not order_id or amount is None:
                invalid_rows += 1
                continue
            if order_id not in paid_orders:
                orphan_ids.add(order_id)
                continue
            refunds_by_order[order_id] = refunds_by_order.get(order_id, Decimal("0.00")) + amount

    gross_paid = sum(paid_orders.values(), Decimal("0.00"))
    applied_refunds = Decimal("0.00")
    over_refunded_ids: set[str] = set()

    for order_id, refunded in refunds_by_order.items():
        cap = paid_orders[order_id]
        if refunded > cap:
            over_refunded_ids.add(order_id)
            applied_refunds += cap
        else:
            applied_refunds += refunded

    result = {
        "paid_order_count": len(paid_orders),
        "duplicate_order_ids": sorted(duplicate_ids),
        "invalid_rows": invalid_rows,
        "gross_paid": fmt(gross_paid),
        "total_refunds": fmt(applied_refunds),
        "net_revenue": fmt(gross_paid - applied_refunds),
        "orphan_refund_ids": sorted(orphan_ids),
        "over_refunded_order_ids": sorted(over_refunded_ids),
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python3 reconcile.py <orders.csv> <refunds.csv> <summary.json>")
    reconcile(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
