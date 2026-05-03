import PyPDF2
import docx

def read_file(path):
    # TXT
    if path.endswith(".txt"):
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()

    # PDF
    elif path.endswith(".pdf"):
        reader = PyPDF2.PdfReader(path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    # DOCX
    elif path.endswith(".docx"):
        doc = docx.Document(path)
        return "\n".join([p.text for p in doc.paragraphs])

    else:
        return ""