# Uma entrada curta para cada projeto

ID: BPI-006 · [Início](00-inicio.md) · [Execução](05-operacao.md) · [Troca de ambiente](07-portabilidade.md) · [Revisões](17-revisoes.md)

**Orientação do titular.** Mensagens novas normalmente complementam o trabalho. Continuar a etapa corrente, preservar a entrada e voltar a ela na ocasião apropriada. Redirecionar o objetivo quando a mensagem indicar claramente uma tarefa incompatível ou substituir a anterior. Aplicar restrições, pausas, revogações e cancelamentos imediatamente às ações afetadas. Se chegar uma pergunta de status, responder e continuar o trabalho.

## Qual é o menor espaço que resolve o pedido?

| Situação | Lugar adequado | Quem decide |
| --- | --- | --- |
| Nova fonte, erro pontual, outra marca de tempo ou pergunta que ajuda o mesmo aceite | Fila do trabalho atual. | Agente classifica e registra. |
| Experimento reversível com entrada e teste próprios para a mesma decisão | Frente temporária vinculada. | Agente organiza dentro da permissão concedida. |
| O trabalho já pertence a uma biblioteca, domínio ou projeto com responsável definido | Referência ao projeto existente e solicitação delimitada. | Agente encontra o dono. Só envia quando autorizado. |
| Objetivo diferente, dados com autorização própria ou manutenção independente | Proposta de projeto separado, com justificativa, responsável, fronteiras e efeitos. | Titular aprova antes da criação permanente ou mudança de escopo. |
| Objetivo cancelado ou trocado explicitamente | Interromper o afetado, registrar o último estado e reclassificar a nova entrada. | A instrução explícita prevalece. |

Um risco de circulação de dados pode exigir isolamento mesmo em uma frente pequena. Um cronograma longo sozinho não exige abrir outro projeto. Evitar repetir fichas e manter um único registro responsável por cada decisão.

## Exemplo de organização da pesquisa

```mermaid
flowchart TD
    P["Pesquisa de arquitetura"] --> F["Fila de fontes e trechos"]
    P --> E["Ensaio temporário de busca"]
    P --> D["Requisitos do diagrama"]
    P -->|"pedido bibliográfico autorizado"| A["Acervo já existente"]
    A -->|"edições e estado permitido"| P
    P -->|"revisões da mesma ideia"| H["Hub de Ideias"]
    H -->|"parecer e objeções"| P
    P -.-> X["Leitor novo, apenas proposta"]
```

**Como ler.** A pesquisa decide qual evidência sustenta uma recomendação. O acervo controla os exemplares, reservas, aquisição e aprovação. O Hub avalia a ideia e o que poderia invalidá-la. A comparação de índices pode terminar assim que entregar os resultados. Um leitor com manutenção própria exigiria proposta separada. Nenhuma seta amplia acesso ao histórico ou cria um serviço.

### Visão rápida de cada frente

| Campo | Exemplo da frente de busca |
| --- | --- |
| Objetivo e aceite | Recuperar a passagem que resolve cada pergunta e reconhecer lacunas. |
| Último fato novo | A mesma posição no ranking pode coexistir com um erro de interpretação. |
| Evidências | [Medições](11-ensaio.md), [falha reproduzida](15-contraprova.md), [controle textual](16-refutacao.md). |
| Responsável e alvo | Um coordenador, um escritor do conjunto de ensaio e revisão separada. |
| Pode ler e gravar | Cópia autorizada das fichas públicas e resultados isolados. |
| Não pode fazer | Consultar histórico pessoal, ampliar permissões ou reindexar outros projetos. |
| Dependência e próxima ação | Perguntas inéditas redigidas por avaliador independente. Enquanto isso, a análise documental continua. |
| Retorno | Incorporar conclusão, limite e localização da prova no registro principal. Encerrar a frente sem duplicar a decisão. |

## Receber complementos sem perder a etapa atual

