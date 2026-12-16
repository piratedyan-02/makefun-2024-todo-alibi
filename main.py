import os
from pathlib import Path

LINE = 'The 2024 TODO stays because removing it would be a breaking change: three services, two dashboards, and my entire personality now depend on it.'

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
