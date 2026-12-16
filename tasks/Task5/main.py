
from pathlib import Path

from src.pdf_reader import read_pdf
from src.data_extractor import extract_data
from src.excel_writer import save_to_excel


def process_pdf(pdf_path, excel_path):

    pdf_path = Path(pdf_path)
    excel_path = Path(excel_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    # Create output folder if it does not exist
    excel_path.parent.mkdir(parents=True, exist_ok=True)

    # Read PDF pages
    pages = read_pdf(str(pdf_path))

    # Extract information
    records = extract_data(pages)

    # Save extracted information to Excel
    save_to_excel(records, str(excel_path))

    return str(excel_path)


if __name__ == "__main__":

    pdf_path = "input/sample.pdf"
    excel_path = "output/extracted_data.xlsx"

    process_pdf(pdf_path, excel_path)

    print("PDF processing completed!")
