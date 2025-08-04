import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path: str):
    doc = fitz.open(pdf_path)
    texts = []
    for page in doc:
        text = page.get_text()
        texts.append(text)
    return texts