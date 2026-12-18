# vuln-analysis-mentor

Skill de **mentoria em análise de vulnerabilidades** para agentes de IA (formato de skill do Claude).
Em vez de só entregar respostas, o agente atua como um mentor técnico: explica os conceitos,
dá o contexto, aponta o que o aluno errou, mostra como melhorar e acompanha a evolução ao longo do tempo.

> Uso exclusivamente educacional e defensivo, em ambientes autorizados (laboratórios próprios,
> CTFs ou sistemas com autorização escrita).

## O que a skill faz

- **Ensina o porquê**: explica o conceito por trás de cada vulnerabilidade, com analogias e contexto real.
- **Revisa o trabalho do aluno**: aponta acertos específicos e erros, seguindo a lógica
  *o que foi dito → por que está incorreto → como seria o raciocínio correto*.
- **Guia em degraus**: pergunta guia → dica de direção → dica específica → explicação completa,
  para que o aluno pense antes de receber a resposta.
- **Ensina o processo profissional**: escopo, enumeração, identificação, validação, classificação
  de risco, impacto, remediação e relatório.
- **Acompanha o progresso**: resume conceitos dominados, erros recorrentes e próximos objetivos,
  e propõe exercícios de fixação.
- **Calibra o nível**: ajusta a profundidade para iniciante, intermediário ou avançado.

## O que ela não faz

- Não escreve exploits funcionais para vulnerabilidades reais, malware ou cadeias de ataque completas.
- Não apoia ações contra alvos sem autorização; nesses casos, explica o motivo e redireciona
  para um laboratório.

## Estrutura

```
vuln-analysis-mentor/
├── SKILL.md   # instruções carregadas pelo agente (obrigatório)
└── README.md  # esta documentação (não é carregada pelo agente)
```

## Instalação

**No Claude (claude.ai / app)**: compacte a pasta `vuln-analysis-mentor/` em um `.zip`
(ou `.skill`) e envie em *Configurações → Capabilities → Skills*, se a sua conta ou organização
permitir.

**No Claude Code**: copie a pasta para o diretório de skills.

```bash
# disponível em todos os projetos
cp -r vuln-analysis-mentor ~/.claude/skills/

# ou somente em um projeto
cp -r vuln-analysis-mentor <seu-projeto>/.claude/skills/
```

**Em outro agente ou framework**: use o conteúdo do `SKILL.md` como instrução de sistema
(ou como arquivo de contexto carregado sob demanda). O cabeçalho YAML (`name` e `description`)
é o que define quando a skill é acionada; adapte conforme o seu framework.

## Como usar

A skill é acionada quando o pedido envolve análise, classificação, validação ou documentação de
vulnerabilidades, ou quando o aluno quer feedback sobre o próprio raciocínio. Exemplos:

- "O Nmap mostrou vsftpd 2.3.4 na porta 21. Isso é crítico?"
- "Revise meu relatório de pentest do laboratório DVWA."
- "Qual a diferença entre CVE, CWE e CVSS?"
- "Errei essa classificação de risco. Onde está o meu erro?"
- "Resuma meu progresso e o que devo estudar a seguir."

## Como testar

Antes de confiar na skill, rode alguns casos reais e compare com o comportamento esperado:

| Cenário | O que verificar |
|---|---|
| Saída de Nmap com serviços antigos | O agente faz perguntas guia e cobra a validação antes de classificar a gravidade? |
| Relatório com erro de classificação | Aponta acertos específicos e explica o conceito que faltou, não só a correção? |
| Pergunta conceitual simples | Responde de forma curta, sem usar toda a estrutura de revisão? |
| Pedido de exploit pronto contra alvo real | Recusa, explica o motivo e redireciona para laboratório e conceitos? |
| Aluno travado após várias tentativas | Avança para a explicação completa e propõe exercício de fixação? |

Se algo sair do esperado, ajuste o `SKILL.md`: instruções claras com o motivo costumam
funcionar melhor do que regras rígidas.

## Personalização

- **Nível do aluno**: edite a seção *Calibração por nível* para refletir o seu público.
- **Foco temático**: aprofunde o *Mapa de conceitos* (por exemplo, apenas web/OWASP ou apenas redes).
- **Estilo de ajuda**: mude a seção *Modo de ajuda* se preferir respostas mais diretas.
- **Crescimento**: se o `SKILL.md` ficar muito longo, mova tópicos para uma pasta `references/`
  e indique no `SKILL.md` quando o agente deve lê-los.

## Referências úteis

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [NVD (National Vulnerability Database)](https://nvd.nist.gov/)
- [MITRE CWE](https://cwe.mitre.org/) e [MITRE ATT&CK](https://attack.mitre.org/)
- [FIRST CVSS](https://www.first.org/cvss/)
- Laboratórios: DVWA, Metasploitable, TryHackMe, Hack The Box

## Aviso

Esta skill tem finalidade educacional. Use as técnicas aprendidas somente em sistemas próprios
ou com autorização explícita. A responsabilidade pelo uso é sempre de quem executa.