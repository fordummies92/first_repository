# first_repository — Claude Agent

## Descrizione
Questo repository contiene un agente AI costruito con l'SDK Anthropic (Claude API).

## Setup
```bash
pip install -r requirements.txt
```

## Variabili d'ambiente
- `ANTHROPIC_API_KEY` — la tua chiave API Anthropic (obbligatoria)

## Comandi principali
- **Avviare l'agente**: `python agent.py`
- **Eseguire i test**: `python -m pytest tests/`
- **Linter**: `python -m flake8 agent.py`

## Architettura
- `agent.py` — punto d'ingresso, logica principale dell'agente
- `tests/` — test automatizzati
- `.claude/` — configurazione Claude Code (hooks, settings)

## Convenzioni
- Python 3.10+
- Stile PEP8 (verificato con flake8)
- Variabili d'ambiente caricate da `.env` (non committare mai `.env`)
