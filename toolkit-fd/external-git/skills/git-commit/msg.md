Preciso de sugestão de mensagem para o commit atual.

### 📋 Diretrizes Obrigatórias:
1. **Histórico:** Analise as 50 últimas mensagens de commit para manter o padrão semântico do repositório.
2. **Escopo Total:** Analise todos os arquivos em CHANGES (`git status -s` e `git diff`), sem omitir nenhum arquivo alterado.
3. **Técnica ASD-STE100:**
   - Seja conciso e factual, sem usar palavras genéricas ou vazias (ex: "ajustes", "melhorias", "refatorações").
   - Use voz ativa obrigatória (inicie com verbos de ação no imperativo ou infinitivo).
   - Limite estrito de no máximo 20 palavras por linha.
4. **Estrutura por Item (4 Perguntas Mandatórias):**
   Cada linha do corpo do commit deve responder obrigatoriamente:
   - **[O que]**: Qual a ação exata realizada?
   - **[Onde]**: Em qual tela, modal, aba, componente ou documento exato foi feito?
   - **[Como]**: Qual foi o mecanismo técnico ou regra aplicada?
   - **[Pra que]**: Qual é o objetivo funcional ou benefício direto?

### 📤 Formato de Entrega Esperado:
- **Opção 1:** Commit Unificado com título e corpo em tópicos detalhados.
- **Opção 2:** Commit em Linha Única (resumo direto).
- **Comandos prontos para cópia:** `git add .`, `git commit ...` e `git push origin <branch>`.
- sem conversa extra.

---------

Opção N

add .
commit
push branch

---------
