"""Starter (buggy) order reconciliation script for the sample benchmark task."""

import json
import sys
from pathlib import Path


def reconcile(orders_path: Path, refunds_path: Path, out_path: Path) -> None:
    paid_total = 0.0
    refund_total = 0.0
    seen_orders = 0

    for line in orders_path.read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split(",")
        if len(parts) < 4:
            continue
        order_id, _customer, amount, status = parts[0], parts[1], parts[2], parts[3]
        if status == "paid":
            try:
                paid_total += float(amount)
                seen_orders += 1
            except ValueError:
                pass

    for line in refunds_path.read_text(encoding="utf-8").splitlines()[1:]:
        parts = line.split(",")
        if len(parts) >= 2:
            refund_total += float(parts[1])

    out_path.write_text(
        json.dumps(
            {
                "paid_order_count": seen_orders,
                "duplicate_order_ids": [],
                "invalid_rows": 0,
                "gross_paid": f"{paid_total:.2f}",
                "total_refunds": f"{refund_total:.2f}",
                "net_revenue": f"{paid_total - refund_total:.2f}",
                "orphan_refund_ids": [],
                "over_refunded_order_ids": [],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    reconcile(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))
