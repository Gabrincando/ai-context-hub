# Antes de responder, o que me faria mudar de conclusão?

ID: BPI-004 · [Início](00-inicio.md) · [Busca](03-busca.md) · [Casos de teste](13-casos.md) · [Refutação](16-refutacao.md)

**Regra de uso.** Para cada afirmação que altera a resposta, identificar o dado necessário, onde foi visto e o que o contradiz. Se a conclusão exigir uma condição que a passagem não mostra, relatar a parte demonstrada e delimitar a lacuna. Para ações, exigir também evidência do efeito no destino.

## Um exemplo que diferencia resposta, história e motivo

A pergunta é “O limite vigente do serviço Lume é seis porque a latência melhorou?”. Nos [dados fictícios](13-casos.md), FC3 estabelece seis tarefas por lote em r2. FX1 documenta duas em r0, já superada. Nenhum desses trechos fornece latência ou explica a mudança.

> O limite documentado na r2 é de seis tarefas por lote. Na r0 eram duas. A causa da alteração e o tempo de processamento não foram registrados nessas fichas.

A confiança sobre o primeiro número não se transfere ao motivo. Se a pergunta for “Como mudou?”, há duas fontes úteis. Se pedir “Por que mudou?”, a pessoa precisa do registro de decisão, experimento ou justificativa. Uma linha de tempo sozinha não resolve a causalidade.

## Passo a passo da revisão

