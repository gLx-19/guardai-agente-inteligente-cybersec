# Skill: devsecops-review

Esta skill foi criada como **melhoria evolutiva** do projeto GuardiAI (seguindo a ideia de evolução para fluxo **DevSecOps**).

## Objetivo

Permitir que o estudante use o agente antes de dar `git commit` ou publicar seu projeto para fazer uma checagem preventiva de segurança no código (evitando subir SQL Injection, `debug=True`, senhas em texto puro ou chaves hardcoded no GitHub).

## Exemplo de prompt

```text
Quero fazer uma revisão DevSecOps no meu app.py antes de subir para o GitHub. Verifique se o SQL Injection foi mitigado e se ainda existe algum risco antes do commit.
```
