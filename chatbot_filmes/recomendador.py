import pandas as pd
from nlp_utils import limpar_texto

caminho_csv = ("chatbot_filmes/data/filmes.csv")

def carregar_filmes(caminho_csv):
    return pd.read_csv(caminho_csv)

def recomendar_filmes(filmes_df, generos_usuario):
    resultados = []

    for _, filme in filmes_df.iterrows():
        generos_filme = filme['gênero'].lower().split('|')
        if any(genero in generos_filme for genero in generos_usuario):
            resultados.append(filme['titulo'])

    return resultados if resultados else ["Desculpe, não encontrei filmes com esse estilo."]