# O que mudou quando trocamos a busca

ID: BPI-011 · Ensaio de desenvolvimento de 25/12/2026 · [Início](00-inicio.md) · [Coleção](12-colecao.md) · [Casos](13-casos.md) · [Código e reprodução](14-reproduzir.md)

**Decisão provisória.** Começar com busca textual por ficha e manter a busca por pedaços de palavras como alternativa. O índice de trigramas foi o melhor em cobertura neste corpus curto. O custo por consulta foi mais elevado. O resultado não demonstra a superioridade de vetores, de busca híbrida semântica ou de qualquer modelo. Nenhum deles foi executado neste teste.

O ganho mais importante está na pergunta que todos os métodos perderam. Em Q11, a consulta sobre uma revisão influenciada pela primeira resposta deveria recuperar E11, sobre perguntas de verificação independentes. As quatro listas de três candidatos deixaram essa ficha de fora. Apenas reenviar o mesmo texto por outra rota lexical teria falhado. A alternativa experimental é decompor a consulta em viés de ancoragem e verificação independente e buscar uma vez por cada hipótese, registrando o custo. Conservar Q11 sem alterações no resultado original.

## A · Busca nas 30 fichas

24 perguntas, uma ficha esperada em vinte casos e duas nos demais. O gabarito foi definido antes da execução. A mesma pessoa que escreve o gabarito pode favorecer certos termos. A medição avalia o índice sobre fichas curtas de autoria própria, sem consultar os textos integrais originais. Ela não mede a qualidade de respostas de um modelo.

| Método | Acerto no topo | Alguma esperada no trio | Recall médio a 3 | MRR | nDCG a 3 | p50 / p95 em ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BM25 em janelas de 35 palavras | 20/24 | 21/24 | 85,42% | 0,8625 | 0,8402 | 0,0234 / 0,0355 |
| BM25 por ficha | 21/24 | 22/24 | 89,58% | 0,8889 | 0,8797 | 0,0241 / 0,0725 |
| BM25 com trigramas de caracteres | 21/24 | 23/24 | 95,83% | 0,9205 | 0,9276 | 0,1915 / 0,2446 |
| Fusão RRF de palavras e trigramas | 21/24 | 22/24 | 91,67% | 0,9062 | 0,8979 | 0,2278 / 0,2870 |

- **Acerto no topo ou no trio** conta perguntas com pelo menos uma ficha esperada nessa posição ou conjunto. **Recall a 3** mede por pergunta qual fração de todas as fichas esperadas apareceu nas três posições. A média dá o mesmo peso a cada pergunta.
- **MRR** é a média do inverso da primeira posição relevante, valendo zero se ausente. A lista RRF inclui somente itens presentes nos dez primeiros de algum canal. Os demais métodos mantêm resultados com evidência lexical positiva. **nDCG a 3** premia fichas relevantes no começo da lista, com relevância binária e desconto logarítmico, normalizado pela ordenação ideal.
- **Latência** é o tempo da consulta com o índice em memória. Foram cinco passagens pelas 24 perguntas, 120 observações por método, em um processo Python 3.13.15 no Windows. Mediana e percentil 95 por posto. A construção conjunta levou 53,137 ms com rastreamento de alocações ativo e pico de 1.206.104 bytes rastreados pelo Python. Não é a memória total do processo, medição de energia ou latência de ponta a ponta.
- **Limitação amostral.** Uma única pergunta muda o acerto em cerca de 4,17 pontos percentuais. A janela de 35 palavras é um contraste deliberado para notas pequenas. Não transportar esse tamanho para livros ou manuais.

### Em que as rotas discordaram

1. Q10, sobre custo da divisão por significado, foi melhor com a janela curta. Por ficha, a resposta adequada E05 caiu para terceiro lugar. A janela pode destacar uma expressão pouco frequente.
2. Em Q13 só os trigramas recuperaram E10 no trio. Isso é compatível com a aproximação entre “biográfico” e “biografias”. O teste não isolou o efeito dessa palavra.
3. Q23 precisa de E09 e E10. O BM25 por ficha acertou o primeiro e perdeu o segundo. Um indicador que só verifica o primeiro acerto ocultaria a lacuna.
4. Em Q14, um falso vizinho apareceu primeiro nos trigramas. Fusão por posição e BM25 recuperaram E15 no topo. Conservar a lista de divergências é mais útil que declarar um vencedor geral.

### Três primeiros identificadores, em ordem

