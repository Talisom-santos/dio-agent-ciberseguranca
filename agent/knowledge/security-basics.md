# Fundamentos de segurança da informação

Base conceitual para as análises da skill `skills/vulnerability-analysis/SKILL.md`. Este arquivo é referência: ele não substitui a investigação do contexto de cada caso.

## 1. Conceitos essenciais

| Conceito | O que é | Exemplo |
|---|---|---|
| **Ativo** | Tudo que tem valor e precisa de proteção: dados, sistemas, serviços, pessoas, reputação | O banco de usuários de um sistema de login |
| **Vulnerabilidade** | Uma fraqueza que pode ser aproveitada | Consulta SQL montada concatenando o que o usuário digitou |
| **Ameaça** | Quem ou o que pode causar dano aproveitando uma vulnerabilidade | Um atacante na internet, um funcionário mal-intencionado, uma falha de disco |
| **Exploração** | O ato de usar a vulnerabilidade na prática | Digitar `admin' --` no campo de usuário |
| **Impacto** | O tamanho do dano se a exploração acontecer | Acesso à conta de administrador |
| **Probabilidade** | A chance de a exploração acontecer naquele contexto | Alta se o login está na internet; baixa se só roda no seu notebook |
| **Risco** | A combinação de ameaça, vulnerabilidade, impacto e probabilidade | Vulnerabilidade grave em sistema isolado pode ter risco menor que uma média em sistema exposto |
| **Severidade** | A classificação do risco para priorizar (Informativa, Baixa, Média, Alta, Crítica) | SQL Injection em login público: Crítica |
| **Mitigação** | Uma medida que reduz o risco, sem necessariamente eliminar a causa | Um WAF bloqueando padrões de SQL Injection |
| **Correção** | Uma medida que elimina a causa raiz | Trocar a concatenação por consulta parametrizada |

Regra prática: **vulnerabilidade sem ameaça e sem exposição ainda é risco**, só que menor. Sempre avalie o contexto.

## 2. Tríade CIA

Os três pilares que uma falha pode comprometer:

- **Confidencialidade:** só quem tem permissão acessa a informação.
  Comprometida quando: um SQL Injection lê a tabela de senhas; um backup fica público em um bucket.
- **Integridade:** a informação só é alterada por quem pode e do jeito certo.
  Comprometida quando: um atacante altera saldos pelo banco; um pacote de software é adulterado.
- **Disponibilidade:** a informação e o serviço estão acessíveis quando precisam estar.
  Comprometida quando: um ransomware criptografa o servidor; um serviço cai por excesso de requisições.

Toda avaliação de impacto deve dizer quais dos três pilares são afetados.

## 3. Referências e classificações

Cada referência responde uma pergunta diferente. Não trate como sinônimos.

| Referência | Pergunta que responde | Quando usar |
|---|---|---|
| **CWE** (Common Weakness Enumeration, MITRE) | Que **tipo de fraqueza** existe no código ou no projeto? | Ao apontar a causa de uma falha. Ex.: CWE-89, SQL Injection |
| **OWASP Top 10** | Em qual **categoria dos riscos mais críticos** de aplicações web isso se encaixa? | Para comunicar o risco em aplicações web. Ex.: Injection (A03 na edição 2021). Confira a edição vigente em owasp.org |
| **MITRE ATT&CK** | Que **técnica um adversário** usaria? | Ao descrever o comportamento do atacante. Ex.: T1190, Exploit Public-Facing Application, só quando a aplicação está exposta |
| **CVSS** (FIRST) | Qual a **severidade técnica** em uma escala de 0 a 10? | Para pontuar uma vulnerabilidade com métricas padronizadas |
| **NIST Cybersecurity Framework** | Como **organizar o programa de segurança** de uma organização? | Para planejar controles: Governar, Identificar, Proteger, Detectar, Responder, Recuperar (versão 2.0) |

### Sobre o CVSS

O CVSS pontua com métricas como vetor de ataque (rede, adjacente, local, físico), complexidade, privilégios exigidos, interação do usuário e impacto em confidencialidade, integridade e disponibilidade.

Limitações: a nota base não conhece o seu ambiente nem o valor do seu dado. Por isso, use o CVSS como complemento, nunca sem dizer quais métricas foram assumidas, e nunca invente uma nota quando faltam informações.

## 4. Boas práticas de segurança

- **Menor privilégio:** cada usuário, serviço e processo tem só as permissões de que precisa. Ex.: a aplicação acessa o banco com um usuário que não pode apagar tabelas.
- **Validação e sanitização de entradas:** toda entrada externa é não confiável. Valide tipo, tamanho e formato no servidor, preferindo listas do que é permitido.
- **Consultas parametrizadas:** o comando SQL e os dados viajam separados, então o banco nunca interpreta o dado como comando. É a defesa principal contra SQL Injection.
- **Gerenciamento de credenciais:** senhas de usuários guardadas com hash lento e salt (bcrypt, scrypt, Argon2, PBKDF2); segredos fora do código e fora do Git (variáveis de ambiente, cofres de segredo).
- **Atualizações:** aplique correções de segurança com rotina, priorizando o que está exposto.
- **Monitoramento de logs:** registre autenticações, erros e ações administrativas, e revise. Sem log, não há como detectar nem investigar.
- **Controle de acesso:** autenticação forte (MFA quando possível) e autorização verificada no servidor a cada ação.
- **Segregação de ambientes:** desenvolvimento, teste e produção separados, sem dados reais fora de produção.
- **Backup e recuperação:** backups regulares, protegidos e **testados**, com pelo menos uma cópia fora do ambiente principal.
- **Desenvolvimento seguro:** revisão de código, análise estática, testes de segurança e dependências atualizadas no fluxo de desenvolvimento (DevSecOps).

## 5. Ética

Testes de segurança só em ambientes próprios ou com autorização por escrito. Testar sistemas de terceiros sem autorização é ilegal no Brasil (Lei 12.737/2012) e em muitos outros países.
