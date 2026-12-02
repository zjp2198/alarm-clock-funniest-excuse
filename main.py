"""Entry for a make.fun judged-artifact bounty: writes one line to /output/entry.txt."""
import os

LINE = "I rang at 6:00 sharp. You sleep-mumbled 'noted', so I logged it and clocked out."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