1. Identificar a intenção do evento e aplicar primeiro qualquer limite novo. Anotar sequência, referência original, trecho e área de destino.
2. Conferir duplicação pelo identificador canônico da fonte e pela revisão. Manter dois tempos como dois apontamentos de um único vídeo. Distinguir nova mensagem que repete o pedido de uma mudança legítima do escopo.
3. Se for complemento, colocar na fila da tarefa e marcar o que ele pode mudar. Se alterar uma afirmação já publicada, reabrir essa afirmação e suas dependentes. Preservar o estado anterior.
4. Se for experimento independente, criar uma ficha de ensaio com orçamento, limite de dados, teste e condição de término. Não mudar o índice utilizado pelo restante do sistema.
5. Se envolver outra autoridade, conferir o projeto, destinatário, revisão, permissão, disponibilidade e trabalho já existente. Em caso de efeito desconhecido, procurar o registro anterior antes de enviar.
6. Antes da conclusão, classificar cada item como resolvido, duplicata vinculada, substituído com justificativa ou pendente com condição de retorno. Não esvaziar a fila apagando entradas sem decisão.

**Aplicação aos vídeos.** [V03](https://www.youtube.com/watch?v=51Ywx_rT9Tc&t=341s) sugere organização inicial e conversas paralelas. [V10](https://www.youtube.com/watch?v=-LQjFtWxRUg&t=185s) fornece um exemplo de recursos por projeto. [V02](https://www.youtube.com/watch?v=aKfcsuVTjoI) e sua marcação [aos 490 segundos](https://www.youtube.com/watch?v=aKfcsuVTjoI&t=490s) são a mesma fonte com dois pontos de entrada. A regra sobre novas mensagens vem da decisão do titular. [Cobertura da leitura](01-fontes-do-pedido.md).

## Fronteira de dados

- Particionar documentos, índices, memória de trabalho, respostas em cache, exportações e evidências por classe de acesso. Uma pasta com outro nome não cria isolamento de segurança. Identificar o destino efetivo e observadores como sincronizadores, leitores automáticos, publicadores e agentes com acesso.
- No compartilhamento, preferir um vínculo estável a uma versão autorizada e uma síntese mínima. Verificar se o destinatário pode conhecer o conteúdo e até a existência da origem. Se não puder, não transferir o trecho.
- Para escrita concorrente, reservar um único responsável por alvo. Recusar atualização com revisão-base vencida. Aplicar a alteração pontual sobre o texto atual depois de comparar a última versão comum. Guardar alterações manuais em caso de conflito.
- No encerramento, registrar conclusão, motivo e o que ficou em aberto. Classificar artefatos como fonte original, evidência, decisão ou material de trabalho substituível. Propor retenção ou descarte conforme finalidade e autorização. Não apagar nem mover projetos existentes automaticamente.

O [guia de autorização da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) orienta validar o acesso em cada operação. [O estudo MAST](https://arxiv.org/abs/2503.13657) ajuda a reconhecer falhas entre agentes. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) oferece padrões mais simples quando o fluxo já é previsível.

## Aceite da separação

- **Mesmo nome em dois projetos.** Uma consulta restrita devolve apenas a referência autorizada. Não vaza a existência do homônimo por contagens, cache, erro ou ligação quebrada.
- **Aquisição pausada.** A pesquisa de fontes públicas avança. Uma chegada duplicada produz uma única entrada pendente. A retomada respeita a reserva anterior.
- **Recebimento observado.** Uma pasta cujo sincronismo conflita com a permissão é bloqueada para novos arquivos. A retomada exige destino compatível ou nova orientação específica.
- **Mudança de agente.** Outro agente recebe somente a ficha permitida. Encontra o mesmo objetivo, a revisão e o último teste. Não herda escrita, credenciais nem autorização de leitura de outros projetos.
- **Projeto permanente.** Uma proposta de novo leitor fica registrada sem nova pasta permanente, repositório, responsável ou acesso até decisão explícita.

Os [ensaios de fila e retomada](18-concorrencia.md) cobrem parte dessas condições. A aplicação dos controles a serviços e agentes reais exige avaliação própria.
