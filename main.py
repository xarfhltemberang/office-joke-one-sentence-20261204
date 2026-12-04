import os
from pathlib import Path


def main():
    joke = "With 3,000 unread emails in my inbox, I now treat every 'urgent' flag as a friendly suggestion from the past."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(joke + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
