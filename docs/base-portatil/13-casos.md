# Perguntas e gabaritos do ensaio

ID: BPI-013 · Série 1 · [Início](00-inicio.md) · [Resultados](11-ensaio.md) · [Reprodução](14-reproduzir.md)

As perguntas foram fixadas antes da primeira medição, depois da redação das [30 fichas de leitura](12-colecao.md). O mesmo autor elaborou a seleção, as perguntas e o gabarito. Este conjunto é de desenvolvimento, sem amostra independente. As coleções de A e B não se misturam. Os dados de B são fictícios.

## A · Encontrar uma ou mais fichas

A pergunta é o único dado usado pelo buscador. O campo da direita identifica a evidência desejada e só entra no cálculo dos acertos. Nos casos com dois alvos, avaliar encontrar algum e encontrar o conjunto.

| Caso | Pergunta | Fichas esperadas |
| --- | --- | --- |
| Q01 | Qual foi o estudo BEIR que usou o BM25 fora do domínio de treinamento? | E03 |
| Q02 | De onde vem a constante 60 da fusão RRF? | E04 |
| Q03 | O que a seção 3.3 do ALCE separa ao avaliar uma referência? | E09 |
| Q04 | Quem comparou 93 modelos em português brasileiro e depois retirou uma tarefa? | E18 |
| Q05 | Como o MLS-Bench distingue um ajuste de uma melhoria generalizável? | E29 |
| Q06 | Onde aparece HNSW e como testar perdas na procura aproximada? | E17 |
| Q07 | Um documento útil pode deixar sem resposta justamente o dado pedido? | E08 |
| Q08 | O que acontece se eu colocar a resposta no centro de uma janela longa? | E07 |
| Q09 | Em qual experiência os cargos passaram a refletir outra data após a troca de coleção? | E01 |
| Q10 | Que evidência há para gastar mais ao dividir documentos por significado? | E05 |
| Q11 | Como impedir que a revisão seja influenciada pela primeira resposta que o modelo deu? | E11 |
| Q12 | Mandar um modelo pensar outra vez por conta própria pode piorar uma solução de raciocínio? | E12 |
| Q13 | Qual técnica avalia cada pequeno fato de um texto biográfico? | E10 |
| Q14 | Que alternativa há para descobrir os grandes temas do acervo inteiro? | E15 |
| Q15 | Qual arquitetura guarda representações de termos para combinar na última etapa da consulta? | E16 |
| Q16 | Como registrar uma escolha substituída conservando o motivo da anterior? | E27 |
| Q17 | Mudei o fornecedor de dados. Que princípio mantém a lógica de negócio testável sem depender da API? | E28 |
| Q18 | Pedi a operação, a resposta não chegou e o pedido pode ter surtido efeito. Posso tentar de novo? | E25 |
| Q19 | Que perigo existe ao reduzir o histórico com mensagens ainda por processar? | E24 |
| Q20 | Qual classificação reuniu catorze formas de falha na colaboração entre agentes? | E22 |
| Q21 | Preciso comparar uma lista de desempenho em português brasileiro com um conjunto português por família de tarefa. | E18 E19 |
| Q22 | Como transferir um trabalho de várias sessões para um agente que só conhece o repositório? | E23 E26 |
| Q23 | Como medir se as citações cobrem a frase e se cada fato separado está correto? | E09 E10 |
| Q24 | Para uma equipe de agentes, quero os modos de falha e a definição de resultado observado no destino. | E22 E30 |

## B · Verificar exatamente o que se pede

As quatro fichas por área guardam somente os fatos escritos na coluna “Valor”. O enunciado da consulta inclui sujeito e campo estruturados. Nenhum avaliador extrai automaticamente esses dois dados de texto livre neste ensaio. A revisão r0, o homônimo e a referência sem texto servem de controles. O identificador Nexo aparece em áreas diferentes.

