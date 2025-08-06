from nlp_utils import extrair_generos
from recomendador import carregar_filmes, recomendar_filmes

def iniciar_chatbot():
    print("🎬 Olá! Eu sou o CineBot. Me diga que tipo de filme você quer assistir hoje.")
    
    entrada = input("Você: ")
    generos = extrair_generos(entrada)

    if not generos:
        print("🤖 Desculpe, não entendi os gêneros mencionados. Tente usar palavras como ação, comédia, romance, etc.")
        return

    import os
    caminho_csv = os.path.join(os.path.dirname(__file__), "data", "filmes.csv")
    filmes_df = carregar_filmes(caminho_csv)
    recomendacoes = recomendar_filmes(filmes_df, generos)

    print("\n🤖 Aqui estão algumas sugestões para você:")
    for titulo in recomendacoes:
        print(f"🎥 {titulo}")

if __name__ == "__main__":
    iniciar_chatbot()
