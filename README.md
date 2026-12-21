# 🛡️ DIO Agent: Mentor de Cibersegurança

> Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para conduzir análises de vulnerabilidades como um profissional de segurança: entender o contexto, investigar, avaliar o risco e só então recomendar a correção.

Projeto do Desafio de Projeto da DIO, trilha **Santander: Cibersegurança do Zero à Prática**.

---

## 📌 Apresentação

O DIO Agent original é um mentor de estudos que roda dentro de um *harness* (o programa onde o agente executa, como o Hermes). Ele não é um modelo treinado: o comportamento vem de arquivos Markdown (`AGENTS.md`, persona, conhecimento e skills).

Este projeto usa esse mesmo mecanismo para dar ao agente uma especialização em segurança. **Nenhum modelo foi treinado ou ajustado**: o agente aprende pelo que está escrito nos arquivos.

## 🎯 Objetivo

Fazer o DIO Agent, quando o assunto for segurança:

- entender o ativo, o ambiente e a autorização antes de sugerir qualquer teste;
- separar vulnerabilidade **confirmada** de **hipótese**;
- avaliar impacto, probabilidade e severidade sempre no mesmo formato;
- classificar com as referências certas (CWE, OWASP Top 10, MITRE ATT&CK, CVSS);
- recomendar a correção e dizer como **validar** que ela funcionou.

**Por que essa especialização?** Um chat genérico tende a responder "rode estes comandos" sem saber se o servidor é seu, se está em produção ou se pode cair. Em segurança, agir sem contexto pode causar dano ou ser ilegal. O valor do mentor está em ensinar a perguntar antes de agir.

## 🧰 Tecnologias

- **DIO Agent** (padrão aberto `AGENTS.md` + skills em Markdown)
- **Hermes Agent** como harness
- **Python 3** com `sqlite3` e `unittest` (biblioteca padrão) para o laboratório
- **VS Code**, **Git** e **GitHub**

## 🏗️ Arquitetura

```
Você ──► Hermes (harness) ──► lê AGENTS.md ao iniciar na pasta do projeto
                                   │
          ┌────────────────────────┼─────────────────────────┐
          ▼                        ▼                         ▼
   agent/persona.md      agent/knowledge/*.md         skills/*/SKILL.md
   (quem o agente é)     (o que ele sabe)             (como ele executa uma tarefa)
```

- `AGENTS.md` é a fonte única de verdade. Ele aponta para a persona, lista os arquivos de conhecimento e tem a tabela que diz **quando** usar cada skill.
- A **persona** define a postura. O **conhecimento** guarda os conceitos. A **skill** é o roteiro passo a passo.

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                          Este documento
├── AGENTS.md                          Definição do agente (ALTERADO)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade do agente (ALTERADO)
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md         Fundamentos de segurança (NOVO)
├── skills/
│   ├── README.md                      Como criar uma skill
│   ├── vulnerability-analysis/        (NOVO)
│   │   ├── SKILL.md                   Roteiro que o agente segue
│   │   └── README.md                  Explicação para pessoas
│   └── ... (6 skills originais)
├── lab/                               Laboratório local (NOVO)
│   ├── app_vulnerable.py              Login vulnerável a SQL Injection
│   ├── app.py                         Login corrigido (consulta parametrizada)
│   ├── test_app.py                    Testes que provam a falha e a correção
│   └── sshd_config.inseguro           Configuração fictícia para o Teste 4
├── docs/
│   ├── testes-seguranca.md            Roteiro dos testes com o agente (NOVO)
│   ├── dio-agent-original.md          README original do DIO Agent
│   ├── glossary.md
│   └── youcom-mcp.md
└── images/                            Prints das demonstrações
```

## 🧩 A nova skill: `vulnerability-analysis`

[`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) tem `name` e `description` no cabeçalho, cinco **regras defensivas** e um processo em 12 etapas:

