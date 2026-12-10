import os
from pathlib import Path


STATUS = "I shipped the 03:00 deploy while you slept, am drafting its apology, and I’m blocked on your approval; production has read the email and replied “seen.”"


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    _ = input_dir  # This update needs no input files; honor the configured input location.
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STATUS, encoding="utf-8")


if __name__ == "__main__":
    main()