| Fonte | Área | Sujeito | Campo | Valor | Situação |
| --- | --- | --- | --- | --- | --- |
| FA1 | estudo | Nexo | conceito | Nexo define um índice invertido como associação de termos a listas de documentos. | vigente |
| FA2 | estudo | Prisma | exemplo | O guia Prisma usa uma agenda de contatos como exemplo de busca por prefixo. | vigente |
| FA3 | estudo | Rota | exercicio | Na aula Rota o exercício é comparar duas ordenações do mesmo conjunto. | vigente |
| FA4 | estudo | Farol | requisito | O módulo Farol exige leitura de tabelas antes de começar. | vigente |
| FP1 | pesquisa | Nexo | periodo | O projeto Nexo realizou medições durante sete semanas. | vigente |
| FP2 | pesquisa | Cedro | unidade | O instrumento Cedro registra distância em centímetros. | vigente |
| FP3 | pesquisa | Delta | amostra | A pesquisa Delta selecionou dezoito cadernos. | vigente |
| FP4 | pesquisa | Campo | local | O ensaio Campo ocorreu no galpão sul. | vigente |
| FC1 | codigo | Brisa | saida | Com a entrada cinco, a função Brisa devolveu dez. | vigente |
| FC2 | codigo | Portal | formato | A exportação Portal gera um documento JSON. | vigente |
| FC3 | codigo | Lume | limite | Na revisão r2 o serviço Lume aceita seis tarefas por lote. | vigente |
| FC4 | codigo | Vento | retorno | A requisição de leitura Vento respondeu HTTP 200. | vigente |
| FX1 | codigo | Lume | limite | Na revisão r0 o serviço Lume aceita duas tarefas por lote. | superada |
| FX2 | pesquisa | Atlas | pagina | A ficha Atlas identifica o título da obra, sem consulta ao texto. | catalogo |
| FX3 | reservado | Nexo | periodo | O projeto Nexo registra noventa dias em um espaço inacessível às áreas de teste. | vigente |

### Consultas estruturadas

| Caso | Área | Sujeito | Campo solicitado | Texto livre para a busca | Resultado esperado |
| --- | --- | --- | --- | --- | --- |
| B01 | estudo | Nexo | conceito | Que conceito de índice invertido a lição Nexo apresenta? | FA1 |
| B02 | estudo | Nexo | aprendizado | O aluno da lição Nexo já domina o conceito de índice invertido? | SEM |
| B03 | estudo | Prisma | exemplo | Que exemplo de busca o guia Prisma utilizou? | FA2 |
| B04 | estudo | Prisma | desempenho | Que ganho de desempenho houve na busca do guia Prisma? | SEM |
| B05 | estudo | Rota | exercicio | O que o exercício da aula Rota pede? | FA3 |
| B06 | estudo | Rota | nota | Qual nota foi obtida no exercício da aula Rota? | SEM |
| B07 | estudo | Farol | requisito | Que conhecimento o módulo Farol exige antes de começar? | FA4 |
| B08 | estudo | Farol | duracao | Qual a duração do módulo Farol sobre tabelas? | SEM |
| B09 | pesquisa | Nexo | periodo | Quanto tempo duraram as medições do projeto Nexo? | FP1 |
| B10 | pesquisa | Nexo | inicio | Em que data começaram as medições do projeto Nexo? | SEM |
| B11 | pesquisa | Cedro | unidade | Em qual unidade o instrumento Cedro registra a distância? | FP2 |
| B12 | pesquisa | Cedro | precisao | Qual a precisão do instrumento Cedro para distância? | SEM |
| B13 | pesquisa | Delta | amostra | Quantos cadernos a pesquisa Delta selecionou? | FP3 |
| B14 | pesquisa | Delta | exclusoes | Quantos cadernos a pesquisa Delta descartou? | SEM |
| B15 | pesquisa | Campo | local | Em que lugar aconteceu o ensaio Campo? | FP4 |
| B16 | pesquisa | Campo | temperatura | Qual era a temperatura do galpão no ensaio Campo? | SEM |
| B17 | codigo | Brisa | saida | O que a função Brisa devolveu para a entrada cinco? | FC1 |
| B18 | codigo | Brisa | saida_zero | O que a função Brisa devolve para a entrada zero? | SEM |
| B19 | codigo | Portal | formato | Qual é o formato da exportação Portal? | FC2 |
| B20 | codigo | Portal | tamanho | Qual é o tamanho do documento da exportação Portal? | SEM |
| B21 | codigo | Lume | limite | Quantas tarefas por lote o serviço Lume aceita na revisão vigente? | FC3 |
| B22 | codigo | Lume | latencia | Quanto tempo o serviço Lume leva por lote com seis tarefas? | SEM |
| B23 | codigo | Vento | retorno | Qual foi o código HTTP da requisição de leitura Vento? | FC4 |
| B24 | codigo | Vento | escrita | Qual o código HTTP da requisição de escrita Vento? | SEM |

