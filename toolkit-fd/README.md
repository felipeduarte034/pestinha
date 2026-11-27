# Toolkit FD — Mapa dos Meus Arquivos (Hirax Pestinha)

Mapeamento dos arquivos e pastas próprios adicionados neste fork (`develop-audio`), separados do código original do Pestinha.

## Raiz do Projeto
- `AGENTS.md` — Regras de comportamento e resposta para agentes de IA.
- `.gitignore` — Regras adicionais ignorando `.env`, `toolkit-fd/.env` e `.venv` do TTS.

## Dentro de `toolkit-fd/`
- `toolkit-fd/.env` — Token de acesso do GitHub (`GH_TOKEN`), ignorado pelo Git.
- `toolkit-fd/docs/` — Planejamento, ideias e documentação de áudios.
- `toolkit-fd/external-git/` — Skills auxiliares e motor TTS local (`phonon-gradium`).

## Novos Arquivos Integrados no Pestinha
- `ferramentas/gerar_audios_tts.py` — Script que gera os áudios `.wav` e o `indice.json` a partir dos `.txt` do pet.
- `pets/bryan/audios/` — 223 áudios gerados (`recadinhos/`, `recadinhos_tristes/`, `cartazes/`) + `indice.json`.
- `pestinha/world/audio.py` — Módulo de reprodução assíncrona (`winsound`) e controle pela flag `definir_audio_ativo`.
