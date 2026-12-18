# DIO Agent — Especialização em Cibersegurança

Este projeto estende o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), um agente de IA mentor de estudos, adicionando uma especialização voltada para **análise de vulnerabilidades e trilha de estudos em cibersegurança**. O agente não foi treinado — ele aprende a partir dos arquivos de skill, conhecimento e persona escritos em Markdown, conforme a arquitetura do projeto original.

## Sobre este fork

Baseado no repositório oficial [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent), criado pela Digital Innovation One como parte do bootcamp de Cibersegurança. Este fork adiciona duas skills voltadas especificamente para segurança da informação, mantendo a estrutura e o funcionamento originais do agente.

## Especialização dada ao agente, e por quê

O objetivo foi transformar o DIO Agent num mentor que, diante de uma vulnerabilidade de segurança, **não responde direto**: ele entende o contexto, avalia impacto, probabilidade e severidade, e orienta a correção — do jeito que um profissional de AppSec faria, em vez de simplesmente entregar a resposta pronta. Essa abordagem foi escolhida porque reforça o aprendizado: o objetivo não é só "consertar o código", mas entender o raciocínio por trás da análise de risco.

## Skills adicionadas

### `vuln-analysis-mentor`

Skill de mentoria em análise de vulnerabilidades de segurança. Segue um roteiro que:
- Analisa o código em busca de falhas de segurança.
- Explica o conceito da vulnerabilidade encontrada e como ela poderia ser explorada.
- Relaciona a falha a classificações reconhecidas (CWE) e técnicas do framework MITRE ATT&CK, quando aplicável.
- Aponta o que foi feito de errado, sugere melhorias e atua como mentor do progresso — sem entregar respostas prontas sem explicação.

### `study-cybersecurity`

Skill que monta uma trilha de estudos guiada em cibersegurança, ajudando o usuário a planejar e acompanhar seu progresso de aprendizado na área.

## Arquivos criados ou alterados

| Arquivo | O que foi feito |
|---|---|
| `skills/vuln-analysis-mentor/SKILL.md` | Roteiro que o agente segue para conduzir a análise de vulnerabilidades |
| `skills/study-cybersecurity/SKILL.md` e `README.md` | Roteiro e explicação da skill de trilha de estudos |
| `agent/persona.md` | Acrescentado trecho definindo a especialização do agente em segurança |
| `AGENTS.md` | Adicionada uma linha na tabela de skills para cada uma das duas skills novas, indicando ao agente quando usá-las |

> Este projeto optou por não criar o arquivo `agent/knowledge/security-basics.md`, sugerido no enunciado original, por orientação da instrutora do curso de que esse arquivo não é obrigatório para a entrega.

## Teste prático: identificando e corrigindo uma SQL Injection

Para validar a skill `vuln-analysis-mentor`, foi criado um `app.py` de teste com uma função de login que monta a consulta SQL por concatenação de strings — uma vulnerabilidade clássica de SQL Injection.

**Código vulnerável (antes):**
```python
query = "SELECT 1 FROM usuarios WHERE username = '" + usuario + "' AND password = '" + senha + "' LIMIT 1"
cursor.execute(query)
```

**Análise do agente** (via skill `vuln-analysis-mentor`, rodando no Hermes):
- **Falha principal:** a função monta a consulta SQL com concatenação de string usando a entrada do usuário diretamente, sem sanitização — uma injeção SQL clássica (**CWE-89**).
- **Como poderia ser explorada:** um valor malicioso no campo de usuário (como `admin' OR '1'='1' -- `) pode alterar a lógica da cláusula `WHERE`, permitindo bypass de autenticação.
- **Classificação MITRE ATT&CK:** técnicas **T1190** (Exploit Public-Facing Application) e **T1078** (Valid Accounts) podem se aplicar, dependendo do contexto de exposição da aplicação.
- **Observação adicional:** o agente identificou um segundo problema, não óbvio à primeira vista — a comparação de senha era feita em texto puro, sem hash, o que indica ausência de hashing seguro (ex.: Argon2id ou bcrypt) caso as senhas estivessem armazenadas dessa forma no banco.

**Correção aplicada (depois):**
```python
cursor.execute(
    "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
    (usuario, senha),
)
```

A correção usa parâmetros vinculados (`?` + tupla de valores), mantendo os dados do usuário separados do comando SQL, o que elimina a possibilidade de injeção.

Após a correção, uma nova análise foi solicitada ao agente para confirmar que a vulnerabilidade original havia sido mitigada.

## Como rodar o agente

1. Instale o harness compatível (ex.: Hermes, conforme a documentação do projeto original).
2. Clone este repositório: `git clone https://github.com/ryandaora143-lang/PROJETO-AGENTE-IA.git`
3. Abra a pasta do projeto no harness escolhido — ele lê o `AGENTS.md` automaticamente.
4. **Importante:** rode o harness com o terminal aberto *dentro* da pasta do projeto; aberto em outro lugar, ele não encontra os arquivos.
5. Converse com o agente normalmente; ele reconhece quando aplicar as skills de segurança com base no contexto da conversa.

## Evidências

Prints da análise do `app.py` (vulnerabilidade e correção) disponíveis na pasta `IMAGENS/`.
