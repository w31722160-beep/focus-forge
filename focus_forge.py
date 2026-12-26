import argparse
import time


def format_duration(seconds: int) -> str:
    minutes, remainder = divmod(seconds, 60)
    return f"{minutes:02d}:{remainder:02d}"


def countdown(seconds: int, label: str) -> None:
    print(f"\n{label} - {format_duration(seconds)}")
    for remaining in range(seconds, 0, -1):
        print(f"\r{label}: {format_duration(remaining)}", end="", flush=True)
        time.sleep(1)
    print(f"\r{label}: complete")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run focus and break cycles")
    parser.add_argument("--work", type=int, default=25, help="Focus minutes")
    parser.add_argument("--break", dest="break_minutes", type=int, default=5, help="Break minutes")
    parser.add_argument("--cycles", type=int, default=1, help="Number of cycles")
    args = parser.parse_args()
    if min(args.work, args.break_minutes, args.cycles) < 1:
        parser.error("work, break, and cycles must be positive")

    for cycle in range(1, args.cycles + 1):
        print(f"Cycle {cycle}/{args.cycles}")
        countdown(args.work * 60, "Focus")
        if cycle < args.cycles:
            countdown(args.break_minutes * 60, "Break")
    print("\nAll focus cycles complete.")


if __name__ == "__main__":
    main()
