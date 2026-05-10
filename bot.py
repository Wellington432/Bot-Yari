from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

cliente = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Olá! Eu sou um bot de perguntas e respostas da async (Digite 'sair' para encerrar.)")


while True:
    pergunta = input("Você: ")
 
    if pergunta.lower() == "sair":
        print("Encerrando...")
        break

    try:
        resposta = cliente.models.generate_content(
            model="gemini-2.5-flash",
            contents=pergunta
        )

        print("Bot:", resposta.text)

    except Exception as e:
        print(f"Ocorreu um erro: {e}")