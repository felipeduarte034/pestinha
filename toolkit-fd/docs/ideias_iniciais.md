vamos trabalhar primeiro local, depois quero testar umas possibilidades:
- add novos char
- add balao de texto (pack de frases)
- add voz, audio por IA Local tts
- add escutar (microfone)
- add assistente IA, manipular e gerencia PC (antigigravity, openclaw)

---

Separar por **níveis de permissão**:

**Sugestão de nomes e escopo para os modos:**
   - `pet` **Modo Companhia (Visual + Comunicação):** Só lê/fala/ouve, balão de texto e voz. Zero acesso a arquivos ou internet. *(Seguro para qualquer pessoa e mais próximo da filosofia do projeto original).*
   - `org` **Modo Organizador (Visual + Arquivos Seguros):** Pode listar, criar pastas, mover e renomear arquivos — **sem permissão de deletar** (ou só movendo para a Lixeira) e restrito a pastas autorizadas (ex.: Downloads, Documentos).
   - `dev` **Modo Dev (Acesso Total):** Pode executar comandos, deletar, acessar internet e integrar com ferramentas como Antigravity/OpenClaw.
