# Planejamento e Status — Safira v2 (Gato Neon)

| Item | Status | Arquivo / Destino | Descrição |
| :--- | :--- | :--- | :--- |
| Definição do pet | Implementado | `pets/safira.json` | Nome, seed, temperamento felino, paleta azul-safira e `"forma": "gato"` |
| Visual vetorial v2 | Implementado | `pestinha/body/desenho_gato_v2.py` | Borda dupla neon, orelhas animadas, olhos kawaii, cauda articulada e patinhas |
| Frases próprias | Implementado | `pets/safira/*.txt` | `recadinhos.txt`, `recadinhos_tristes.txt` e `cartazes.txt` |
| Voz TTS própria | Implementado | `pets/safira/audios/` | 37 áudios gerados com `Manuela-Lu` (`phonon-gradium`) + `indice.json` |
| Studio de Avatar | Implementado | `toolkit-fd/tools/studio_avatar/` | Preview com hot-reload, comparação lado a lado e controle de íris |

---

## Expressões e Animações (Safira v2)

- **Olhos (`iris_livre` na aba Toolkit):**
  - `observando`: pupila fina vertical (fenda felina).
  - `curioso`: olho 100% redondo com pupila dilatada (`78%`).
  - `assustado`: olho bem arregalado (`28×42`) com pupila pequena (`24%`).
  - `contente` / `feliz`: corte arredondado de bochecha sorrindo por baixo.
  - `dormindo`: olhos fechados serenos + `Zzz`.
- **Orelhas e Cauda:**
  - Orelhas reagem por emoção (`bravo`/`assustado` achatam, `curioso`/escuta erguem, `triste`/`dormindo` caem, repouso faz twitch).
  - Cauda articulada (6 segmentos de comprimento fixo com efeito chicote progressivo na ponta).
- **Patinhas:**
  - `bravo`: patinhas encolhidas na borda com 3 garras neon em gota.
  - `assustado`: ambas as patinhas esticadas para fora com garras.
  - **Cutucando (sem garras, detecção automática esquerda/direita):**
    - **Bolinha perto (`< 110 px`):** ativa em `observando`, `feliz`, `contente` ou `curioso`.
    - **Cursor perto (`< 130 px`):** ativa apenas em `curioso`.
    - Bloqueada em `bravo`, `assustado`, `dormindo`, `triste`, `at_desk`, `castigo`, carinho e arraste.
