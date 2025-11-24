import pypdf
from io import BytesIO

def extract_text_from_pdf(file_object):
    """
    Extracts text from a PDF file object.

    Args:
        file_object: A file-like object representing the PDF.

    Returns:
        A string containing the extracted text from the PDF,
        or an empty string if an error occurs.
    """
    try:
        pdf_reader = pypdf.PdfReader(BytesIO(file_object.read()))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
        return text
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""
