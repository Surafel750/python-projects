"""CLI expense tracker — add, view, and summarize daily expenses."""
import json
import sys
from pathlib import Path
from datetime import date

DATA_FILE = Path.home() / '.expenses.json'


def load() -> list:
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return []


def save(data: list) -> None:
    DATA_FILE.write_text(json.dumps(data, indent=2))


def add(amount: float, category: str, note: str = '') -> None:
    data = load()
    data.append({
        'date': str(date.today()),
        'amount': amount,
        'category': category,
        'note': note,
    })
    save(data)
    print(f"Added: ${amount:.2f} [{category}] {note}")


def summary() -> None:
    data = load()
    if not data:
        print("No expenses recorded yet.")
        return

    totals: dict[str, float] = {}
    for entry in data:
        totals[entry['category']] = totals.get(entry['category'], 0) + entry['amount']

    print("\n=== Expense Summary ===")
    for cat, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {cat:<20} ${total:.2f}")
    print(f"\n  {'TOTAL':<20} ${sum(totals.values()):.2f}")


def list_all() -> None:
    data = load()
    for e in data[-10:]:
        print(f"  {e['date']}  ${e['amount']:.2f}  [{e['category']}]  {e['note']}")


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'add' and len(sys.argv) >= 4:
        add(float(sys.argv[2]), sys.argv[3], ' '.join(sys.argv[4:]))
    elif cmd == 'summary':
        summary()
    else:
        list_all()
