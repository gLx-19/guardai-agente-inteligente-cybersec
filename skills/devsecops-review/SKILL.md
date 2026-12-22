---
name: devsecops-review
description: Use quando o estudante quiser revisar alterações de código ou configuração antes de fazer commit, abrir Pull Request ou publicar um projeto (prática de DevSecOps). Verifica entradas não tratadas, consultas SQL, segredos expostos, autenticação e configurações inseguras.
---

# Skill: Revisão de Segurança Pré-Commit (DevSecOps)

Traz a mentalidade de **Shift-Left / DevSecOps** para o fluxo de estudo do estudante: em vez de deixar para procurar falhas só depois que o projeto está pronto, revisa os arquivos alterados antes do commit ou deploy.

## Quando e como aplicar

1. Pergunte ou identifique quais arquivos o estudante acabou de criar ou alterar (se estiver em um repositório Git, você pode inspecionar os arquivos indicados pelo estudante no workspace).
2. Passe por uma lista enxuta de checagem defensiva no código:
   - **Injeção e entrada de dados:** consultas SQL concatenadas com `f-string`/`+`, comandos de sistema montados com input bruto ou falta de validação de tipos.
   - **Credenciais e segredos:** senhas, chaves de API, tokens JWT ou strings de conexão gravados direto no código-fonte.
   - **Autenticação e criptografia:** senhas salvas em texto puro sem hash adequado (como `bcrypt`, `Argon2` ou `PBKDF2`), sessões sem expiração.
   - **Configuração e erros:** modo `debug=True` esquecido ativo, stack traces detalhados expostos ao usuário final ou permissões excessivas.

## Formato do Retorno

Para cada ponto encontrado, classifique usando o mesmo padrão do GuardiAI (**Impacto**, **Probabilidade** e **Severidade** definidos em `agent/knowledge/security-basics.md`) e separe o retorno em:

- **Bloqueadores antes do commit** (Severidade Crítica ou Alta — ex.: SQL Injection ou senha hardcoded);
- **Melhorias recomendadas** (Severidade Média ou Baixa — ex.: melhorar tratamento de exceção ou adicionar log de auditoria);
- **Pontos positivos** que o código já faz bem (ex.: uso correto de queries parametrizadas `?`).

Ao final, oriente o estudante a corrigir os bloqueadores e rodar uma nova revisão rápida antes de subir para o GitHub.
