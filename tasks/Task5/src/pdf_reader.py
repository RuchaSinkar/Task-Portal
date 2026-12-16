
import pdfplumber
from pathlib import Path


def read_pdf(file_path):

    extracted_text = []

    with pdfplumber.open(file_path) as pdf:

        for page_number, page in enumerate(pdf.pages, start=1):

            text = page.extract_text()

            if text:
                extracted_text.append({
                    "page": page_number,
                    "text": text
                })

    return extracted_text