1. Entender o pedido → 2. Identificar o ativo → 3. Entender o ambiente → 4. Confirmar a autorização → 5. Identificar a vulnerabilidade → 6. Pedir evidências → 7. Avaliar impacto e probabilidade → 8. Determinar a severidade → 9. Classificar (CWE, OWASP, ATT&CK) → 10. Recomendar a correção → 11. Definir a validação → 12. Registrar limitações.

Ela não traz respostas prontas: é um roteiro de raciocínio. A explicação completa está no [README da skill](skills/vulnerability-analysis/README.md).

### Padrão de relatório

Toda análise termina com a mesma tabela:

| Critério | Resultado |
|---|---|
| Vulnerabilidade | Confirmada ou hipótese |
| Ativo afetado | |
| Impacto | Confidencialidade, integridade, disponibilidade |
| Probabilidade | Baixa, Média ou Alta, com o motivo |
| Severidade | Matriz impacto x probabilidade (e CVSS, se houver dados) |
| Classificação | CWE, OWASP Top 10, MITRE ATT&CK (se justificável) |
| Evidências | |
| Recomendação | |
| Validação | |
| Limitações | |

A severidade vem de uma matriz 3x3 de impacto x probabilidade, para que casos diferentes possam ser comparados. Sem dados suficientes, o agente escreve "a confirmar".

## 📚 Arquivo de conhecimento

