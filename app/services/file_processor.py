import os


def extract_text(filepath):
    """Extract text from PDF or TXT file."""
    ext = os.path.splitext(filepath)[1].lower()
    if ext == '.pdf':
        return _extract_from_pdf(filepath)
    elif ext == '.txt':
        return _extract_from_txt(filepath)
    raise ValueError(f"Unsupported file type: {ext}")


def _extract_from_pdf(filepath):
    try:
        import pdfplumber
        text_parts = []
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
        return '\n\n'.join(text_parts)
    except ImportError:
        # Fallback to PyPDF2
        import PyPDF2
        text_parts = []
        with open(filepath, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text_parts.append(page.extract_text() or '')
        return '\n\n'.join(text_parts)


def _extract_from_txt(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()
