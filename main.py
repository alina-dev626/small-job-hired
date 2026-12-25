import os

ENTRY = 'Company: Receiptly, turning crumpled receipts into expense tables.\nJob: Three error messages for failed receipt uploads: what happened, what next.\nFirst work:\n1. "Upload failed. Try again."\n2. "That file is too big. Make it smaller."\n3. "We could not read this receipt. Take a better photo."\nShift Lead, 61/100: "Clear, but users must know their other receipts are safe, and exactly how to fix each one."\nSecond work:\n1. "This receipt did not upload, but your other 4 are saved. Check your connection and tap Retry; nothing is lost."\n2. "This photo is over 10 MB, so it was not saved. Crop it to the receipt, or choose a smaller copy, then upload again."\n3. "We saved the photo but could not read the total. Retake it flat, in bright light, with all four corners showing; or type the total yourself."\nShift Lead, 88/100: "Now each message protects the user\'s work first, then gives one exact next step. Hired."\nNote: the limits above are the job\'s examples, kept for direct use.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
