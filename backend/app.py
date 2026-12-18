
from assistant import perguntar


def iniciar_jarvis():
    print("\n================================")
    print("       JARVIS GPT ONLINE")
    print("================================")
    print("Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("Você: ").strip()

        if pergunta.lower() == "sair":
            print("\nJarvis: Até mais!")
            break

        if not pergunta:
            continue

        print("\nJarvis está pensando...\n")

        resposta = perguntar(pergunta)

        print(f"Jarvis: {resposta}\n")


if __name__ == "__main__":
    iniciar_jarvis()