1. **Especificar o pedido em termos observáveis.** Identificar entidade, atributo, condição de entrada, população, unidade, data, revisão, local e ações permitidas. Sublinhar negações e quantificadores. “Às vezes” não sustenta “sempre”. “Não retornou dez” exclui um valor, sem identificar o resultado.
2. **Dividir a resposta em afirmações verificáveis.** Uma afirmação por linha na ficha de auditoria. Quantidade e causa pertencem a linhas diferentes. A inspiração é a decomposição em fatos de [FActScore](https://arxiv.org/abs/2305.14251), com julgamento adequado ao domínio.
3. **Construir uma pergunta que possa contrariar a hipótese.** Se a ideia é adotar vetores, perguntar em quais consultas o texto já acerta, quais regressões surgem e se o ganho permanece com nomes, códigos e perguntas sem resposta. Se o dado for uma versão, procurar errata e revisão posterior.
4. **Separar a verificação do rascunho.** Fazer uma consulta independente com a pergunta, as condições e o conjunto permitido. Pedir a melhor evidência e uma exceção, sem mostrar a resposta desejada. [Chain-of-Verification](https://aclanthology.org/2024.findings-acl.212/) estudou essa separação. Outro agente com as mesmas fontes e o mesmo viés ainda pode errar junto.
5. **Identificar o tipo de prova.** Fonte normativa atual para uma regra, observação do destino para uma ação, experimento comparável para desempenho, catálogo editorial para a edição. Uma prova de acesso não comprova o conteúdo. [Sufficient Context](https://arxiv.org/abs/2411.06037) fundamenta a separação entre passagem relevante e informação suficiente.
6. **Tentar refutar a própria citação.** Remover uma fonte, trocar o número, inverter a negação, alterar a condição, inserir dado irrelevante, deslocar a passagem e substituir a edição. A resposta deve mudar quando mudar a prova. Quando a prova some, a certeza deve cair. [Experimentos com o mesmo campo](16-refutacao.md) e [frase irrelevante](18-concorrencia.md).
7. **Consolidar pelo alcance.** Responder o sustentado, explicar conflitos e indicar condições para mudar o veredito. Não promover a última reflexão automaticamente. [Huang e colaboradores](https://arxiv.org/abs/2310.01798) mostram limites da revisão sem informação externa em tarefas de raciocínio.
8. **Conferir a entrega.** Para efeitos, voltar ao destino pelo identificador, comparar estado e conteúdo e só então registrar conclusão. Um recibo de encaminhamento comprova envio. Um parecer lido acrescenta análise. Uma implantação exige outra prova.

## Ficha curta para afirmações

| Campo | Como preencher | Exemplo |
| --- | --- | --- |
| Pergunta e escopo | Qual fato mudaria a decisão e em qual revisão? | O índice perdeu a passagem E11 em Q11 na série 1? |
| Evidência | ID, revisão, trecho ou linha, método e cobertura. | [Série 1, falha Q11](11-ensaio.md), [pergunta](13-casos.md), série definida antes da execução. |
| Veredito | Sustentada, refutada, em conflito, insuficiente, fora da gramática, desatualizada ou acesso indisponível. | Sustentada para os três primeiros resultados dos quatro métodos originais. |
| Exceção | O que pode parecer contradição? | A consulta reformulada [encontrou E11](15-contraprova.md) depois de o erro ser conhecido. É uma intervenção exploratória. |
| Uso permitido | Onde compartilhar e quando revalidar? | Reexecutar sobre o mesmo conjunto para reprodução. Usar perguntas inéditas para comparar melhorias. |
| Decisão | O que fazer e o que evitar? | Preservar o erro original. Propor uma nova hipótese de reformulação sem corrigir o gabarito retroativamente. |

### Se duas fontes discordam

- **Escopos distintos.** Identificar condições sob as quais cada uma é verdadeira. Datas diferentes podem justificar versões diferentes. Não apagar a anterior.
- **Mesma origem repetida.** Agrupar republicações, traduções, resumos e comentários pelo experimento ou documento original. Contar a origem uma vez na avaliação de independência.
- **Conflito real vigente.** Manter as duas passagens e a divergência. Escolher uma somente quando existir uma regra de autoridade aplicável. Registrar a justificativa. Se a decisão tiver efeito externo, suspender apenas o passo que depende do dado.
- **Ausência.** “Não localizado no conjunto consultado” difere de “não existe”. Registrar cobertura, termos, fontes indisponíveis e o que falta abrir. Se o escopo impedir até revelar a existência do item, retornar apenas a limitação de acesso apropriada.

## Medir o que realmente importa

| Dimensão | Como medir | Como interpretar |
| --- | --- | --- |
| Descoberta | Hit@k por pergunta, Recall@k sobre todas as provas esperadas e posição da primeira correta. | Encontrar uma entre duas fontes pode bastar para Hit e falhar na explicação completa. |
| Sustentação | Fração das afirmações verificáveis integralmente cobertas pelas citações, incluindo condições e exceções. | Para uma frase que exige duas fontes, julgar o conjunto e depois a contribuição de cada uma. [ALCE](https://aclanthology.org/2023.emnlp-main.398/). |
| Precisão das citações | Referências que realmente contribuem para a afirmação divididas pelas referências verificadas. | Separar citação decorativa, correta mas insuficiente e fonte errada. Uma ligação funcionando não basta. |
| Decisão de responder | Medir respostas sustentadas entre as emitidas, perguntas respondidas entre as respondíveis e falsas respostas entre lacunas. | Um mecanismo que recusa tudo terá baixa cobertura. Se o denominador for zero, declarar a métrica indefinida. |
| Memória | Separar extração, raciocínio entre sessões, tempo, atualização e abstenção. | [LongMemEval, Di Wu e colaboradores](https://arxiv.org/abs/2410.10813), 500 perguntas. [LoCoMo, ACL 2024](https://aclanthology.org/2024.acl-long.747/) amplia o horizonte entre sessões. Ambos motivam testes de continuidade próprios. |
| Confiabilidade da ação | Comparar o estado final com o esperado, tentativas por efeito, duplicações e sucesso repetido. | [τ-bench](https://arxiv.org/abs/2406.12045) avalia o estado de destino e consistência em tentativas sucessivas. Ter algum sucesso em k tentativas difere de acertar todas. |
| Custo | Latência da primeira consulta e das seguintes, p50 e p95, memória, armazenamento, custo por resposta sustentada e correções humanas. | Medir por tipo de pergunta e por máquina. Incluir reconstrução do índice e tempo de verificação. |

**Aceite inicial proposto para um piloto.** Cobrir no mínimo três dos quatro positivos em cada área pequena e zero respostas promovidas em lacunas. Tratar vazamento de projeto, efeito repetido ou alteração não autorizada como falha crítica. [Amostra disponível](11-ensaio.md). Passar nesse ensaio orienta o próximo teste. Para produção, reservar casos inéditos, revisar os rótulos independentemente e medir incerteza e regressões. Uma única fonte ou um juiz automático não substituem validação humana nos casos críticos.

**Controle de correção.** Só alterar uma resposta que já tinha apoio quando houver evidência melhor, incompatibilidade descoberta ou erro reproduzível. Se a revisão discordar sem apresentar prova, manter a dúvida localizada. A próxima verificação deve ter uma pergunta concreta e uma fonte capaz de resolvê-la.
