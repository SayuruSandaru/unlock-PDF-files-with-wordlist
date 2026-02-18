import argparse
from pathlib import Path
from pypdf import PdfReader, PdfWriter

# Default paths (can be overridden via command-line arguments)
PDF_PATH = Path("locked.pdf")
PASSLIST_PATH = Path("passwords.txt")
OUTPUT_PATH = Path("unlocked.pdf")

def load_passwords(path: Path) -> list[str]:
    if not path.exists():
        raise FileNotFoundError(f"Password list not found: {path}")

    pwds = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        p = line.strip()
        if p and not p.startswith("#"):  # allow comments
            pwds.append(p)

    # de-duplicate while preserving order
    seen = set()
    uniq = []
    for p in pwds:
        if p not in seen:
            uniq.append(p)
            seen.add(p)
    return uniq

def unlock_pdf(pdf_path: Path, passwords: list[str], output_path: Path) -> str:
    reader = PdfReader(str(pdf_path))

    if not reader.is_encrypted:
        # Just copy as-is
        writer = PdfWriter()
        for page in reader.pages:
            writer.add_page(page)
        with open(output_path, "wb") as f:
            writer.write(f)
        return "PDF was not encrypted (copied to unlocked output)."

    for i, pwd in enumerate(passwords, start=1):
        try:
            # IMPORTANT: Some PDFs need a fresh reader per attempt
            reader = PdfReader(str(pdf_path))
            result = reader.decrypt(pwd)  # returns 0 fail, 1/2 success
            if result:
                writer = PdfWriter()
                for page in reader.pages:
                    writer.add_page(page)

                # Writing without encryption creates an unlocked PDF
                with open(output_path, "wb") as f:
                    writer.write(f)

                return f"✅ Password found: {pwd} (attempt {i}/{len(passwords)})"
        except Exception:
            continue

    raise RuntimeError("❌ No password in the word list worked.")

def main():
    parser = argparse.ArgumentParser(
        description="Unlock password-protected PDF files using a wordlist.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py --pdf document.pdf --wordlist mywords.txt
  python main.py -p locked.pdf -w passwords.txt -o unlocked.pdf

Warning: Only use this tool on PDFs you own or have permission to unlock.
        """
    )
    parser.add_argument(
        "-p", "--pdf",
        type=Path,
        default=PDF_PATH,
        help=f"Path to the locked PDF file (default: {PDF_PATH})"
    )
    parser.add_argument(
        "-w", "--wordlist",
        type=Path,
        default=PASSLIST_PATH,
        help=f"Path to the password wordlist file (default: {PASSLIST_PATH})"
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=OUTPUT_PATH,
        help=f"Path for the unlocked PDF output (default: {OUTPUT_PATH})"
    )
    
    args = parser.parse_args()
    
    # Validate input files exist
    if not args.pdf.exists():
        print(f"❌ Error: PDF file not found: {args.pdf}")
        return 1
    
    if not args.wordlist.exists():
        print(f"❌ Error: Wordlist file not found: {args.wordlist}")
        return 1
    
    try:
        passwords = load_passwords(args.wordlist)
        print(f"Loaded {len(passwords)} passwords from {args.wordlist}")
        
        msg = unlock_pdf(args.pdf, passwords, args.output)
        print(msg)
        print(f"Output saved to: {args.output.resolve()}")
        return 0
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
