# M01 — Iniciar com contexto suficiente

**ID:** M01  
**Finalidade:** transformar um pedido em um começo consistente, com resultado esperado, limites e próxima ação reconhecíveis.  
**Escopo:** projetos novos, solicitações isoladas e mudança substancial de objetivo. Para continuar trabalho interrompido, usar M09.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1. A aprovação atual do método não transforma todas as inspirações históricas em preferências universais.

## Entrada e leitura mínima

Comece pela [navegação](../docs/navigation.md), pelo [núcleo de início](../nucleo/inicio.md) e pelo registro do projeto, se existir. Leia este método quando for necessário estruturar o começo. Consulte somente o domínio relacionado ao pedido. Fontes históricas ajudam a resolver dúvidas de origem; não são leitura obrigatória de cada sessão.

Uma tarefa simples pode ter seu contrato expresso em duas frases e ser executada imediatamente dentro da autorização vigente. Criar um projeto completo para corrigir um link acrescentaria trabalho sem melhorar o resultado. O início consistente significa reconhecer as mesmas questões essenciais, com profundidade proporcional ao impacto.

## Procedimento em seis passos

### 1. Identificar o resultado solicitado

- **Pré-condições:** pedido atual e materiais explicitamente fornecidos disponíveis.
- **Ação:** reescrever mentalmente ou no registro o resultado observável, seu destinatário e o motivo de uso. Diferenciar dúvida, pesquisa, planejamento e execução; a política atual do usuário e o modo ativo orientam a ação.
- **Saída:** uma frase de objetivo e um tipo de trabalho.
- **Aceite:** é possível dizer o que o usuário receberá ou poderá fazer ao terminar.
- **Falha:** se duas interpretações alterarem substancialmente a entrega, esclarecer apenas essa escolha; continuar partes independentes.

### 2. Reconhecer o estado existente

- **Pré-condições:** objetivo preliminar identificado.
- **Ação:** consultar navegação e pontos de entrada conhecidos antes de ampliar exploração. Localizar entregas existentes, última decisão e trabalho em andamento; distinguir atual, histórico e desconhecido.
- **Saída:** resumo curto do ponto de partida e referências canônicas.
- **Aceite:** nenhuma cópia antiga é tratada como estado atual sem verificação; eventuais lacunas aparecem explicitamente.
- **Falha:** se houver execução interrompida ou efeito desconhecido, encaminhar a [M09](09-retomar.md) antes de repetir ações.

### 3. Selecionar o contexto necessário

- **Pré-condições:** assunto e estado inicial conhecidos.
- **Ação:** escolher regras gerais aplicáveis, entrada do projeto e um ou dois procedimentos necessários. Respeitar os orçamentos de exploração vigentes; usar busca dirigida quando faltar um fato específico.
- **Saída:** lista curta de documentos consultados e motivo de cada leitura.
- **Aceite:** o conjunto responde às decisões imediatas sem carregar projetos alheios ou todo o histórico.
- **Falha:** se a navegação não localizar o assunto, registrar a lacuna e buscar o termo concreto; não inventar contexto a partir do projeto mais parecido.

### 4. Fixar o contrato de trabalho

- **Pré-condições:** informações suficientes para definir a entrega.
- **Ação:** registrar objetivo, inclusões, exclusões relevantes, formato, critérios de conclusão e limites de ação. Reutilizar autorizações vigentes; fontes históricas não concedem permissões atuais.
- **Saída:** contrato breve no [estado do projeto](../templates/estado-projeto.md).
- **Aceite:** o leitor distingue o que será entregue, como reconhecer conclusão e quais decisões continuam abertas.
- **Falha:** uma limitação material sem resposta deve aparecer como pendência específica. Não substituir ausência de informação por autorização presumida nem criar confirmação para operação já autorizada.

### 5. Escolher a próxima operação

- **Pré-condições:** contrato consistente com o pedido atual.
- **Ação:** para uma ação pequena, indicar a operação e sua verificação. Para trabalho composto, usar [M05](05-decompor.md). Pesquisa vai para M02; opções comparáveis, M03; escolha amadurecida, M04.
- **Saída:** próximo método ou passo com entrada e resultado definidos.
- **Aceite:** outro executor pode começar sem decidir qual tarefa vem primeiro.
- **Falha:** se ainda faltar um fato descobrível, inserir uma leitura ou inspeção delimitada; não pedir ao usuário dados que a exploração autorizada pode fornecer.

### 6. Registrar o ponto de partida

- **Pré-condições:** próxima operação definida.
- **Ação:** atualizar o registro canônico com estado atual, critérios, pendências e ação seguinte. Em tarefas pequenas, uma nota de execução ou a própria resposta pode cumprir esse papel.
- **Saída:** ponto de retomada conciso, coerente com o trabalho realmente iniciado.
- **Aceite:** o registro não afirma que pesquisa, alteração ou publicação já aconteceu quando apenas foi planejada.
- **Falha:** se o destino de registro não estiver disponível, comunicar o estado no canal atual e tratar a persistência como pendência explícita, sem duplicar fontes oficiais silenciosamente.

## Modelo reutilizável

```text
Pedido atual:
Resultado e destinatário:
Estado conhecido / desconhecido:
Contexto selecionado:
Entrega e formato:
Critérios de conclusão:
Limites e autorização vigente:
Próxima ação + resultado esperado:
```

Use o [modelo de estado](../templates/estado-projeto.md) quando o trabalho persistir por vários passos. Não mantenha simultaneamente dois registros que disputem a posição de fonte oficial.

## Exemplo fictício e variantes

No projeto fictício **Farol**, o usuário pede reorganizar um guia já existente para facilitar a primeira consulta. O início identifica o guia canônico, confirma que o conteúdo deve ser preservado e escolhe como conclusão: entrada única, links funcionais e sequência de leitura compreensível. A próxima ação é inspecionar a navegação e apontar duplicidades. Nenhuma pesquisa de ferramentas ou migração de arquivos é necessária para começar.

Se o pedido for somente corrigir o nome de uma seção, contrato e passo cabem em uma frase. Se for estruturar toda a biblioteca Farol, adicione critérios e decomposição. Se o usuário mudar o destinatário durante o trabalho, atualize o contrato e reavalie os passos afetados, preservando o trabalho ainda válido.

## Fontes, limites e continuidade

[F01](../fontes/F01.md) e [F02](../fontes/F02.md) informam a necessidade de documentação executável e continuidade; [F12](../fontes/F12.md), fundamentos e microtarefas. A formulação transversal deste guia é aprovada na conversa atual [F09](../fontes/F09.md). Esses antecedentes não tornam obrigatórios todos os procedimentos de seus projetos originais. Depois do início, seguir o método escolhido; para execução direta, [M06](06-executar.md).