| Caso | Alvo | Janelas | Ficha | Trigramas | Fusão |
| --- | --- | --- | --- | --- | --- |
| Q01 | E03 | E03 E10 E19 | E03 E10 E02 | E03 E02 E10 | E03 E02 E10 |
| Q02 | E04 | E04 | E04 | E04 E11 E21 | E04 E11 E21 |
| Q03 | E09 | E09 E03 E14 | E09 E14 E03 | E09 E16 E01 | E09 E14 E03 |
| Q04 | E18 | E18 E19 E01 | E18 E19 E30 | E18 E19 E02 | E18 E19 E02 |
| Q05 | E29 | E29 E12 | E29 E12 | E29 E03 E12 | E29 E12 E03 |
| Q06 | E17 | E17 E04 E26 | E17 E04 E26 | E17 E02 E26 | E17 E04 E26 |
| Q07 | E08 | E14 E25 E01 | E08 E12 E14 | E08 E05 E01 | E08 E25 E01 |
| Q08 | E07 | E07 E10 E12 | E07 E10 E14 | E07 E05 E22 | E07 E01 E12 |
| Q09 | E01 | E29 E01 E27 | E01 E29 E26 | E01 E26 E13 | E01 E26 E29 |
| Q10 | E05 | E05 E28 E16 | E16 E13 E05 | E07 E05 E04 | E16 E05 E13 |
| Q11 | E11 | E01 E12 E22 | E12 E01 E22 | E01 E18 E06 | E01 E12 E18 |
| Q12 | E12 | E12 E09 E28 | E12 E09 E20 | E12 E13 E28 | E12 E20 E28 |
| Q13 | E10 | E16 E11 E09 | E11 E16 E04 | E10 E11 E27 | E11 E16 E09 |
| Q14 | E15 | E15 E16 E10 | E15 E16 E10 | E18 E15 E16 | E15 E16 E18 |
| Q15 | E16 | E16 E06 E18 | E16 E06 E23 | E16 E27 E01 | E16 E23 E06 |
| Q16 | E27 | E27 E21 E26 | E27 E21 E26 | E27 E21 E20 | E27 E21 E26 |
| Q17 | E28 | E28 E14 E10 | E28 E14 E10 | E28 E12 E20 | E28 E12 E14 |
| Q18 | E25 | E25 E12 E10 | E25 E12 E10 | E25 E24 E30 | E25 E10 E30 |
| Q19 | E24 | E24 | E24 | E24 E06 E13 | E24 E06 E13 |
| Q20 | E22 | E22 E18 E06 | E22 E18 E21 | E22 E21 E18 | E22 E18 E21 |
| Q21 | E18 E19 | E19 E02 E18 | E19 E18 E02 | E18 E19 E02 | E18 E19 E02 |
| Q22 | E23 E26 | E23 E26 E12 | E26 E23 E20 | E23 E26 E20 | E23 E26 E20 |
| Q23 | E09 E10 | E09 E16 E04 | E09 E04 E16 | E09 E10 E04 | E09 E04 E10 |
| Q24 | E22 E30 | E30 E22 E26 | E22 E30 E26 | E22 E30 E23 | E22 E30 E26 |

## B · Doze pares com e sem resposta

A comparação usa uma regra ingênua que sempre indica o primeiro candidato e outra que exige mesma área autorizada, revisão válida, sujeito e campo exatos, ausência de conflito e recuperação entre três candidatos. O resultado é um identificador de evidência ou uma recusa. Não há interpretação automática da pergunta, julgamento de linguagem natural nem texto livre gerado.

| Área | Primeiro candidato correto em 4 | Indicações indevidas em 4 lacunas | Com filtro, acertos em 4 | Com filtro, indevidas em 4 |
| --- | ---: | ---: | ---: | ---: |
| Aprendizagem | 4 | 4 | 4 | 0 |
| Pesquisa | 4 | 4 | 4 | 0 |
| Programação | 4 | 4 | 4 | 0 |
| Total | 12 | 12 | 12 | 0 |

**O que explica a diferença.** O protótipo recebe campos estruturados de uma fonte confiável e pergunta por essas propriedades. Verificar se a ficha contém exatamente aquele campo é muito mais fácil que interpretar um parágrafo livre. A área permitida é simulada pelo próprio roteiro. Não há autenticação real. O teste não mede invenções do modelo. Ele mostra o risco de transformar todos os candidatos em resposta e o valor de recusar quando falta a propriedade solicitada.

Exemplo concreto em B17 e B18. Há um caso em que a entrada cinco retornou dez. A entrada zero nunca foi testada. Indicar FC1 como confirmação do comportamento para zero seria extrapolar o ensaio. A resposta apropriada informa qual entrada foi observada e mantém a outra em aberto.

## C · Continuidade e limites

Passaram 12 dos 12 [controles sintéticos](13-casos.md). Foram exercitadas decisões sobre versões, homônimos, reconstrução, falta de texto, efeito incerto, revogação, mensagens repetidas, cópias divergentes, conflito, prazo, estagnação e saldo. C03 reconstrói as listas em ordem inversa e confirma o mesmo desempate. C05 representa o recibo por um conjunto em memória. C08 compara marcadores de revisão. Não simularam falha elétrica, concorrência real, bloqueio de rede, efeito externo, autorização de sistema ou troca física de hardware.

**Impressão digital do resultado determinístico** · `3fdd778913254bd9befb0de6ce4d00074b08786494624fddbff089ea6363e6ed`. Inclui rankings, identificadores de respostas e controles, excluindo medidas de tempo e memória.

## O que justificaria mudar a decisão

Reservar consultas inéditas com julgamentos independentes. Incluir código, tabelas, versões, erros de OCR, nomes técnicos em inglês em perguntas em português e perguntas fora do acervo. Comparar busca textual, embeddings multilíngues, fusão e reordenação mantendo o mesmo conjunto permitido. Analisar acertos e regressões pareados, uso de memória, tempo e custo por resposta sustentada. Não promover uma opção que revele outra área ou apresente uma referência sem suporte, mesmo que a média melhore.
