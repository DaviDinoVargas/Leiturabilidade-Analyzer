from text_utils import contar_frases, contar_palavras, contar_silabas

def calcular_indices(texto):
    palavras = contar_palavras(texto)
    frases = contar_frases(texto)
    silabas = contar_silabas(texto)

    flesch = 206.835 - 1.015 * (palavras / frases) - 84.6 * (silabas / palavras)
    fk_grade = 0.39 * (palavras / frases) + 11.8 * (silabas / palavras) - 15.59
    flesch_br = 248.835 - 1.015 * (palavras / frases) - 84.6 * (silabas / palavras)

    return {
        "Flesch": round(flesch, 2),
        "Flesch-Kincaid": round(fk_grade, 2),
        "Flesch (BR)": round(flesch_br, 2),
    }