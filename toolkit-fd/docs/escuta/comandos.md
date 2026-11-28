# Status da Escuta por Voz — Comandos (Pestinha)

| Recurso | Status | Motor | Descrição |
| :--- | :--- | :--- | :--- |
| Wake Word (`"oi amigo"`) | Implementado | Vosk (`small-pt-0.3`) | Escuta passiva em thread separada com `PartialResult` |
| Indicador visual (`?`) | Implementado | `indicador_escuta.py` | Mostra `?` sobre o pet por 5s após ouvir a wake word |
| Comandos de Ação | Implementado | Vosk (gramática fechada) | Chama exatamente os mesmos métodos da UI (`interacao.py` / `sessao.py`) |
| Controle por Flag | Implementado | `config.py` (`escuta: bool`) | Desligada por padrão; aba **Toolkit** em Configurações |

---

## Comandos Mapeados (igual à UI)

- **Modelo:** `toolkit-fd/external-git/audio-model-stt/vosk-model-small-pt-0.3` (100% offline, ~31 MB).
- **Pedidos (o pet pode aceitar ou recusar, igual ao menu):**
  - `"trabalhar"` → `menu_pedir_trabalho()`
  - `"dormir"` → `menu_sleep()`
- **Ações diretas (executam na hora):**
  - `"jogar bolinha"` → `menu_place_ball()`
  - `"guardar bolinha"` → `menu_store_ball()`
  - `"esconder notebook"` / `"mostrar notebook"` → `menu_alternar_notebook()`
  - `"aprontar"` / `"travessura"` → `menu_mischief()`
  - `"limpar"` → `clear_things()`
  - `"castigo"` → `castigo.toggle()`
  - `"pausar"` / `"voltar"` → `toggle_pause()`
  - `"esconder"` → `toggle_hidden()`
  - `"mudo"` / `"falar"` → `apply_perms({"audio": False/True})`

## Futuro (Opção B — `faster-whisper`)

- Avaliar `faster-whisper` (`tiny` / `base`) em uma etapa futura para reconhecer **`"pestinha"`** (que não existe no dicionário do Vosk pequeno) e **frases livres** (útil quando integrar o modo assistente IA).
