
import json
from datetime import date
from pathlib import Path

ARQUIVO_TAREFAS = Path(__file__).parent / "dados" / "tarefas.json"


def _ler_tarefas():
    """Lê a lista salva. Se o arquivo ainda não existir, começa vazia."""
    try:
        ARQUIVO_TAREFAS.parent.mkdir(parents=True, exist_ok=True)
        if not ARQUIVO_TAREFAS.exists():
            return []
        with ARQUIVO_TAREFAS.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        if not isinstance(dados, list):
            raise ValueError("O arquivo de tarefas precisa conter uma lista JSON.")
        return dados
    except (OSError, json.JSONDecodeError) as erro:
        raise ValueError(f"Não foi possível ler as tarefas: {erro}") from erro


def _salvar_tarefas(tarefas):
    """Salva a lista usando UTF-8 e uma formatação fácil de ler."""
    try:
        ARQUIVO_TAREFAS.parent.mkdir(parents=True, exist_ok=True)
        with ARQUIVO_TAREFAS.open("w", encoding="utf-8") as arquivo:
            json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)
    except OSError as erro:
        raise ValueError(f"Não foi possível salvar as tarefas: {erro}") from erro


def _validar_data(data_entrega):
    if not isinstance(data_entrega, str):
        raise ValueError("A data deve estar no formato AAAA-MM-DD.")
    try:
        return date.fromisoformat(data_entrega)
    except ValueError as erro:
        raise ValueError("Data inválida. Use o formato AAAA-MM-DD, por exemplo 2026-12-05.") from erro


def adicionar_tarefa(titulo, materia, data_entrega):
    """Valida e cadastra uma tarefa, retornando seu identificador."""
    if not isinstance(titulo, str) or not titulo.strip():
        raise ValueError("O título da tarefa não pode ficar vazio.")
    if not isinstance(materia, str) or not materia.strip():
        raise ValueError("A matéria não pode ficar vazia.")
    _validar_data(data_entrega)
    tarefas = _ler_tarefas()
    identificador = max((t.get("id", 0) for t in tarefas), default=0) + 1
    tarefas.append({
        "id": identificador,
        "titulo": titulo.strip(),
        "materia": materia.strip(),
        "data_entrega": data_entrega,
        "concluida": False,
    })
    _salvar_tarefas(tarefas)
    return f'Tarefa #{identificador} cadastrada: "{titulo.strip()}" ({materia.strip()}), entrega em {data_entrega}.'


def listar_tarefas(filtro="todas"):
    """Lista tarefas; filtro aceita todas, pendentes ou concluidas."""
    opcoes = {"todas", "pendentes", "concluidas"}
    if not isinstance(filtro, str) or filtro.lower() not in opcoes:
        raise ValueError("Filtro inválido. Escolha: todas, pendentes ou concluidas.")
    tarefas = _ler_tarefas()
    filtro = filtro.lower()
    if filtro == "pendentes":
        tarefas = [t for t in tarefas if not t.get("concluida", False)]
    elif filtro == "concluidas":
        tarefas = [t for t in tarefas if t.get("concluida", False)]
    if not tarefas:
        return "Nenhuma tarefa encontrada para esse filtro."
    linhas = []
    for tarefa in tarefas:
        status = "concluída" if tarefa.get("concluida") else "pendente"
        linhas.append(
            f'#{tarefa["id"]} — {tarefa["titulo"]} ({tarefa["materia"]}) — '
            f'entrega: {tarefa["data_entrega"]} — {status}'
        )
    return "\n".join(linhas)


def concluir_tarefa(identificador):
    """Marca como concluída a tarefa que corresponde ao ID numérico."""
    try:
        identificador = int(identificador)
    except (TypeError, ValueError) as erro:
        raise ValueError("O identificador deve ser um número inteiro.") from erro
    tarefas = _ler_tarefas()
    for tarefa in tarefas:
        if tarefa.get("id") == identificador:
            if tarefa.get("concluida"):
                return f'A tarefa #{identificador} já estava concluída.'
            tarefa["concluida"] = True
            _salvar_tarefas(tarefas)
            return f'A tarefa #{identificador} — "{tarefa["titulo"]}" foi concluída.'
    return f'Não encontrei uma tarefa com o identificador #{identificador}.'


def dias_ate(data_entrega):
    """Calcula a diferença em dias entre hoje e a data informada."""
    data = _validar_data(data_entrega)
    diferenca = (data - date.today()).days
    if diferenca < 0:
        return f"A entrega de {data_entrega} está atrasada há {abs(diferenca)} dia(s)."
    if diferenca == 0:
        return f"A entrega é hoje ({data_entrega})."
    return f"Faltam {diferenca} dia(s) para a entrega em {data_entrega}."

FERRAMENTAS = {
    "adicionar_tarefa": adicionar_tarefa,
    "listar_tarefas": listar_tarefas,
    "concluir_tarefa": concluir_tarefa,
    "dias_ate": dias_ate,
}
