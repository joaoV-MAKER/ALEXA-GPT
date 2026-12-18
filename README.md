# ALEXA-GPT (Jarvis)

Assistente pessoal de voz que integra uma **Alexa Skill** com a API da **OpenAI (`gpt-5.4-mini`)**, permitindo conversas naturais contínuas, memória permanente e histórico de contexto armazenados localmente em **SQLite**.

## Funcionalidades

- **Conversa natural sem palavras-gatilho rígidas:** usa um slot personalizado (`TextoLivre`) para capturar frases completas no `ConversarIntent`.
- **Memória permanente e histórico:** salva conversas e memórias de longo prazo em banco SQLite local (`database/jarvis.db`).
- **Comandos de memória por voz ou texto:**
  - Salvar: `lembrar: ...`, `lembrar que ...`, `lembre que ...`, `guarde que ...`
  - Listar: `memórias`, `listar memórias`, `quais são suas memórias`, `o que você lembra`
  - Esquecer: `esquecer: ...`, `esquecer ...`, `esqueça ...`, `apagar memória ...`
- **Data e hora em tempo real:** injeta o dia da semana, data e hora atuais do sistema nas instruções do modelo.
- **Saída otimizada para voz (SSML):** remove formatações Markdown (`*`, `#`, etc.) e caracteres reservados para leitura fluida na Alexa.
- **Sem loops de silêncio:** ignora slots vazios sem acionar a OpenAI e usa `.ask("")` para manter o microfone aberto por alguns segundos sem repetir perguntas em caso de silêncio.

## Estrutura do Projeto

```text
ALEXA-GPT/
├── backend/
│   ├── alexa_server.py   # Servidor Flask + Alexa Skills Kit SDK (endpoint /alexa)
│   ├── assistant.py      # Integração com OpenAI, histórico e memória em SQLite
│   └── app.py            # Aplicação complementar
├── database/
│   └── jarvis.db         # Banco SQLite criado automaticamente (ignorado no Git)
├── .env                  # Variáveis de ambiente (ignorado no Git)
├── .gitignore
└── README.md
