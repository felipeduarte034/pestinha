# Planejamento Inicial — Assistente Pessoal Local (Hirax Pestinha)

## (A) Modelos Pequenos, Leves e Open-Source (Baixa Latência)

Para rodar 100% offline no mesmo padrão do TTS (`model.q8.gguf`), via **Ollama**, `llama-cpp-python` ou `llama-server` em formato **GGUF (`Q4_K_M` ou `Q8_0`)**:

- **Qwen 2.5 (1.5B ou 3B Instruct)** / **Qwen 3 (1.7B ou 4B):** ótimo em português, leve, rápido em CPU/GPU e excelente em *Tool Calling* (gerar JSON estruturado para comandos).
- **Llama 3.2 (1B ou 3B Instruct)** ou **Gemma 3 (1B ou 4B):** também muito rápidos para conversa fluida (o Qwen costuma ser mais preciso na chamada de ferramentas).

| Modelo (`GGUF Q4_K_M`) | Disco | RAM aproximada |
| :--- | :--- | :--- |
| Qwen 2.5 1.5B / Qwen 3 1.7B | ~1,1 GB | ~1,5–2,0 GB |
| Qwen 2.5 3B / Llama 3.2 3B | ~2,0 GB | ~2,5–3,0 GB |
| Qwen 3 4B / Gemma 3 4B | ~2,5 GB | ~3,2–3,8 GB |
| Llama 3.2 1B / Gemma 3 1B | ~0,8 GB | ~1,2 GB |

*(Em quantização `Q8_0`, disco e RAM praticamente dobram.)*

**Para manter baixa latência na conversa real:**
- Usar **streaming** no LLM (assim que fechar a primeira frase, já envia para o TTS `phonon-gradium` falar enquanto o restante é gerado).
- Manter o *System Prompt* curto e limitar o histórico às últimas 6–10 mensagens.

---

## (B) Como Agentes Manipulam o PC (Modos de Permissão)

O modelo sozinho só gera texto; quem age no PC é um **loop em Python** em volta dele, controlado pelos modos de segurança do projeto:

1. **`pet` (Companhia):** nenhuma ferramenta de sistema; apenas conversa (STT → LLM → TTS) e ações do próprio pet (`acao_pet`).
2. **`org` (Organizador — Funções Python fechadas):** apenas ferramentas seguras pré-definidas (`listar_pasta`, `criar_pasta`, `renomear_arquivo`, `mover_arquivo`, `abrir_programa`), restritas a pastas autorizadas e **sem deletar**.
3. **`dev` (Acesso Total):** libera `rodar_terminal(cmd)` via `subprocess.run(...)` e integrações externas, exigindo **confirmação explícita** antes de ações destrutivas.

---

## (C) A Ponte entre Conversa e Comandos (*Tool Calling*)

O fluxo funciona em pipeline contínuo:

```text
[Microfone: Wake Word (Vosk) + Frase Livre (futuro faster-whisper)]
        ↓ texto
[LLM Local (1.5B–3B) + Lista de Tools do Modo Ativo (pet | org | dev)]
        ├── Se for só conversa → responde texto (streaming) → [TTS fala]
        └── Se for comando     → retorna JSON (tool_call)
                                    ↓
                          [Python valida permissão e executa]
                                    ↓
                          [LLM confirma em 1 frase] → [TTS fala]
```

## Organização Prevista
- Modelos LLM locais em `toolkit-fd/external-git/llm-model/` (seguindo o padrão de `audio-model-tts/` e `audio-model-stt/`).
