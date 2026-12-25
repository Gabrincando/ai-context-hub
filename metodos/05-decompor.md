# M05 — Decompor em passos que outro executor consegue cumprir

**ID:** M05  
**Finalidade:** converter uma entrega composta em operações pequenas, verificáveis e retomáveis, sem depender de decisões implícitas.  
**Escopo:** planejamento de trabalho com dependências, múltiplos artefatos ou execução delegada. Uma ação simples já inequívoca pode ir diretamente a M06.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia objetivo, critérios de conclusão, decisões vigentes e a [ficha atômica](../templates/ficha-atomica.md). Consulte apenas o procedimento que informa a operação sendo detalhada. O plano deve economizar reinterpretação para um executor menos capaz sem exigir que ele recupere toda a conversa.

Um passo atômico produz um resultado observável e permite distinguir sucesso, falha e efeito desconhecido. Isso não significa dividir cada clique em documento separado. A unidade adequada é a menor operação que faça sentido verificar ou recuperar independentemente. Preserve o motivo e os parâmetros necessários, retirando decisões já resolvidas do caminho do executor.

## Procedimento em seis passos

### 1. Partir das entregas e dos critérios

- **Pré-condições:** objetivo e condição de conclusão definidos.
- **Ação:** listar entregas concretas e associar a cada uma os critérios que demonstram utilidade. Incluir documentação ou formatos adicionais quando fizerem parte do uso solicitado.
- **Saída:** mapa de entregas e critérios, sem tarefas órfãs.
- **Aceite:** toda entrega atende a um pedido e todo critério possui uma entrega correspondente.
- **Falha:** se o plano contiver trabalho sem relação com o objetivo, retirar ou justificar antes de detalhar; volume de tarefas não substitui cobertura.

### 2. Ordenar dependências reais

- **Pré-condições:** entregas identificadas.
- **Ação:** separar descoberta, decisão, preparação, alteração e verificação. Definir quais resultados alimentam outros e quais atividades são independentes. Evitar concorrência sobre o mesmo alvo mutável.
- **Saída:** sequência de dependências e oportunidades seguras de paralelização.
- **Aceite:** nenhuma operação depende de informação produzida somente depois dela.
- **Falha:** quando surgir um ciclo, identificar a decisão ou protótipo mínimo que o rompe; não mandar o executor improvisar parâmetros no meio da execução.

### 3. Descrever a operação exata

- **Pré-condições:** dependência e objetivo do passo conhecidos.
- **Ação:** preencher entrada, alvo, ação e resultado esperado. Resolver nomes, parâmetros e caminhos que já possam ser descobertos; se um valor precisar de inspeção futura, criar primeiro um passo que o obtenha.
- **Saída:** ficha executável com uma transformação delimitada.
- **Aceite:** um executor novo entende o que fazer sem escolher entre interpretações materialmente diferentes.
- **Falha:** termos como “configurar corretamente”, “melhorar tudo” ou “validar o necessário” exigem critérios concretos; não aprovar uma ficha que apenas renomeia o objetivo.

### 4. Definir aceite e ramo de falha

- **Pré-condições:** operação descrita.
- **Ação:** indicar como observar o resultado, qual evidência guardar e o que fazer se falhar. Para efeitos materiais, considerar recuperação proporcional; admitir quando uma ação não pode ser desfeita.
- **Saída:** teste de aceite e continuação para sucesso, falha ou resultado desconhecido.
- **Aceite:** “executou sem erro” não é a única prova quando o objetivo exige conteúdo, comportamento ou publicação corretos.
- **Falha:** se a evidência prevista não distinguir esses estados, melhorar a inspeção antes de executar. Não prometer recuperação genérica sem alvo ou condição.

### 5. Ajustar a granularidade e o custo

- **Pré-condições:** fichas preliminares completas.
- **Ação:** juntar microações que compartilham verificação simples e separar operações com efeitos ou falhas independentes. Incluir contexto local suficiente, referências diretas e parâmetros para evitar pesquisa repetida.
- **Saída:** sequência curta o bastante para ser usada e detalhada o bastante para ser executada.
- **Aceite:** cada passo tem propósito próprio; o executor não precisa reler um relatório enorme para descobrir uma informação já conhecida.
- **Falha:** se um passo exigir várias decisões novas, decompor novamente; se dez passos só descrevem uma edição trivial, condensar sem perder o aceite.

### 6. Publicar o próximo passo executável

- **Pré-condições:** sequência revisada.
- **Ação:** registrar o plano canônico, marcar dependências prontas e apontar a primeira operação. Associar a versão dos critérios e a autorização vigente sem criar nova confirmação para o que já foi aprovado.
- **Saída:** plano com início inequívoco e estado inicial.
- **Aceite:** outra pessoa consegue executar, registrar resultado e escolher o ramo seguinte conforme a ficha.
- **Falha:** se o pedido mudar, revisar apenas entregas e passos afetados; preservar os concluídos que continuam válidos e impedir repetição de efeitos anteriores.

## Modelo reutilizável

```text
Passo / propósito:
Depende de:
Pré-condições e autorização aplicável:
Entradas, parâmetros e alvo:
Ação delimitada:
Saída esperada:
Aceite e evidência:
Falha / resultado desconhecido / recuperação:
Próximo passo:
```

Use [estado do projeto](../templates/estado-projeto.md) para acompanhar a sequência e [ficha atômica](../templates/ficha-atomica.md) para os passos que precisam de detalhe. Um identificador estável permite corrigir a descrição sem perder o vínculo entre execução, verificação e histórico.

## Exemplo fictício e armadilhas

No projeto fictício **Farol**, a tarefa é entregar um manual de início em Markdown e PDF. Uma decomposição útil é: selecionar conteúdo aprovado; escrever capítulo canônico; verificar links; gerar PDF; conferir equivalência e leitura; entregar os dois formatos. O passo de gerar PDF depende do capítulo verificado e produz um arquivo identificável. Seu aceite exige que o PDF abra e contenha o conteúdo esperado, não apenas que exista um arquivo com extensão `.pdf`.

Se o gerador falhar, o capítulo Markdown continua válido. O plano não pede reescrever tudo. Se uma página do PDF cortar uma tabela, corrigir a apresentação e verificar a parte afetada. Se o usuário pedir somente corrigir uma frase, uma ficha extensa não é necessária: edição e conferência proporcional bastam.

## Mensagens novas e frentes paralelas

Por orientação explícita de 25/12/2026, preserve a tarefa em andamento quando chegar um complemento. Coloque-o na fila e retorne a ele na etapa pertinente. Responda a um pedido de andamento e continue. Um redirecionamento claro muda a tarefa. Pausas, revogações e cancelamentos se aplicam de imediato ao que afetarem.

Na organização adaptativa do ecossistema, abra frentes temporárias reversíveis dentro da autorização. Confira se já existe um projeto responsável. Um projeto independente ou alteração permanente de acesso, estrutura ou responsabilidade requer proposta e aprovação. Ver [critérios de separação](../docs/base-portatil/06-projetos.md) e [origem da decisão](../docs/base-portatil/17-revisoes.md).

## Fontes, limites e continuidade

[F01](../fontes/F01.md) e [F02](../fontes/F02.md) informam documentação completa, passos atômicos e uso por executor menor; [F12](../fontes/F12.md) informa microtarefas e retomada. [F06](../fontes/F06.md) mostra a diferença prática entre valores de referência e artefatos aplicáveis. A estrutura desta ficha é formalização atual em [F09](../fontes/F09.md), não transcrição literal de todas as fontes. Próximo método: [M06](06-executar.md).
