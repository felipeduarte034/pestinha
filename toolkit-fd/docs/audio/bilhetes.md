# Status dos Áudios — Bilhetes (Bryan)

| Tipo | Status | Qtd | Texto |
| :--- | :--- | :--- | :--- |
| `recadinhos` | Concluído | `125/125` | Frases de post-its normais (`pets/bryan/recadinhos.txt`) |
| `recadinhos_tristes` | Concluído | `13/13` | Bilhetes quando fica triste (`pets/bryan/recadinhos_tristes.txt`) |
| `cartazes` | Concluído | `85/85` | Cartazes de protesto e castigo (`pets/bryan/cartazes.txt`) |

---

## Índices e Invocação do Áudio

- **Mapeamento (`indice.json`):** Gerado por `fork-pestinha/ferramentas/gerar_audios_tts.py` em `fork-pestinha/pets/bryan/audios/indice.json`. Liga cada categoria e texto exato ao arquivo `.wav` correspondente (`"frase": "categoria/001.wav"`).
- **Reprodução (`audio.py`):** O módulo `pestinha/world/audio.py` carrega o `indice.json` em cache e toca o `.wav` de forma assíncrona via `winsound.PlaySound(..., SND_FILENAME | SND_ASYNC)` (nativo no Windows, sem travar a UI e silenciado em `pytest`/offscreen).
- **Onde é invocado:**
  - `pestinha/world/mischief.py` → ao criar `NoteThing` (`recadinhos` e `recadinhos_tristes`).
  - `pestinha/mind/protest_ctl.py` → ao exibir cartaz de protesto/greve (`cartazes`).
  - `pestinha/mind/castigo_ctl.py` → ao exibir cartaz de castigo (`cartazes`).

## Controle por Flag Booleana

- **Permissão salva (`audio: bool`):** Adicionada em `DEFAULT_PERMISSIONS` e `PERMISSION_GROUPS` (`pestinha/config.py`), persistida em `memory/permissions.json`.
- **Interface:** Checkbox **"Voz / Áudio nos bilhetes"** na tela de **Configurações** (sem atalho global de teclado).
- **Tempo real:** `pestinha/controle/sessao.py` chama `definir_audio_ativo(self.perms["audio"])` em `_apply_settings()`; desligar a flag interrompe o som atual e impede novos áudios sem precisar reiniciar o pet.
