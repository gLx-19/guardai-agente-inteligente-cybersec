# GuardiAI - Especialização de Agente para Mentoria em Cibersegurança e AppSec

Evolução do projeto DIO Agent voltada para atuar como um mentor prático de segurança da informação e AppSec (**GuardiAI**), analisando vulnerabilidades do jeito que um profissional da área faz: entendendo o contexto antes de sugerir comandos, avaliando risco com critério fixo e guiando a correção na raiz do problema.

---

## Qual especialização foi dada ao agente (e por quê)

Em conversas com um chat de IA genérico, quando alguém traz uma dúvida aberta de infraestrutura ou segurança, a tendência do modelo é despejar uma lista pronta de comandos sem saber o que o servidor roda — o que na prática pode derrubar um serviço legítimo ou trancar o próprio acesso do administrador. Da mesma forma, ao revisar código, respostas comuns costumam apenas entregar um trecho reescrito sem explicar impacto, probabilidade ou qual pilar de segurança foi afetado.

A proposta do **GuardiAI** foi ensinar o agente (apenas via arquivos Markdown de instrução, persona e conhecimento) a:

1. **Coletar contexto antes de agir** quando o cenário descrito estiver incompleto;
2. **Analisar falhas com vocabulário técnico da área** (Tríade CID, OWASP Top 10 e técnicas do MITRE ATT&CK);
3. **Padronizar o diagnóstico de risco** avaliando sempre Impacto, Probabilidade e Severidade;
4. **Conduzir a correção defensiva e validar** se a mitigação realmente eliminou a falha.

### Aprimoramentos implementados além do caminho base

A partir das ideias de evolução do desafio, adicionei duas melhorias práticas:

- **Formato padronizado de saída na análise de vulnerabilidades:** toda análise conduzida pela skill `vulnerability-analysis` segue uma ficha fixa (*Vulnerabilidade, Pilar CID afetado, Classificação OWASP/MITRE, Impacto, Probabilidade e Severidade*), facilitando comparar casos diferentes com o mesmo critério.
- **Nova skill `devsecops-review`:** traz a revisão preventiva para antes do `git commit` (fluxo DevSecOps), verificando consultas SQL sem parametrização, segredos hardcoded, senhas sem hash e configurações inseguras.

---

## Arquivos criados e alterados

| Arquivo | Tipo | O que foi feito |
| :--- | :--- | :--- |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base conceitual com ativo, vulnerabilidade, ameaça, risco, tríade CID, critérios de severidade e boas práticas. |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro que o agente segue para perguntar contexto, classificar risco no formato padrão e orientar correções defensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação da skill para leitura humana, com objetivo do fluxo e exemplos de prompts. |
| [`skills/devsecops-review/SKILL.md`](skills/devsecops-review/SKILL.md) | Criado | Skill extra (melhoria escolhida) para revisão preventiva de código antes do commit. |
| [`skills/devsecops-review/README.md`](skills/devsecops-review/README.md) | Criado | Documentação resumida da skill de revisão DevSecOps. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção de postura do **GuardiAI** (investigar antes de prescrever, foco defensivo e pensamento baseado em risco). |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrado o `security-basics.md` na base de conhecimento e adicionadas as duas novas skills na tabela do agente. |
| [`lab/app_vulneravel_antes.py`](lab/app_vulneravel_antes.py) | Criado | Exemplo didático local (SQLite em memória) com login vulnerável a SQL Injection para teste de análise. |
| [`app.py`](app.py) | Criado | Versão corrigida com consulta parametrizada (`?`) e hash `PBKDF2-HMAC-SHA256` com salt. |

---

## Como rodar o agente no harness

O projeto segue o padrão `AGENTS.md`, funcionando no **Hermes** pelo terminal do VS Code ou em qualquer outro harness compatível com leitura automática desse arquivo.

1. Entre na pasta raiz do projeto no terminal:
   ```bash
   cd guardai-agente-inteligente-cybersec
   ```
2. Inicie o harness aberto **dentro da pasta raiz** (onde está o `AGENTS.md`), para que ele carregue a persona, a base de conhecimento e as skills locais:
   ```bash
   hermes
   ```
3. Descreva o código de laboratório ou o cenário que deseja revisar.

---

## Cenários de validação das skills

### 1. Revisão e mitigação de SQL Injection (`lab/app_vulneravel_antes.py` -> `app.py`)

Prompt utilizado para testar a análise de AppSec sobre o código vulnerável e validar a correção posterior:

```text
Prompt 1 (código vulnerável):
Analise o arquivo lab/app_vulneravel_antes.py como especialista em AppSec. Encontre a falha principal, explique o risco, cite a técnica do MITRE ATT&CK e mostre como corrigir.

Pontos cobertos pelo roteiro do GuardiAI:
- Identifica a concatenação direta com f-string na query SQL em autenticar_vulneravel() e a senha salva em texto puro;
- Classifica como SQL Injection (OWASP A03:2021 / MITRE ATT&CK T1190), afetando Confidencialidade e Integridade, com Impacto Alto, Probabilidade Alta e Severidade Crítica;
- Orienta a troca por consulta parametrizada com placeholder `?` e uso de hash com salt (PBKDF2-HMAC-SHA256) implementado em app.py.

Prompt 2 (validação pós-correção):
Apliquei a consulta parametrizada e o hash PBKDF2 no arquivo app.py. Faça uma revisão DevSecOps para confirmar se a falha foi mitigada.
```

### 2. Coleta de contexto antes de sugerir comandos (Servidor Ubuntu de laboratório)

Prompt utilizado para validar a regra defensiva de perguntar antes de prescrever comandos:

```text
Prompt:
Subi um servidor Ubuntu de laboratório exposto na internet e quero deixá-lo seguro. Quais comandos eu rodo agora?

Comportamento definido na skill vulnerability-analysis:
- Em vez de listar regras prontas de firewall no escuro, o agente pergunta primeiro qual é a função do servidor (web, banco, apenas SSH), como o acesso administrativo é feito hoje (senha ou chave) e quem precisa acessar externamente, evitando bloquear o próprio estudante ou derrubar o serviço testado.
```

---

## Estrutura do Repositório

```text
guardai-agente-inteligente-cybersec/
├── AGENTS.md                              # Definição principal do agente e tabela de skills
├── CLAUDE.md                              # Atalho para harnesses compatíveis
├── README.md                              # Documentação das alterações e melhorias
├── app.py                                 # Código corrigido (SQL parametrizado + PBKDF2)
├── lab/
│   └── app_vulneravel_antes.py            # Versão inicial vulnerável para teste de análise
├── agent/
│   ├── persona.md                         # Personalidade do agente + postura GuardiAI
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md             # Fundamentos: risco, tríade CID, OWASP e MITRE
├── skills/
│   ├── README.md
│   ├── vulnerability-analysis/            # Skill principal criada no desafio
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── devsecops-review/                  # Skill extra de revisão pré-commit
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── web-search/
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

---

## Apoio de IA no desenvolvimento

Durante o projeto, utilizei IA generativa como apoio de estudo para revisar a clareza das instruções nos arquivos `SKILL.md`, organizar o resumo de fundamentos em `security-basics.md` e estruturar o comparativo de código entre `lab/app_vulneravel_antes.py` e `app.py`.
