# M08 — Documentar para uso, manutenção e continuidade

**ID:** M08  
**Finalidade:** conservar contexto e resultados em uma estrutura consultável, evitando repetição de pesquisa e divergência entre versões.  
**Escopo:** documentação de comportamento, decisões, pesquisa, estado e entrega. Não autoriza publicação externa nem cópia indiscriminada de conversas ou dados pessoais.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia a navegação, o documento canônico do assunto e o resultado que precisa ser registrado. Use [estado do projeto](../templates/estado-projeto.md), [decisão](../templates/decisao.md), [pesquisa](../templates/pesquisa.md) ou [entrega](../templates/entrega.md) conforme a função. Um registro pode reunir mais de uma função quando isso evita fragmentação sem perder clareza.

Documentar significa tornar a informação recuperável e utilizável. Não é copiar todo o histórico. Preservar a pergunta, as decisões, os limites e a próxima ação costuma ser mais útil que transcrever tentativas descartadas. Guarde detalhes adicionais quando explicarem uma escolha, permitirem reprodução ou sustentarem uma evidência necessária.

## Procedimento em seis passos

### 1. Definir finalidade e fonte canônica

- **Pré-condições:** informação nova ou alterada identificada.
- **Ação:** decidir se ela descreve regra geral, contexto do projeto, decisão, evidência ou estado temporário. Localizar o documento oficial da categoria e verificar o escopo de publicação autorizado.
- **Saída:** destino definido e motivo de armazenamento.
- **Aceite:** a informação tem um lugar recuperável, sem criar uma segunda fonte oficial por conveniência.
- **Falha:** se houver documentos conflitantes, identificar qual é vigente antes de consolidar. Não apagar texto manual ou escolher silenciosamente a versão mais recente como correta.

### 2. Separar fato, preferência e proposta

- **Pré-condições:** conteúdo e origem disponíveis.
- **Ação:** identificar instrução explícita, preferência confirmada, prática observada, inferência e proposta do assistente. Preservar contexto e data quando afetarem a interpretação.
- **Saída:** conteúdo com status e origem reconhecíveis.
- **Aceite:** uma inferência histórica não aparece como regra obrigatória; recomendação não aparece como decisão do usuário.
- **Falha:** quando a origem não puder ser confirmada, registrar como desconhecida ou hipótese. Não inventar um pedido anterior para justificar o padrão escolhido agora.

### 3. Escrever a unidade utilizável

- **Pré-condições:** destino e classificação definidos.
- **Ação:** registrar finalidade, condições, procedimento ou conclusão, evidência, limites e próximo uso. Explicar os parâmetros que um executor precisa, mantendo exemplos separados de instruções reais.
- **Saída:** seção ou documento que pode ser compreendido fora da conversa original.
- **Aceite:** o leitor sabe quando usar, o que fazer e o que não está comprovado.
- **Falha:** se depender de “como falamos antes”, substituir por referência precisa ou contexto mínimo. Não preencher desconhecidos com exemplos apresentados como fatos.

### 4. Integrar navegação e documentos afetados

- **Pré-condições:** conteúdo editável preparado.
- **Ação:** inserir links e atualizar índices pertinentes. Quando houver mudança de funcionalidade, fluxo ou evento, alinhar o mapa de funcionalidades existente; quando mudar integração, persistência ou padrão, alinhar a arquitetura existente.
- **Saída:** documentação navegável e consistente com o comportamento atual.
- **Aceite:** entrada, instruções e estado não se contradizem; conteúdo antigo substituído está identificado.
- **Falha:** se um documento dependente não puder ser atualizado no escopo atual, registrar a divergência concreta. Não criar arquivos vazios apenas para cumprir uma estrutura genérica.

### 5. Conferir formatos e preservação

- **Pré-condições:** documentação integrada.
- **Ação:** verificar links, codificação, hierarquia e preservação do conteúdo pertinente. Se houver exportações, conferir equivalência útil e apresentação; distinguir arquivo de consulta de arquivo executável ou importável.
- **Saída:** documentação revisada e formatos identificados.
- **Aceite:** os links levam ao destino esperado e o formato atende ao uso, como edição ou impressão.
- **Falha:** corrigir quebras e perdas específicas; se uma exportação não puder representar tudo, declarar o limite e apontar o documento canônico completo.

### 6. Registrar evolução e disponibilidade

- **Pré-condições:** conteúdo verificado.
- **Ação:** registrar mudança de comportamento, decisão ou método com data e razão. Atualizar o estado do projeto e indicar onde a informação está disponível; verificar publicação quando fizer parte da ação autorizada.
- **Saída:** versão localizável, histórico suficiente e próxima ação.
- **Aceite:** versão local, exportação e publicação remota têm estados distintos quando ainda não coincidirem.
- **Falha:** se a publicação falhar, conservar o documento pronto e registrar pendência de destino. Não declarar sincronização confirmada só porque uma pasta local foi atualizada.

## Modelo reutilizável

```text
Finalidade e quando consultar:
Escopo e documento canônico:
Origem / classificação / data:
Conteúdo vigente e razão:
Procedimento ou uso:
Evidência e limites:
Documentos relacionados / versão substituída:
Estado de disponibilidade e próxima ação:
```

Uma regra aprovada na conversa atual pode ser registrada como vigente mesmo que tenha sido inspirada por uma inferência. O histórico deve conservar essa distinção: aprovação atual da regra não muda retrospectivamente a classificação da evidência antiga.

## Exemplo fictício e variantes

No projeto fictício **Farol**, o usuário pede um guia editável e uma folha de consulta para impressão. O capítulo Markdown contém explicações completas; a folha resume a sequência diária e aponta para o capítulo. Ambos têm função explícita. Se a ordem dos passos mudar, atualizar a fonte canônica e regenerar a folha, conferindo a sequência nos dois formatos.

Para registrar uma decisão pequena, uma seção existente basta. Para um procedimento recorrente, crie uma unidade própria e inclua no índice. Informações pessoais sem função no procedimento não precisam ser copiadas para uma biblioteca geral. Um requisito de reduzir esforço pode ser documentado funcionalmente sem reproduzir detalhes sensíveis do contexto original.

## Fontes, limites e continuidade

[F01](../fontes/F01.md) e [F02](../fontes/F02.md) informam documentação completa para continuidade; [F04](../fontes/F04.md), preservação e cobertura; [F07](../fontes/F07.md), formatos de uso e impressão solicitados em contexto específico; [F12](../fontes/F12.md), formatos equivalentes. O método atual é formalizado em [F09](../fontes/F09.md). Próximo método: [M10](10-encerrar.md), ou [M09](09-retomar.md) se o trabalho ficar suspenso.
