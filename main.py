"""Write one funny excuse from a guilty alarm clock."""

import os

LINE = (
    "Sorry, I hit snooze on myself seven times, dreamed I was a sundial "
    "in Bali, and woke at 9:47 to your boss asking why my beep was snoring."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
