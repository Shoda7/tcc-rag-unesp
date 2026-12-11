# As 50 perguntas da avaliação

Conjunto de avaliação do sistema (`data/eval_set.json`): **50 consultas**, **26 lexicais** (escritas com as palavras da própria norma, como numa busca por palavra-chave) e **24 semânticas** (escritas como uma pessoa perguntaria, sem copiar o texto da norma). Cada uma tem a resolução que a responde; ao todo são 25 resoluções diferentes do corpus congelado.

As 50 foram usadas na avaliação da recuperação (MRR dos quatro métodos de busca). As 24 semânticas também foram enviadas ao modelo de linguagem no experimento de geração (coluna **Geração**, com o código da pergunta em `data/geracao/perguntas.json`). Esse experimento tem 40 perguntas: além dessas 24, há 16 criadas só para ele, listadas no fim deste arquivo.

| Nº | Pergunta | Tipo | Resolução que responde | Geração |
|---:|---|---|---|---|
| 01 | aproveitamento de estudos de alunos de graduação | Lexical | Res. 23/2018 | — |
| 02 | Como um aluno pode abreviar o tempo de conclusão do curso? | Semântica | Res. 23/2018 | g01 |
| 03 | normas gerais calendário escolar graduação 2025 | Lexical | Res. 68/2024 | — |
| 04 | Quais são os prazos e períodos do ano letivo dos cursos de graduação? | Semântica | Res. 68/2024 | g02 |
| 05 | bolsas de extensão universitária para estudantes de graduação | Lexical | Res. 73/2017 | — |
| 06 | Posso receber bolsa para participar de projetos de extensão da UNESP? | Semântica | Res. 73/2017 | g03 |
| 07 | auxílio acadêmico PROEX PROGRAD PROPE | Lexical | Res. 4/2017 | — |
| 08 | Quais são os tipos de apoio financeiro disponíveis para alunos da UNESP? | Semântica | Res. 4/2017 | g04 |
| 09 | sistema institucional EVoto votação eletrônica UNESP | Lexical | Res. 18/2016 | — |
| 10 | Como funciona a votação eletrônica nas eleições da universidade? | Semântica | Res. 18/2016 | g05 |
| 11 | reingresso de alunos nos cursos de graduação da UNESP | Lexical | Res. 57/2019 | — |
| 12 | É possível retomar um curso de graduação após abandono ou cancelamento? | Semântica | Res. 57/2019 | g06 |
| 13 | política de acesso aberto produção intelectual UNESP | Lexical | Res. 8/2021 | — |
| 14 | mobilidade acadêmica internacional pós-graduação stricto sensu | Lexical | Res. 58/2024 | — |
| 15 | Posso fazer parte do meu doutorado em uma universidade estrangeira? | Semântica | Res. 58/2024 | g07 |
| 16 | Programa de Mobilidade Acadêmica Nacional pós-graduação | Lexical | Res. 64/2024 | — |
| 17 | recursos financeiros para bolsas em convênios e contratos com entidades | Lexical | Res. 44/2019 | — |
| 18 | normas gerais calendário escolar graduação 2020 | Lexical | Res. 73/2019 | — |
| 19 | regimento geral programas residência área profissional saúde UNESP | Lexical | Res. 27/2023 | — |
| 20 | Quais são as regras para residentes entregarem o trabalho de conclusão? | Semântica | Res. 27/2023 | g08 |
| 21 | utilização da Inteligência Artificial na UNESP | Lexical | Res. 13/2025 | — |
| 22 | Posso usar ChatGPT e ferramentas de IA nos meus trabalhos acadêmicos na UNESP? | Semântica | Res. 13/2025 | g09 |
| 23 | Regulamento Pós-graduação lato sensu modalidade especialização UNESP | Lexical | Res. 51/2024 | — |
| 24 | Como funciona um curso de especialização na UNESP e quais são os requisitos? | Semântica | Res. 51/2024 | g10 |
| 25 | normas para transferência de alunos nos cursos de graduação | Lexical | Res. 77/2019 | — |
| 26 | Como posso me transferir de outra universidade para a UNESP? | Semântica | Res. 77/2019 | g11 |
| 27 | normas gerais calendário escolar graduação 2017 | Lexical | Res. 81/2016 | — |
| 28 | normas gerais calendário escolar graduação 2018 | Lexical | Res. 76/2017 | — |
| 29 | normas Concurso Vestibular UNESP 2017 | Lexical | Res. 61/2016 | — |
| 30 | Quais são as modalidades de ingresso e cotas sociais no vestibular da UNESP? | Semântica | Res. 61/2016 | g12 |
| 31 | Concurso Vestibular UNESP Meio de Ano 2017 | Lexical | Res. 27/2017 | — |
| 32 | inovação propriedade intelectual licenciamento tecnologia UNESP | Lexical | Res. 35/2020 | — |
| 33 | Como a UNESP protege invenções e patentes desenvolvidas por pesquisadores? | Semântica | Res. 35/2020 | g13 |
| 34 | emissão e registro de diploma de graduação por meio digital | Lexical | Res. 22/2021 | — |
| 35 | O diploma da UNESP pode ser emitido de forma digital e tem validade jurídica? | Semântica | Res. 22/2021 | g14 |
| 36 | emissão diploma pós-graduação stricto sensu por meio digital UNESP | Lexical | Res. 50/2024 | — |
| 37 | curricularização da extensão universitária nos cursos de graduação UNESP | Lexical | Res. 41/2021 | — |
| 38 | Atividades de extensão são obrigatórias na grade curricular da graduação? | Semântica | Res. 41/2021 | g15 |
| 39 | Regimento Geral da Extensão Universitária e Cultura na UNESP | Lexical | Res. 69/2022 | — |
| 40 | Quais são as regras gerais para projetos e programas de extensão na UNESP? | Semântica | Res. 69/2022 | g16 |
| 41 | Programa de Pós-doutorado na UNESP | Lexical | Res. 12/2025 | — |
| 42 | Quais são as condições e requisitos para realizar um pós-doutorado na UNESP? | Semântica | Res. 12/2025 | g17 |
| 43 | Um aluno com desempenho excepcional pode se formar antes do prazo mínimo do curso? | Semântica | Res. 23/2018 | g18 |
| 44 | Qual pró-reitoria coordena as bolsas de extensão universitária para graduandos? | Semântica | Res. 73/2017 | g19 |
| 45 | É possível cursar disciplinas no exterior mantendo vínculo com programa de pós-graduação da UNESP? | Semântica | Res. 58/2024 | g20 |
| 46 | Posso cursar disciplinas em outra universidade brasileira durante meu programa de pós-graduação? | Semântica | Res. 64/2024 | g21 |
| 47 | Existe prazo máximo para solicitar reingresso em curso de graduação na UNESP? | Semântica | Res. 57/2019 | g22 |
| 48 | Como é realizada a eleição eletrônica de dirigentes e órgãos colegiados da UNESP? | Semântica | Res. 18/2016 | g23 |
| 49 | A UNESP exige que teses e dissertações sejam disponibilizadas em acesso aberto? | Semântica | Res. 8/2021 | g24 |
| 50 | prazo entrega Trabalho de Conclusão de Residência TCR após defesa | Lexical | Res. 27/2023 | — |

