import os,io
import fitz
import pytesseract
from PIL import Image
import docx
import pandas as pd

DATA_DIR = "data"

# ----------- OCR for images or scanned PDFs -----------
def ocr_image(img_bytes):
    img = Image.open(io.BytesIO(img_bytes))
    return pytesseract.image_to_string(img)

# ----------- PDF Loader -----------
def load_pdf(path):
    pdf = fitz.open(path)
    full_text = ""

    for page in pdf:
        text = page.get_text("text")
        if text.strip():
            full_text += text + "\n"
        else:
            # scanned page
            pix = page.get_pixmap()
            full_text += ocr_image(pix.tobytes()) + "\n"

    return full_text

# ----------- Docx Loader -----------

def load_docx(path):
    doc = docx.Document(path)
    return "\n".join([p.text for p in doc.paragraphs])

# ----------- TXT Loader -----------
def load_txt(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()
# ----------- CSV Loader -----------
def load_csv(path):
    df = pd.read_csv(path)
    return df.to_string()


# ----------- Excel Loader -----------
def load_excel(path):
    df = pd.read_excel(path)
    return df.to_string()


# ----------- Image Loader -----------
def load_image(path):
    with open(path, "rb") as f:
        return ocr_image(f.read())

# ----------- Universal Loader -----------

def load_documents():
    docs=[]
    supported =['pdf', "docx", "txt", "csv", "xlsx", "png", "jpg", "jpeg", "pptx"]

    for file in os.listdir(DATA_DIR):
        ext=file.lower().split('.')[-1]
        path=os.path.join(DATA_DIR,file)

        if ext not in supported:
            return f"Skipping unsupported file: {file}"
            continue

        if ext == "pdf":
            docs.append(load_pdf(path))

        elif ext == "docx":
            docs.append(load_docx(path))

        elif ext == "txt":
            docs.append(load_txt(path))

        elif ext == "csv":
            docs.append(load_csv(path))

        elif ext == "xlsx":
            docs.append(load_excel(path))

        elif ext in ["png", "jpg", "jpeg"]:
            docs.append(load_image(path))

        else:
            return f"No loader for extension: {ext}"

    return docs

