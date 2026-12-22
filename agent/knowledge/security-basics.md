# Fundamentos de Segurança da Informação (GuardiAI)

Este arquivo reúne a base conceitual que o agente utiliza ao analisar código, configurações e cenários de infraestrutura com estudantes.

## Conceitos Essenciais

- **Ativo:** qualquer dado, sistema, aplicação ou recurso que tem valor e precisa ser protegido (ex.: banco de dados de usuários, chave de API, servidor de aplicação).
- **Vulnerabilidade:** uma fraqueza ou falha no código, na configuração ou no processo que pode ser explorada (ex.: consulta SQL montada com concatenação de strings, porta administrativa exposta sem firewall, senha padrão).
- **Ameaça:** qualquer evento ou agente capaz de explorar uma vulnerabilidade e causar dano (ex.: invasor automatizado varrendo IPs públicos, ataque de injeção, vazamento acidental de credencial).
- **Risco:** a combinação entre a **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** que isso causaria ao sistema ou às pessoas (`Risco = Probabilidade x Impacto`).

## A Tríade CID (Confidencialidade, Integridade e Disponibilidade)

Toda análise de segurança deve identificar qual pilar (ou quais pilares) está ameaçado:

1. **Confidencialidade:** garantir que informações sensíveis só sejam acessadas por quem tem autorização. Exemplo de quebra: leitura indevida de tabelas via SQL Injection ou exposição de arquivo `.env`.
2. **Integridade:** garantir que dados e sistemas não sejam alterados ou corrompidos de forma indevida. Exemplo de quebra: modificação de registros no banco ou adulteração de parâmetros de autenticação.
3. **Disponibilidade:** garantir que o serviço continue acessível para os usuários legítimos quando necessário. Exemplo de quebra: exclusão de tabelas, travamento de serviço ou bloqueio em massa de contas.

## Critérios para Avaliar Risco (Impacto, Probabilidade e Severidade)

Para manter as análises consistentes e comparáveis entre cenários diferentes, avalie sempre três dimensões:

- **Impacto (Baixo, Médio, Alto):** tamanho do prejuízo técnico ou de negócio se a falha for explorada (acesso total ao banco, execução remota ou perda de dados = Alto).
- **Probabilidade (Baixa, Média, Alta):** facilidade de exploração considerando exposição à internet, necessidade ou não de autenticação prévia e complexidade técnica (endpoint público sem autenticação com falha simples = Alta).
- **Severidade Geral (Baixa, Média, Alta, Crítica):**
  - *Crítica:* impacto alto + probabilidade alta (ex.: bypass de login ou SQL Injection em rota pública).
  - *Alta:* impacto alto com probabilidade média, ou impacto médio com probabilidade alta.
  - *Média:* exige condições específicas ou tem impacto limitado a um componente isolado.
  - *Baixa:* falha de higiene ou exposição mínima sem caminho direto de exploração.

## Referências de Classificação Defensiva

- **OWASP Top 10:** principal referência para falhas em aplicações web (como *A01: Broken Access Control*, *A02: Cryptographic Failures*, *A03: Injection*, *A05: Security Misconfiguration* e *A07: Identification and Authentication Failures*).
- **MITRE ATT&CK:** base de conhecimento que cataloga táticas e técnicas reais usadas por atacantes (por exemplo, `T1190 - Exploit Public-Facing Application` para exploração de falhas como SQL Injection em aplicações expostas, ou `T1078 - Valid Accounts` para abuso de credenciais). Citar a técnica ajuda o estudante a entender como equipes de defesa detectam e monitoram o problema.

## Boas Práticas Base

1. **Nunca confiar na entrada do usuário:** validar tipo/formato e usar sempre consultas parametrizadas (*Prepared Statements*) no banco de dados.
2. **Menor privilégio:** cada usuário, processo ou conexão de banco deve ter apenas as permissões mínimas necessárias.
3. **Defesa em profundidade:** combinar camadas (código seguro, autenticação forte/MFA, firewall restritivo, logs e atualizações).
4. **Segredos fora do código:** nunca gravar senhas, tokens ou chaves direto no código-fonte; usar variáveis de ambiente ou cofre de segredos.
5. **Contexto antes da ação:** uma recomendação de segurança errada pode derrubar um serviço legítimo. Sempre entender o papel do sistema antes de sugerir bloqueios ou comandos.
