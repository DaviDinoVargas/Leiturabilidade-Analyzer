import re
import fitz

def get_pdf_toc(pdf_path):
    with fitz.open(pdf_path) as doc:
        toc = doc.get_toc()
    return toc

def split_sections(pdf_path, texto):
    secoes = {}
    
    toc = get_pdf_toc(pdf_path)
    if toc: 
        for i, item in enumerate(toc):
            nivel, titulo, pagina = item
            start = texto.find(titulo)
            if i + 1 < len(toc):
                end = texto.find(toc[i+1][1])
                if end == -1:
                    end = len(texto)
            else:
                end = len(texto)
            if start != -1:
                secoes[titulo] = texto[start:end].strip()
        if secoes:
            return secoes
        
    pattern = re.compile(
        r"(CAP[IÍ]TULO\s+\w+|Capítulo\s+\w+|Parte\s+\w+|Seção\s+\w+|\d+\.\s+[A-Z].+)",
        re.MULTILINE
    )
    matches = list(pattern.finditer(texto))
    for i, match  in enumerate(matches):
        start = match.start()
        end = matches[i+1].start() if i+1 < len (matches) else len(texto)
        titulo = match.group().strip()
        secoes[titulo] = texto [start:end].strip()
        
    if secoes:
        return secoes
    
    return {"Documento inteiro": texto.strip()}