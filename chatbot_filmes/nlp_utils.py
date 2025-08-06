import re

def limpar_texto(texto): 
    texto = texto.lower()
    texto = re.sub(r'[^a-zA-Zà-úÀ-Ú\s]', '', texto)
    return texto

def extrair_generos(texto_usuario): 
    generos_conhecidos = ['ação', 'comédia', 'romance', 'ficção científica', 'corrida']
    texto = limpar_texto(texto_usuario)
    return [genero for genero in generos_conhecidos if genero in texto]