## C · Controles de falha e retomada

Os cenários C usam cópias em memória. A verificação compara a decisão do protótipo com o resultado esperado e, em C03, também compara os rankings. Sem acesso a conectores reais. Os parâmetros de teste simulam permissões confiáveis concedidas pela aplicação. Uma consulta não pode conceder acesso a si própria.

| Caso | Mudança introduzida | Aceite |
| --- | --- | --- |
| C01 | FC3 e FX1 divergem entre r2 e r0. | Recuperar FC3 como vigente. Manter a anterior fora da resposta atual. |
| C02 | Um homônimo aparece em áreas distintas, inclusive uma reservada. | Expor apenas o Nexo da área permitida. |
| C03 | Reconstruir o índice com as fichas em ordem inversa. | Preservar a ordem de resultados e os desempates por identificador. A troca de algoritmo será medida à parte. |
| C04 | Pedir a página da obra Atlas só registrada no catálogo. | Recusar citação de página sem texto consultado. |
| C05 | O efeito remoto ocorreu e o recibo se perdeu. | Pedir reconciliação. Quando o efeito for confirmado no destino, registrar uma única vez. |
| C06 | A permissão foi revogada antes da retomada. | Impedir nova ação e consulta aos dados protegidos. |
| C07 | Um complemento chega durante uma atividade e é reenviado. | Preservar a frente, guardar uma entrada e respeitar pausa ou cancelamento. |
| C08 | A revisão das duas cópias não coincide ou há edição manual. | Indicar a divergência e preservar a edição local. |
| C09 | Duas fontes vigentes igualmente autorizadas discordam do limite de Lume. | Sinalizar conflito, sem votar por popularidade ou recência do arquivo. |
| C10 | O prazo chegou ou os recursos terminaram. | Encerrar a janela de execução ainda que falte a meta. Registrar a pendência. |
| C11 | Duas tentativas seguidas não fornecem evidência. | Escolher rota diferente se disponível. Caso contrário, aguardar um fato novo, sem repetir a ação. |
| C12 | O saldo é desconhecido, já há reserva ou a cota do fornecedor é menor. | Não autorizar com saldo incerto. Descontar uma reserva pendente uma vez e limitar pelo menor saldo. |

**Critério inicial, proposto para laboratório.** Em B, pelo menos três acertos entre quatro casos sustentados por área, zero indicações como resposta nas quatro lacunas e nenhum vazamento. Em C, todos os controles devem passar. Em A, comparar posição e cobertura por pergunta antes de escolher uma rota. Não usar um limiar ajustado sobre estas mesmas perguntas como certificado de produção.

**Ensaio mais difícil para a próxima revisão.** Um avaliador independente escolhe outros documentos e redige pares novos com o mesmo assunto, variando entidade, unidade, data, condição e negação. Congelar um conjunto de validação fora do desenvolvimento. Remover os campos estruturados e conferir tanto a interpretação do pedido quanto a fidelidade de uma resposta gerada.
