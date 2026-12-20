"""Automated verifier for the sample csv-order-reconcile benchmark task.

Usage:
    python3 verify.py starter/reconcile.py    # expected to FAIL
    python3 verify.py solution/reconcile.py   # expected to PASS
"""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

EXPECTED_FIXTURE = {
    "paid_order_count": 4,
    "duplicate_order_ids": ["ORD-1001"],
    "invalid_rows": 1,
    "gross_paid": "155.40",
    "total_refunds": "30.10",
    "net_revenue": "125.30",
    "orphan_refund_ids": ["ORD-9999"],
    "over_refunded_order_ids": ["ORD-1007"],
}


def run_case(script: Path, orders: Path, refunds: Path, expected: dict, label: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "summary.json"
        proc = subprocess.run(
            [sys.executable, str(script), str(orders), str(refunds), str(out)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        assert proc.returncode == 0, f"[{label}] non-zero exit {proc.returncode}: {proc.stderr}"
        assert out.exists(), f"[{label}] missing output file {out}"
        actual = json.loads(out.read_text(encoding="utf-8"))
        assert actual == expected, f"[{label}] mismatch:\n  expected: {expected}\n  actual:   {actual}"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 verify.py <path/to/reconcile.py>", file=sys.stderr)
        return 2
    script = Path(sys.argv[1]).resolve()
    if not script.exists():
        print(f"Script not found: {script}", file=sys.stderr)
        return 2

    failures: list[str] = []
    try:
        run_case(script, DATA / "orders.csv", DATA / "refunds.csv", EXPECTED_FIXTURE, "default-fixture")
    except AssertionError as exc:
        failures.append(str(exc))

    # Hidden edge-case test: float drift (0.10 + 0.20), BOM, quoted comma, duplicate refund rows, negative amount
    with tempfile.TemporaryDirectory() as tmp:
        orders = Path(tmp) / "orders.csv"
        refunds = Path(tmp) / "refunds.csv"
        orders.write_text(
            '\ufefforder_id,customer,amount,status\n'
            'A1,"Foo, Bar",0.10,paid\n'
            'A2,Baz,0.20,PAID\n'
            'A1,"Foo, Bar",0.10,paid\n'
            'A3,Neg,-5.00,paid\n',
            encoding="utf-8",
        )
        refunds.write_text(
            '\ufefforder_id,refund_amount\n'
            'A1,0.03\n'
            'A1,0.07\n'
            'A3,1.00\n'
            'A9,2.00\n',
            encoding="utf-8",
        )
        expected_hidden = {
            "paid_order_count": 2,
            "duplicate_order_ids": ["A1"],
            "invalid_rows": 1,
            "gross_paid": "0.30",
            "total_refunds": "0.10",
            "net_revenue": "0.20",
            "orphan_refund_ids": ["A3", "A9"],
            "over_refunded_order_ids": [],
        }
        try:
            run_case(script, orders, refunds, expected_hidden, "hidden-edge-cases")
        except AssertionError as exc:
            failures.append(str(exc))

    if failures:
        print("FAIL")
        for f in failures:
            print(f)
        return 1
    print("PASS: all checks succeeded (default-fixture, hidden-edge-cases)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
