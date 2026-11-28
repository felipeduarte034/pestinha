# Toolkit FD — Mapa dos Meus Arquivos (Hirax Pestinha)

Mapeamento dos arquivos e pastas próprios adicionados neste fork (`develop-audio`), separados do código original do Pestinha.

## Raiz do Projeto
- `AGENTS.md` — Regras de comportamento e resposta para agentes de IA.
- `.gitignore` — Regras adicionais ignorando `.env`, `toolkit-fd/.env` e `.venv` do TTS.

## Dentro de `toolkit-fd/`
- `toolkit-fd/.env` — Token de acesso do GitHub (`GH_TOKEN`), ignorado pelo Git.
- `toolkit-fd/commands.md` — Comandos rápidos de execução do projeto.
- `toolkit-fd/docs/` — Planejamento, ideias, documentação de áudios, escuta e pets (`cat-safira`).
- `toolkit-fd/external-git/` — Skills auxiliares, motor TTS (`audio-model-tts`) e STT (`audio-model-stt`).
- `toolkit-fd/tools/` — Ferramentas de desenvolvimento (`studio_avatar` com preview em tempo real e hot-reload).

## Novos Arquivos Integrados no Pestinha
- `ferramentas/gerar_audios_tts.py` — Script que gera os áudios `.wav` e o `indice.json` a partir dos `.txt` do pet.
- `pets/bryan/audios/` — 223 áudios gerados (`recadinhos/`, `recadinhos_tristes/`, `cartazes/`) + `indice.json`.
- `pestinha/world/audio.py` — Módulo de reprodução assíncrona (`winsound`) e controle pela flag `definir_audio_ativo`.
- `pestinha/sense/escuta.py` — Escuta de microfone offline (Vosk) com wake word e comandos de voz.
- `pestinha/body/indicador_escuta.py` — Indicador visual `?` desenhado sobre o pet durante a escuta ativa.
- `pestinha/body/desenho_gato.py` — Desenho vetorial felino (orelhas, rabinho, focinho e bigodes) da Safira.