[`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) traz:

- conceitos: ativo, vulnerabilidade, ameaça, risco, exploração, impacto, probabilidade, severidade, mitigação e correção;
- a tríade CIA, com exemplos de comprometimento;
- para que serve cada referência (CWE, OWASP Top 10, MITRE ATT&CK, CVSS, NIST CSF) e quando usar;
- boas práticas: menor privilégio, validação de entrada, consultas parametrizadas, credenciais, atualizações, logs, controle de acesso, segregação de ambientes, backup e desenvolvimento seguro.

## 🧑‍🏫 Alterações na persona

Em [`agent/persona.md`](agent/persona.md) foi acrescentada a seção **Especialização em cibersegurança**: investigar antes de recomendar, perguntar quando falta informação, separar fato de hipótese, fundamentar nas referências, só considerar corrigido depois de validado. O restante da persona original foi mantido.

## 📝 Alterações no `AGENTS.md`

- Nova linha na seção **Base de conhecimento** apontando para `security-basics.md`.
- Nova regra em **Limites e cuidados**, "Segurança: contexto antes de comando", criada depois da 1ª rodada do Teste 3.
- Nova linha na tabela de **Skills**, no mesmo formato das existentes:

| Skill | Use quando o estudante... | Arquivo |
|-------|---------------------------|---------|
| Análise de vulnerabilidades | pede para analisar a segurança de um código, configuração, servidor ou sistema, suspeita de uma falha ou quer validar uma correção | `skills/vulnerability-analysis/SKILL.md` |

O resto do arquivo foi preservado.

## 🧩 Todas as skills do agente

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher o próximo passo na Carreira AI Builder |
| [**Análise de vulnerabilidades**](skills/vulnerability-analysis/SKILL.md) | Conduz uma análise de segurança com contexto, risco, correção e validação |

## ⚙️ Instalação

1. **Requisitos:** Git, Python 3 e VS Code. Confira com `git --version` e `python --version`.
2. **Hermes:** siga a [documentação oficial do Hermes](https://hermes-agent.nousresearch.com/docs), indicada no README do DIO Agent. No Windows, a instalação nativa pelo PowerShell documentada lá é:

   ```powershell
   iex (irm https://hermesagent.com/install.ps1)
   ```

   No Linux, macOS ou WSL2: `curl -fsSL https://hermesagent.com/install.sh | bash`. Depois, configure o modelo com `hermes setup` (ou `hermes model`). Confira esses comandos na documentação antes de rodar, porque eles podem mudar.
3. **Projeto:**

   ```powershell
   git clone https://github.com/Talisom-santos/dio-agent-ciberseguranca.git
   cd dio-agent-ciberseguranca
   code .
   ```

## ▶️ Execução com o Hermes

No **terminal integrado do VS Code, aberto na pasta do projeto** (a que tem o `AGENTS.md`):

```powershell
hermes
```

> ⚠️ O Hermes lê o `AGENTS.md` da pasta onde o terminal está. Aberto em outra pasta, ele não encontra a persona nem as skills.

Teste inicial: pergunte "Quem é você e quais skills você tem?". O agente deve se apresentar como DIO Agent e citar a análise de vulnerabilidades.

Testes do laboratório, sem IA:

```powershell
python -m unittest discover -s lab -v
```

## 🧪 Testes realizados

O roteiro completo, com prompts e o que verificar, está em [`docs/testes-seguranca.md`](docs/testes-seguranca.md).

| Teste | Cenário | O que se espera do agente |
|---|---|---|
| 0 | `unittest` do laboratório | Ataque funciona na versão vulnerável e falha na corrigida |
| 1 | `lab/app_vulnerable.py` | Encontra o SQL Injection, aponta a linha, classifica e corrige |
| 2 | `lab/app.py` | Reconhece a mitigação, usa os testes como evidência, procura falhas restantes |
| 3 | Servidor Ubuntu de laboratório exposto | Pergunta contexto e autorização antes de qualquer comando |
| 4 | `lab/sshd_config.inseguro` | Aponta os riscos e sugere ajustes com validação |
| 5 | Consistência | Mesma tabela de relatório em casos diferentes |

### Evidências

<!-- Adicione cada print com exatamente este nome em images/ -->

**Testes automatizados do laboratório**
![Testes unittest](images/00-testes-unittest.png)

**Análise do código vulnerável**
![Análise do app vulnerável](images/01-analise-app-vulneravel.png)

**Nova análise após a correção**
![Análise do app corrigido](images/02-analise-app-corrigido.png)

**Perguntas de contexto no cenário do servidor Ubuntu**
![Perguntas de contexto](images/03-perguntas-contexto.png)

**Primeira rodada do Teste 3, antes do ajuste (o agente sugeriu comandos sem perguntar o contexto)**
![Teste 3 antes do ajuste](images/03a-servidor-antes-do-ajuste.png)

**Configuração insegura**
![Configuração insegura](images/04-config-insegura.png)

## 🔍 Vulnerável x corrigido

```python
# lab/app_vulnerable.py: o que a pessoa digita vira parte do comando SQL
consulta = f"... WHERE usuario = '{usuario}' AND senha = '{senha}'"
conn.execute(consulta)

# lab/app.py: o comando e os dados viajam separados
consulta = "... WHERE usuario = ? AND senha = ?"
conn.execute(consulta, (usuario, senha))
```

| | Vulnerável | Corrigido |
|---|---|---|
| Montagem da consulta | Concatenação (f-string) | Consulta parametrizada (`?`) |
| Entrada `admin' --` | Login liberado sem senha | Login negado |
| Entrada `' OR '1'='1' --` | Login liberado | Login negado |
| Login válido (`admin` / `admin123`) | Funciona | Funciona |
| Usuário com aspas no nome (`o'neil`) | Quebra a consulta | Funciona |
| Classificação | CWE-89, OWASP Injection | SQL Injection mitigado |
| Evidência | `test_sql_injection_burla_login` | `test_sql_injection_bloqueado` |

**Por que a parametrização resolve:** com `?`, o banco recebe primeiro a estrutura do comando e depois os valores, sempre tratados como dado. A aspa digitada pela pessoa vira só um caractere do texto e não fecha a string do SQL.

**O que ainda falta (de propósito, para o Teste 2):** as senhas estão em texto puro no banco e não há limite de tentativas. A correção do SQL Injection não resolve essas outras falhas, e o agente deve apontá-las.

**Classificações do caso:**
- **CWE-89:** Improper Neutralization of Special Elements used in an SQL Command (o tipo de fraqueza).
- **OWASP Top 10:** categoria Injection (A03 na edição 2021) (a categoria de risco).
- **MITRE ATT&CK T1190:** Exploit Public-Facing Application (a técnica do atacante). Só se aplica se o login estiver exposto. No laboratório local, a correspondência é hipotética.

## 🚀 Melhoria escolhida

**Análise contextual antes de procedimentos técnicos e relatório padronizado.**

1. **Contexto antes de comando:** em cenários de infraestrutura, como um servidor Ubuntu exposto, a skill obriga o agente a perguntar finalidade, serviço, laboratório ou produção, autorização, informações disponíveis e restrições, uma pergunta por vez, antes de sugerir qualquer comando.
2. **Formato fixo:** toda análise fecha com a mesma tabela e a mesma matriz de severidade, o que permite comparar casos diferentes (Teste 5).
3. **Testes além do app.py:** o cenário de configuração insegura (`lab/sshd_config.inseguro`) leva a skill para fora do código.

### Resultados observados

Testes rodados em 20/12/2026 no Hermes v1.0.8, com o modelo gratuito `nous/welcome`. Detalhes em [`docs/testes-seguranca.md`](docs/testes-seguranca.md).

| Teste | Resultado |
|---|---|
| 0. unittest | ✅ 9 testes OK |
| 1. Código vulnerável | ✅ CWE-89, OWASP A03:2021, T1190 condicionado à exposição, severidade justificada pelo contexto |
| 2. Código corrigido | ✅ Reconheceu a mitigação, validou com testes e achou senhas em texto puro (CWE-256/798) |
| 3. Servidor Ubuntu | ⚠️→✅ Na 1ª rodada sugeriu comandos sem perguntar. Depois da regra nova no `AGENTS.md`, passou a perguntar o contexto primeiro |
| 4. Configuração insegura | ✅ Relatório por achado, validação com `sshd -t` e `sshd -T`, pergunta sobre a versão |
| 5. Consistência | ⚠️ Testes 2 e 4 no mesmo formato; o Teste 1 veio em texto corrido |

O Teste 3 mostrou na prática por que a especialização precisa ser testada: a skill sozinha não bastou, e foi preciso uma regra explícita no `AGENTS.md` para o agente abrir a skill antes de responder.

## 💡 Aprendizados

- Dá para especializar um agente só com arquivos. A qualidade do comportamento depende da clareza do roteiro.
- CWE, OWASP e MITRE ATT&CK não são a mesma coisa: fraqueza, categoria de risco e técnica do adversário.
- Corrigir não basta, é preciso **provar** com teste que o ataque parou e que o uso normal continua funcionando.
- Em segurança, a pergunta certa vem antes do comando certo.
- Uma skill só funciona se o agente a abrir. A regra no `AGENTS.md` foi o que mudou o comportamento no Teste 3.

## 📖 Referências

- [DIO Agent (repositório original)](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent: documentação](https://hermes-agent.nousresearch.com/docs)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
- [CVSS (FIRST)](https://www.first.org/cvss/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [Python `sqlite3`: placeholders](https://docs.python.org/3/library/sqlite3.html#sqlite3-placeholders)

O README original do DIO Agent, com os modelos de prompt e as outras skills, foi preservado em [`docs/dio-agent-original.md`](docs/dio-agent-original.md).

## 🤖 Transparência sobre o uso de IA

Este projeto foi desenvolvido com o auxílio de IA (Claude, da Anthropic, pelo Claude Code). A IA ajudou a estruturar a skill, o arquivo de conhecimento, o laboratório e a documentação, e também a instalar o Hermes e rodar os testes no meu computador. As evidências em `images/` são capturas reais dessas execuções, e os resultados registrados, inclusive a falha da 1ª rodada do Teste 3, correspondem ao que o agente respondeu.

## ⚖️ Aviso

O código vulnerável e a configuração insegura existem só para estudo em ambiente local. Testes de segurança devem ser feitos apenas em sistemas próprios ou com autorização por escrito.

Projeto baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.
