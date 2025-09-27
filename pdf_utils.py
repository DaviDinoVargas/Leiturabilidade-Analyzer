import fitz 
import re

def extract_text_from_pdf(pdf_path):
    text = ""
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text += page.get_text("text") + "\n"
    return text

def limpar_texto(texto: str) -> str:
    texto = re.sub(r'[\r\n\t]+', ' ', texto)
    texto = re.sub(r'\s+', ' ', texto)
    texto = re.sub(r'[^\w\s.!?áéíóúâêôãõÁÉÍÓÚÂÊÔÃÕ-]', '', texto)
    texto = re.sub(r'-\s+', '', texto)
    texto = re.sub(r'\s+([.!?])', r'\1', texto)
    return texto.strip()
