import os
from pathlib import Path

LINE = "He stole me as a cutting from a café, rooted me in a jam jar, and tops up my water only when it turns green. Three stars: I am not a houseplant, I am evidence with leaves."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
