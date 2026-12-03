# OrganizaAI — organizador de rotina escolar

OrganizaAI é um agente de IA simples, feita para ser utilizada no terminal, que ajuda estudantes a cadastrar e consultar tarefas, marcar entregas como concluídas e calcular prazos. O projeto foi dividido em módulos curtos para que cada parte seja fácil de explicar.

## Objetivo

Praticar a construção de um agente com modelo de linguagem, ferramentas Python, validação de dados e memória persistente em JSON. O agente usa o ciclo **Pensar → Agir → Observar → Responder**. O modelo escolhe uma ferramenta por etapa; o código valida o nome e os argumentos, executa apenas funções previamente permitidas e devolve o resultado ao histórico.

## Tecnologias e requisitos

- Python 3.10 ou superior.
- Pacotes `openai` e `python-dotenv`.
- Uma chave de API de um provedor compatível com a biblioteca OpenAI.
- Terminal e Git para versionar e publicar o projeto.

## Instalação

Abra o terminal nesta pasta e, opcionalmente, crie um ambiente virtual:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
py -m pip install -r requirements.txt
```

Copie `.env.example` para `.env` e abra `.env` em um editor. Coloque sua própria chave depois de `OPENAI_API_KEY=`. O projeto também aceita os nomes `LLM_API_KEY`, `LLM_MODEL` e `LLM_BASE_URL`, usados por alguns provedores compatíveis. O modelo padrão pode ser alterado por `OPENAI_MODEL` (ou `LLM_MODEL`). Para outro serviço compatível, configure também `OPENAI_BASE_URL` (ou `LLM_BASE_URL`), conforme a documentação desse provedor. Nunca compartilhe ou envie o arquivo `.env` ao GitHub; `.gitignore` já o exclui.

## Executar

```powershell
py main.py
```

Digite uma solicitação em português; digite `sair` para encerrar. A primeira execução precisa de conexão com a API e de uma chave válida. Exemplos:

- “Tenho uma prova de matemática na sexta-feira.” Se a data não puder ser determinada com segurança, o agente deve pedir esclarecimento.
- “Adicione um trabalho de História para entregar em 2026-12-02.”
- “Quais tarefas tenho pendentes?”
- “Qual é minha próxima entrega?”
- “Quantos dias faltam para 2026-12-02?”
- “Concluí a tarefa número 1.”

As datas passadas às ferramentas usam o formato `AAAA-MM-DD`. Os IDs são exibidos na listagem e devem ser usados para concluir uma tarefa.

## Ferramentas disponíveis

As quatro ferramentas estão cadastradas no dicionário `FERRAMENTAS`, em `ferramentas.py`:

| Ferramenta | O que faz |
|---|---|
| `adicionar_tarefa(titulo, materia, data_entrega)` | Valida os campos, atribui um ID e salva uma tarefa pendente. |
| `listar_tarefas(filtro)` | Lista tarefas `todas`, `pendentes` ou `concluidas`. |
| `concluir_tarefa(identificador)` | Marca a tarefa correspondente ao ID como concluída. |
| `dias_ate(data_entrega)` | Informa se a entrega está atrasada, é hoje ou quantos dias faltam. |

O modelo não executa Python, comandos do sistema, nem ferramentas que não estejam nesse dicionário. Uma resposta JSON malformada ou uma ferramenta desconhecida é tratada com uma mensagem de erro.

## Arquivos e responsabilidades

```text
organiza-ai/
├── .env.example        # Modelo de configuração sem chave secreta
├── .gitignore          # Impede o envio de .env e arquivos temporários
├── requirements.txt    # Bibliotecas necessárias
├── README.md           # Instalação, uso e explicações
├── main.py             # Conversa no terminal
├── llm.py              # Prompt e comunicação com o modelo
├── agente.py           # Ciclo ReAct, histórico, validação e limite de passos
├── ferramentas.py      # Quatro ferramentas e leitura/gravação JSON
├── dados/
│   └── tarefas.json    # Tarefas salvas localmente
└── testes/
    ├── test_ferramentas.py  # Testes automatizados sem API
    ├── casos_de_teste.md    # Roteiro de testes manuais e espaço de registro
    ├── relatorio_base.md    # Estrutura para o relatório escolar
    └── roteiro_apresentacao.md # Demonstração em aproximadamente 5 minutos
```

O arquivo `.env` deve ser criado localmente a partir do exemplo e não é incluído no projeto. `tarefas.json` contém inicialmente uma lista vazia; as ferramentas a atualizam.

## Executar os testes locais

Os testes automatizados usam arquivos temporários com dados fictícios e não chamam a API:

```powershell
py -m unittest discover -s testes -v
```

Para seguir o funcionamento de execução  a cada caso três vezes, execute o comando três vezes e registre os resultados em `testes/casos_de_teste.md`. Os testes com o modelo e a API precisam ser feito com uma chave configurada; o roteiro contém espaços para esses registros.

## Publicação no GitHub

olhe os arquivos e confirme que `.env` não está na lista do Git (`git status --short`) e então poste o repositório seguindo as instruções. Não commit chaves, dados pessoais ou tarefas reais.
