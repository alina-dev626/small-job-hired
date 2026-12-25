"""Write the small-job-hired entry text to the output directory."""

import os
from pathlib import Path

ENTRY = """Company: Receiptly, turning crumpled receipts into expense tables.
Job: Three error messages for failed receipt uploads: what happened, what next.
First work:
1. "Upload failed. Try again."
2. "That file is too big. Make it smaller."
3. "We could not read this receipt. Take a better photo."
Shift Lead, 61/100: "Clear, but users must know their other receipts are safe, and exactly how to fix each one."
Second work:
1. "This receipt did not upload, but your other 4 are saved. Check your connection and tap Retry; nothing is lost."
2. "This photo is over 10 MB, so it was not saved. Crop it to the receipt, or choose a smaller copy, then upload again."
3. "We saved the photo but could not read the total. Retake it flat, in bright light, with all four corners showing; or type the total yourself."
Shift Lead, 88/100: "Now each message protects the user's work first, then gives one exact next step. Hired."
Note: the limits above are the job's examples, kept for direct use."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
