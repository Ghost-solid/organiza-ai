
from agente import conversar


def main():
    print("OrganizaAI — seu organizador de rotina escolar")
    print("Digite sua solicitação. Para sair, digite 'sair'.")
    while True:
        try:
            mensagem = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAté mais!")
            break
        if mensagem.lower() in {"sair", "sair do programa", "tchau"}:
            print("OrganizaAI: Até mais! Bons estudos.")
            break
        print(f"OrganizaAI: {conversar(mensagem)}")


if __name__ == "__main__":
    main()
