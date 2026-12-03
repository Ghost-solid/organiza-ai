
from agente import conversar


def main():
    print("OrganizaAI — seu organizador de rotina escolar")
    print("Digite sua solicitação. Você pode responder a perguntas de esclarecimento. Para sair, digite 'sair'.")
    # O histórico permite que o agente entenda respostas como “sim” ou “amanhã”.
    historico = []
    while True:
        try:
            mensagem = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAté mais!")
            break
        if mensagem.lower() in {"sair", "sair do programa", "tchau"}:
            print("OrganizaAI: Até mais! Bons estudos.")
            break
        print(f"OrganizaAI: {conversar(mensagem, historico=historico)}")


if __name__ == "__main__":
    main()
