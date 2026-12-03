# M10 — Encerrar com entrega utilizável e estado verdadeiro

**ID:** M10  
**Finalidade:** concluir a tarefa com resultado acessível, evidência proporcional e continuidade clara quando houver pendências reais.  
**Escopo:** conclusão de solicitação, etapa ou projeto; encerramento parcial por bloqueio também deve ser identificado corretamente.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia o pedido atual, critérios de conclusão, estado do projeto e resultados de verificação. Use a [ficha de entrega](../templates/entrega.md) quando houver múltiplos artefatos ou trabalho persistente. Não refaça toda a investigação para escrever a resposta final; consulte a evidência necessária para sustentar suas afirmações.

Encerrar é confirmar que o usuário recebeu o que precisa para usar o resultado. Um arquivo gerado sem indicação de finalidade, localização ou aplicação pode deixar a tarefa incompleta. Ao mesmo tempo, não prolongue trabalho já validado com testes redundantes ou propostas extras que não fazem parte do pedido. Pendências opcionais devem ser diferenciadas de requisitos faltantes.

## Procedimento em seis passos

### 1. Conferir o contrato final

- **Pré-condições:** trabalho executado e estado disponível.
- **Ação:** comparar o resultado com o pedido inicial e as correções posteriores. Usar os critérios vigentes; verificar se a mudança de escopo foi incorporada aos documentos e à entrega.
- **Saída:** requisitos atendidos, pendências obrigatórias e extensões opcionais separados.
- **Aceite:** a tarefa só recebe estado concluído quando não falta trabalho necessário dentro do escopo autorizado.
- **Falha:** se faltar requisito executável, continuar a tarefa. Se depender de algo indisponível, registrar a condição concreta e seu impacto.

### 2. Consolidar artefatos utilizáveis

- **Pré-condições:** entregas produzidas.
- **Ação:** identificar versão canônica, formatos complementares e locais de acesso. Remover ambiguidade entre rascunho, referência, arquivo aplicável e exportação; preservar material anterior conforme o plano de evolução.
- **Saída:** conjunto final com função clara para cada item.
- **Aceite:** o usuário sabe qual arquivo abrir primeiro e qual usar para editar, importar, imprimir ou consultar.
- **Falha:** se a entrega exigir passos ainda não documentados, completar instruções suficientes para uso. Não chamar uma tabela de arquivo importável sem suporte correspondente.

### 3. Consolidar a verificação

- **Pré-condições:** resultados de M07 ou conferência equivalente.
- **Ação:** resumir o que foi testado, o nível observado e os limites materiais. Conferir destino externo quando publicação ou sincronização fizer parte da afirmação final.
- **Saída:** evidência de conclusão proporcional e compreensível.
- **Aceite:** a resposta distingue preparação, execução, validação local e disponibilidade no destino.
- **Falha:** se a evidência não sustentar uma afirmação, realizar a verificação necessária ou reduzir a afirmação. Não repetir checagens já suficientes sem mudança ou preocupação nova.

### 4. Fechar o registro canônico

- **Pré-condições:** estado final ou parcial determinado.
- **Ação:** atualizar conclusão, entregas, decisões e pendências. Se houver material de recuperação, indicar função e limites. Registrar uma próxima ação somente quando existir continuidade real.
- **Saída:** estado que corresponde ao resultado e permite futura retomada.
- **Aceite:** registro e resposta final não divergem sobre o que aconteceu.
- **Falha:** se algum efeito permanecer desconhecido, manter essa classificação e a inspeção necessária. “Parou de executar” não equivale a “concluiu”.

### 5. Entregar com instrução de uso

- **Pré-condições:** artefatos e estado revisados.
- **Ação:** começar pelo resultado principal; explicar o que mudou, onde está, como usar e quais limites afetam o uso. Incluir links diretos quando disponíveis e adequados ao ambiente.
- **Saída:** resposta final autossuficiente e acionável.
- **Aceite:** o usuário não precisa reconstruir as mensagens intermediárias para localizar a entrega ou compreender seu estado.
- **Falha:** se o acesso não funcionar, corrigir o link ou indicar o problema real. Não afirmar que o usuário recebeu um arquivo apenas porque foi criado em um destino inacessível.

### 6. Capturar aprendizado sem criar obrigações

- **Pré-condições:** entrega comunicável e feedback conhecido, se houver.
- **Ação:** registrar correções que mudem o procedimento no escopo autorizado. Separar preferência confirmada de inferência e limitar a regra ao contexto que a sustenta. Não atualizar memória, configurações globais ou outros sistemas sem autorização correspondente.
- **Saída:** aprendizado contextual ou proposta de melhoria identificada.
- **Aceite:** o encerramento não amplia silenciosamente o escopo nem inventa tarefas recorrentes.
- **Falha:** se ainda não houver feedback de uso, registrar somente o resultado observado; não declarar satisfação, adoção ou eficácia que o usuário não confirmou.

## Modelo reutilizável

```text
Resultado principal:
Entregas e função de cada formato:
Onde acessar / primeiro passo de uso:
Critérios atendidos e verificação:
Limites e pendências obrigatórias:
Estado final: concluído / parcial / bloqueado / efeito desconhecido
Próxima ação real, se houver:
Aprendizado confirmado / hipótese ainda não confirmada:
```

Para uma alteração pequena, a resposta pode conter apenas resultado, localização e conferência. Para um pacote complexo, a ficha completa evita omitir limites. A extensão da resposta acompanha o que o usuário precisa para avaliar e usar a entrega, sem transformar todo encerramento em relatório de auditoria.

## Exemplo fictício e variantes

O projeto fictício **Farol** entrega um manual editável, uma versão para impressão e uma tabela de configuração. O encerramento aponta o manual como fonte canônica, o PDF como consulta impressa e informa que a tabela foi conferida, mas ainda não importada no aplicativo. Se a importação era parte obrigatória do pedido e está autorizada e disponível, a tarefa deve continuar antes de ser declarada concluída.

Se a importação depende de acesso ausente, a entrega é parcial com a dependência explícita. Se o usuário pediu apenas preparar os arquivos, os mesmos artefatos podem cumprir o contrato. O estado correto depende do pedido, não de uma lista universal de verificações. Quando houver feedback posterior, use M09 para reconciliar o estado e trate a mensagem como continuação do contexto pertinente.

## Fontes, limites e continuidade

[F06](../fontes/F06.md) mostra a necessidade de distinguir consulta, aplicação e instrução de interface; [F07](../fontes/F07.md) informa formatos solicitados para uso prático; [F12](../fontes/F12.md), equivalência e continuidade. [F04](../fontes/F04.md) informa limites de cobertura. O encerramento transversal é formalizado em [F09](../fontes/F09.md). Concluída a tarefa, não há próximo método obrigatório; nova solicitação começa em [M01](01-iniciar.md) ou retoma em [M09](09-retomar.md).