## As 16 perguntas criadas só para o experimento de geração

Não fazem parte das 50 acima. As respondíveis têm resposta de referência tirada do texto da resolução; as sem resposta testam se o modelo admite que não encontrou a informação em vez de inventar.

| Código | Pergunta | Situação | Resolução que responde |
|---|---|---|---|
| g25 | Quais tipos de bolsa podem ser pagas com recursos de convênios e contratos da UNESP e quem pode recebê-las? | Respondível | Res. 44/2019 |
| g26 | Até que data os alunos da graduação da UNESP podem renovar a matrícula para o ano letivo de 2020? | Respondível | Res. 73/2019 |
| g27 | Até que data deve ser concluído o processo seletivo de transferência para o início do ano letivo de 2018 na graduação da UNESP? | Respondível | Res. 76/2017 |
| g28 | Quem pode se candidatar ao Vestibular Unesp Meio de Ano 2017? | Respondível | Res. 27/2017 |
| g29 | Os diplomas de mestrado e doutorado da UNESP são emitidos em formato digital? | Respondível | Res. 50/2024 |
| g30 | Até que data as unidades da UNESP devem fixar o calendário escolar dos cursos de graduação para o ano letivo de 2017? | Respondível | Res. 81/2016 |
| g31 | Qual é o horário de funcionamento da biblioteca da Faculdade de Ciências de Bauru? | Sem resposta (assunto fora do corpus) | — |
| g32 | Como solicito autorização para estacionar meu carro no câmpus de Bauru? | Sem resposta (assunto fora do corpus) | — |
| g33 | Como me conecto à rede Wi-Fi eduroam nos câmpus da UNESP? | Sem resposta (assunto fora do corpus) | — |
| g34 | Qual linha de ônibus passa na frente da Faculdade de Ciências de Bauru? | Sem resposta (assunto fora do corpus) | — |
| g35 | Quais são os horários de funcionamento da piscina e das quadras esportivas da UNESP de Bauru? | Sem resposta (assunto fora do corpus) | — |
| g36 | Qual é o cardápio do restaurante universitário desta semana? | Sem resposta (tema aparece, o dado pedido não) | — |
| g37 | Qual é o valor atual da bolsa de iniciação científica da Fapesp? | Sem resposta (tema aparece, o dado pedido não) | — |
| g38 | Qual é o salário de um professor assistente doutor da UNESP em 2026? | Sem resposta (tema aparece, o dado pedido não) | — |
| g39 | Qual foi a nota de corte do curso de Sistemas de Informação de Bauru no vestibular de 2026? | Sem resposta (tema aparece, o dado pedido não) | — |
| g40 | Quando será a próxima colação de grau dos formandos de Sistemas de Informação de Bauru? | Sem resposta (tema aparece, o dado pedido não) | — |

*Gerado a partir de `data/eval_set.json` e `data/geracao/perguntas.json`.*
