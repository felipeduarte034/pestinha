# 🌿 Git & Branching Workflow Rules

Siga estas regras rigorosamente para manter a integridade do histórico do projeto.

## 1. Conventional Commits (Padronização)
Todos os commits devem seguir o formato: `tipo(contexto): descrição`.

- **tipo**: Categoria da mudança (veja tabela abaixo).
- **(contexto)**: Opcional, detalha a área afetada (ex: `(auth)`, `(ui)`).
- **descrição**: O que foi feito, em minúsculas.

| Tipo | Descrição |
| :--- | :--- |
| **feat** | Nova funcionalidade |
| **fix** | Correção de bug |
| **docs** | Alterações na documentação |
| **style** | Mudanças de estilo (CSS, formatação) sem alteração de lógica |
| **refactor** | Refatoração de código que não altera comportamento |
| **chore** | Manutenção (dependências, arquivos de config) |
| **test** | Adição ou modificação de testes |

**Exemplos:**
- `feat(checklist): adiciona componente de avaliação`
- `docs: formaliza regras de git em arquivo dedicado`
- `chore(deps): atualiza pacotes do supabase`
