import pdfplumber
from docx import Document

def extract_text(file_path):

    text = ""

    if file_path.endswith(".pdf"):

        try:
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + " "
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
            # If PDF fails, try reading as text
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    text = f.read()
            except:
                pass

    elif file_path.endswith(".docx"):

        try:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + " "
        except Exception as e:
            print(f"Error reading DOCX {file_path}: {e}")

    elif file_path.endswith(".txt"):
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()
        except Exception as e:
            print(f"Error reading TXT {file_path}: {e}")

    return text