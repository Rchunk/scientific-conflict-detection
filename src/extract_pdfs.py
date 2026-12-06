
from pathlib import Path
import fitz

# Locate the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the paper and output folders
PAPERS_DIR = PROJECT_DIR / "papers"
OUTPUT_DIR = PROJECT_DIR / "extracted_text"

# Create output folder if needed
OUTPUT_DIR.mkdir(exist_ok=True)

# Find all PDF files
pdf_files = list(PAPERS_DIR.glob("*.pdf"))

print("Found", len(pdf_files), "PDF files")

if not pdf_files:
    print("ERROR: No PDF files found!")

for pdf_path in pdf_files:
    print("\nReading:", pdf_path.name)

    try:
        document = fitz.open(pdf_path)
        full_text = ""

        for page in document:
            full_text += page.get_text() + "\n"

        output_path = OUTPUT_DIR / (pdf_path.stem + ".txt")
        output_path.write_text(full_text, encoding="utf-8")

        print("Saved:", output_path.name)
        print("Characters extracted:", len(full_text))

        document.close()

    except Exception as error:
        print("ERROR:", error)

print("\nPDF extraction finished!")
