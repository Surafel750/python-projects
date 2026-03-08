"""Analyze CSV files — statistics, summaries, and column insights."""
import csv
import sys
import statistics
from pathlib import Path
from collections import Counter


def load_csv(path: str) -> tuple[list[str], list[dict]]:
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        return reader.fieldnames or [], rows


def is_numeric(values: list[str]) -> bool:
    try:
        [float(v) for v in values if v]
        return True
    except ValueError:
        return False


def analyze(path: str) -> None:
    headers, rows = load_csv(path)
    print(f"\n📊 CSV Analysis: {Path(path).name}")
    print(f"   Rows: {len(rows)}  |  Columns: {len(headers)}\n")

    for col in headers:
        values = [row[col] for row in rows if row.get(col, '').strip()]
        missing = len(rows) - len(values)
        print(f"  ── {col}")
        print(f"     Non-null: {len(values)}  |  Missing: {missing}")

        if is_numeric(values):
            nums = [float(v) for v in values]
            print(f"     Min: {min(nums):.2f}  Max: {max(nums):.2f}  Mean: {statistics.mean(nums):.2f}  Std: {statistics.stdev(nums):.2f}")
        else:
            top = Counter(values).most_common(5)
            print(f"     Top values: {', '.join(f'{v}({c})' for v, c in top)}")
        print()


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: csv_analyzer.py <file.csv>")
        sys.exit(1)
    analyze(sys.argv[1])
