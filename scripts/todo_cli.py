"""Persistent CLI todo manager with priorities and due dates."""
import json
import sys
from datetime import date
from pathlib import Path

DATA = Path.home() / '.todos.json'


def load() -> list:
    return json.loads(DATA.read_text()) if DATA.exists() else []


def save(todos: list) -> None:
    DATA.write_text(json.dumps(todos, indent=2))


def add(title: str, priority: str = 'medium', due: str = '') -> None:
    todos = load()
    todos.append({
        'id': max((t['id'] for t in todos), default=0) + 1,
        'title': title,
        'priority': priority,
        'due': due,
        'done': False,
        'created': str(date.today()),
    })
    save(todos)
    print(f"Added: [{priority.upper()}] {title}")


def done(todo_id: int) -> None:
    todos = load()
    for t in todos:
        if t['id'] == todo_id:
            t['done'] = True
            save(todos)
            print(f"Done: {t['title']}")
            return
    print(f"ID {todo_id} not found.")


def remove(todo_id: int) -> None:
    todos = load()
    todos = [t for t in todos if t['id'] != todo_id]
    save(todos)
    print(f"Removed #{todo_id}")


def list_todos(show_all: bool = False) -> None:
    todos = load()
    visible = todos if show_all else [t for t in todos if not t['done']]
    if not visible:
        print("No todos found. Add one with: todo.py add \"Task name\"")
        return

    COLORS = {'high': '\033[91m', 'medium': '\033[93m', 'low': '\033[92m', 'reset': '\033[0m'}
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    visible.sort(key=lambda t: priority_order.get(t.get('priority', 'medium'), 1))

    print(f"\n{'#':<4} {'Priority':<10} {'Status':<8} {'Due':<12} Title")
    print('─' * 60)
    for t in visible:
        status = '✓' if t['done'] else '○'
        color = COLORS.get(t['priority'], '')
        print(f"{t['id']:<4} {color}{t['priority']:<10}{COLORS['reset']} {status:<8} {t.get('due', ''):<12} {t['title']}")
    print()


USAGE = """
Usage:
  todo.py add "Task"              — Add a task (default: medium priority)
  todo.py add "Task" high         — Add with priority (high/medium/low)
  todo.py done <id>               — Mark as done
  todo.py rm <id>                 — Remove a task
  todo.py list                    — Show pending todos
  todo.py list all                — Show all todos
"""

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        print(USAGE)
    elif args[0] == 'add' and len(args) >= 2:
        priority = args[2] if len(args) > 2 and args[2] in ('high', 'medium', 'low') else 'medium'
        due = args[3] if len(args) > 3 else ''
        add(args[1], priority, due)
    elif args[0] == 'done' and len(args) == 2:
        done(int(args[1]))
    elif args[0] == 'rm' and len(args) == 2:
        remove(int(args[1]))
    elif args[0] == 'list':
        list_todos(show_all='all' in args)
    else:
        print(USAGE)
