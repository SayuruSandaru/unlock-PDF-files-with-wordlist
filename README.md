# PDF Password Cracker

A Python tool to unlock password-protected PDF files using dictionary/brute-force attack with a wordlist.

## Features

- Unlock encrypted PDF files using password wordlists
- Support for custom password lists with comments
- Fast password attempt iteration
- Automatic duplicate password removal
- Saves unlocked PDF to a new file

## Requirements

- Python 3.11+
- pypdf library

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Bruteforce
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python main.py
```

By default, the script looks for:
- `locked.pdf` - the locked PDF file
- `passwords.txt` - the password wordlist
- Outputs to: `unlocked.pdf`

### Password List Format

Create a `passwords.txt` file with one password per line:

```
password123
admin123
# This is a comment and will be ignored
mypassword
secret2024
```

Lines starting with `#` are treated as comments and ignored.

### Customization

Edit the following variables in `main.py`:

```python
PDF_PATH = Path("your-locked-file.pdf")
PASSLIST_PATH = Path("your-wordlist.txt")
OUTPUT_PATH = Path("your-unlocked-output.pdf")
```

## How It Works

1. Loads all passwords from the wordlist
2. Removes duplicates while preserving order
3. Attempts each password on the encrypted PDF
4. When successful, creates an unlocked copy of the PDF
5. Reports which password worked and on which attempt

## Example Output

```
Loaded 67 passwords from passwords.txt
✅ Password found: secret123 (attempt 42/67)
Output saved to: E:\Bruteforce\unlocked.pdf
```

## Important Notes

⚠️ **Legal Warning**: This tool should only be used on PDF files you own or have explicit permission to unlock. Unauthorized access to protected documents may be illegal in your jurisdiction.

⚠️ **Performance**: The script tries passwords sequentially. For large wordlists, this may take time.

⚠️ **Success Rate**: The tool can only unlock PDFs if the correct password is in your wordlist.

## Common Issues

**FileNotFoundError**: Ensure the PDF file exists in the same directory or update the path in the script.

**No password found**: Try a more comprehensive wordlist or different password variations.

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

See LICENSE file for details.

## Disclaimer

This tool is provided for educational and legitimate use cases only. The authors are not responsible for any misuse or damage caused by this software.
