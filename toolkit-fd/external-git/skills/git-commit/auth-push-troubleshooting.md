# Troubleshooting: `Repository not found` no `git push` (GitHub CLI + `GH_TOKEN`)

## Sintoma
Ao executar `git push`, o Git retorna:
```text
remote: Repository not found.
fatal: repository 'https://github.com/medisresolve/apps.git/' not found
```

## Causa Raiz
A variável de ambiente `GH_TOKEN` na sessão do terminal está definida para outra conta (ex: `revalidaresolve-debug`), sobrescrevendo a conta `medisresolve` salva no `keyring` do GitHub CLI (`gh`).

Para confirmar, execute:
```powershell
gh auth status
```

## Solução (PowerShell)
Limpe a variável `GH_TOKEN` na sessão atual, alterne para a conta `medisresolve` (caso ainda não esteja ativa no `keyring`) e execute o push:

```powershell
Remove-Item Env:GH_TOKEN -ErrorAction SilentlyContinue
gh auth switch --user medisresolve
git push
```

> Se a branch ainda não tiver upstream configurado, use `git push --set-upstream origin <branch>`.


---

uma duvida, o que garante acesso ao medisresolve, é um access-token?

Sim. No `gh auth status`, a conta **`medisresolve`** está autenticada com um token OAuth (`gho_...`) salvo no `keyring` do sistema, com os escopos `'gist'`, `'read:org'`, `'repo'` e `'workflow'`.

Já a conta `revalidaresolve-debug` estava usando um Personal Access Token (`github_pat_...`) definido na variável de ambiente `GH_TOKEN`.
