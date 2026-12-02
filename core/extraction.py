
from pathlib import Path

from pypdf import PdfReader
from openpyxl import load_workbook
from docx import Document


# Extract information from PDF
def extract_pdf(file_path):

    reader = PdfReader(file_path)

    text = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        text.append(f"Page {page_number}:\n{page_text}")

    return "\n".join(text)


# Extract information from Excel
def extract_excel(file_path):

    workbook = load_workbook(
        file_path,
        data_only=True,
        read_only=True
    )

    text = []

    for sheet in workbook.worksheets:

        text.append(f"\nSheet: {sheet.title}")

        for row in sheet.iter_rows(values_only=True):

            row_data = [
                str(cell) if cell is not None else ""
                for cell in row
            ]

            if any(cell.strip() for cell in row_data):
                text.append(" | ".join(row_data))

    workbook.close()

    return "\n".join(text)


# Extract information from Word
def extract_word(file_path):

    document = Document(file_path)

    text = []

    # Extract paragraphs
    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            text.append(paragraph.text)

    # Extract tables
    for table in document.tables:

        for row in table.rows:

            row_data = [
                cell.text.strip()
                for cell in row.cells
            ]

            text.append(" | ".join(row_data))

    return "\n".join(text)


# Main function to identify document type
def extract_document(file_path):

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    extension = path.suffix.lower()

    if extension == ".pdf":

        extracted_text = extract_pdf(file_path)

    elif extension == ".xlsx":

        extracted_text = extract_excel(file_path)

    elif extension == ".docx":

        extracted_text = extract_word(file_path)

    else:

        raise ValueError("Unsupported file format")

    return {
        "file_name": path.name,
        "file_type": extension,
        "text": extracted_text
    }
