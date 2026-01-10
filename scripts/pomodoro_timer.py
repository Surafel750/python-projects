"""Terminal Pomodoro timer with work/break cycles and session tracking."""
import time
import sys
import signal
from datetime import datetime

WORK_MINUTES = 25
SHORT_BREAK = 5
LONG_BREAK = 15
SESSIONS_BEFORE_LONG = 4

completed = 0


def countdown(minutes: int, label: str) -> None:
    total = minutes * 60
    for remaining in range(total, -1, -1):
        mins, secs = divmod(remaining, 60)
        bar_len = 30
        filled = int(bar_len * (total - remaining) / total)
        bar = '█' * filled + '░' * (bar_len - filled)
        sys.stdout.write(f"\r  {label}: [{bar}] {mins:02d}:{secs:02d} ")
        sys.stdout.flush()
        time.sleep(1)
    print()


def beep(times: int = 3) -> None:
    for _ in range(times):
        print('\a', end='', flush=True)
        time.sleep(0.3)


def signal_handler(sig, frame):
    print(f"\n\nSession interrupted. Completed {completed} pomodoro(s) today.\n")
    sys.exit(0)


signal.signal(signal.SIGINT, signal_handler)

if __name__ == '__main__':
    work = int(sys.argv[1]) if len(sys.argv) > 1 else WORK_MINUTES
    print(f"\n🍅 Pomodoro Timer  |  Work: {work}min  |  Short break: {SHORT_BREAK}min\n")
    print("  Press Ctrl+C to stop at any time.\n")

    session = 0
    while True:
        session += 1
        print(f"  🔴  Session #{session} — {datetime.now().strftime('%H:%M')}")
        countdown(work, "Working")
        beep(2)
        completed += 1

        if session % SESSIONS_BEFORE_LONG == 0:
            print(f"\n  🎉  Great work! Take a {LONG_BREAK}-minute long break.\n")
            countdown(LONG_BREAK, "Long break")
        else:
            print(f"\n  ☕  Short break ({SHORT_BREAK} min)\n")
            countdown(SHORT_BREAK, "Break")

        beep(1)
        print()
