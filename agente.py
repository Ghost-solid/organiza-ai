import json
from datetime import date

from ferramentas import FERRAMENTAS

MAX_PASSOS = 6


def conversar(mensagem, funcao_llm=None):
    """Conduz uma conversa; funcao_llm opcional permite testar sem API."""
    if not isinstance(mensagem, str) or not mensagem.strip():
        return "Escreva uma mensagem para começar."

    if funcao_llm is None:
        from llm import pedir_decisao
        solicitar_decisao = pedir_decisao
    else:
        solicitar_decisao = funcao_llm
    historico = [{
        "role": "user",
        "content": f"Data de hoje: {date.today().isoformat()}. Pedido: {mensagem.strip()}",
    }]

    for _ in range(MAX_PASSOS):
        try:
            decisao = solicitar_decisao(historico)
            if not isinstance(decisao, dict):
                raise ValueError("A decisão precisa ser um objeto JSON.")
            tipo = decisao.get("tipo")
            if tipo == "responder":
                texto = decisao.get("mensagem")
                if not isinstance(texto, str) or not texto.strip():
                    return "Não consegui montar uma resposta válida. Tente novamente."
                return texto.strip()
            if tipo != "ferramenta":
                return "O modelo retornou uma decisão inválida. Tente reformular o pedido."

            nome = decisao.get("ferramenta")
            argumentos = decisao.get("argumentos", {})
            if nome not in FERRAMENTAS or not isinstance(argumentos, dict):
                return "A ferramenta ou os argumentos solicitados não são permitidos."
            try:
                resultado = FERRAMENTAS[nome](**argumentos)
            except TypeError:
                resultado = "Argumentos inválidos para a ferramenta. Confira os dados necessários."
            except ValueError as erro:
                resultado = f"Erro de validação: {erro}"

            historico.append({"role": "assistant", "content": json.dumps(decisao, ensure_ascii=False)})
            historico.append({"role": "user", "content": f"Observação da ferramenta {nome}: {resultado}"})
        except (ValueError, json.JSONDecodeError):
            return "Não consegui interpretar a decisão do modelo. Tente novamente."
        except Exception as erro:
            return f"Não foi possível consultar o agente: {erro}"

    return "Cheguei ao limite de etapas desta conversa. Tente dividir o pedido em partes menores."
