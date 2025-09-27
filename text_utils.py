import re
import pyphen

dic = pyphen.Pyphen(lang='pt_BR')

def contar_palavras(texto):
    return len(re.findall(r"\w+", texto))

def contar_frases(texto):
    frases = re.findall(r"[.!?]+", texto)
    return max(1, len(frases))

def contar_silabas(texto):
    palavras = re.findall(r'\w+', texto.lower())
    total_silabas = sum(len(dic.inserted(p).split('-')) for p in palavras)
    return max(1, total_silabas)
