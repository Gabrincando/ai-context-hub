# Trabalho por prazo ou até a meta

ID: BPI-005 · [Início](00-inicio.md) · [Organizar projetos](06-projetos.md) · [Experimento de retomada](16-refutacao.md) · [Concorrência](18-concorrencia.md)

**Decisão de produto.** A pessoa escolhe um prazo ou uma meta verificável. Quando o trabalho puder continuar, o agente adapta a estratégia e mantém a fila. Quando depender de uma decisão, evento ou recurso indisponível, o agente preserva o ponto de retorno e avança nas partes independentes. O objetivo pode sobreviver à sessão. A autorização para uma ação precisa continuar válida quando ela for executada.

**Estado desta entrega.** Há regras documentadas, simulações e testes locais. Não foi instalado um executor persistente, serviço de fila, monitor ou agendamento. O comportamento a seguir é o contrato proposto para implementação e avaliação.

## Formas de pedir

| Pedido | Aceite | Parada e comunicação |
| --- | --- | --- |
| “Pesquise até as 18h de Brasília.” | Relatório com fontes verificadas e lacunas, mesmo que parcial. | Converter a janela para data e fuso, exibir o horário interpretado. Encerrar ao atingir a meta ou no limite. Não iniciar trabalho indivisível que não caiba. |
| “Continue até encontrar a edição correta.” | Autor, título, edição, idioma, suporte e fonte editorial compatíveis. | Sem prazo, testar rotas úteis enquanto autorizadas. Se só o exemplar físico confirmar uma dúvida, aguardar essa evidência. |
| “Investigue este conceito.” | Escopo provisório de estudo, alternativas documentadas, contraexemplo e aquisição ou implantação fora do escopo. | Concluir o estudo quando o critério estiver coberto. O caráter aberto da ideia não justifica gasto recorrente. |
| “Avise quando sair a próxima edição.” | Evento verificável, fonte e destinatário definidos. | Monitoramento é modalidade própria e requer autorização específica para cadência, vigência e avisos. Nenhum monitor foi criado nesta entrega. |

## O que aparece para a pessoa

Uma entrada curta deve responder “o que está em andamento, o que já está comprovado, o que falta e qual ação precisa de mim?”. Exemplo fictício de apresentação.

> **Comparar duas edições** · Em curso · Sem prazo  
> Conferi a editora e a edição impressa. Falta confirmar o formato digital.  
> A biblioteca está em espera pela decisão de recebimento. A revisão das fontes continua.  
> Próxima ação — conferir a ficha digital e o ISBN. Nenhuma compra ou download foi iniciado.

Controles propostos na mesma entrada — **pausar esta frente**, **pausar tudo**, **retomar**, **cancelar**, **alterar a meta** e **ver evidências**. Mostrar custo conhecido, teto e reservas. Se não houver medição, indicar indisponibilidade. Avisar quando houver mudança material, decisão necessária ou entrega. Manter detalhes técnicos acessíveis sem repetir avisos idênticos.

## Estados e transições mínimas

```mermaid
stateDiagram-v2
    [*] --> Pronta
    Pronta --> Executando: escopo e recursos válidos
    Executando --> Verificando: resultado observado
    Executando --> Incerta: efeito sem confirmação
    Incerta --> Verificando: destino reconciliado
    Incerta --> Espera: destino inacessível
    Verificando --> Concluida: aceite comprovado
    Verificando --> Pronta: hipótese útil restante
    Executando --> Espera: dependência externa
    Espera --> Pronta: evento novo e autorizado
    Executando --> Pausada: pausa
    Pausada --> Pronta: retomada explícita
    Executando --> Encerrada: prazo ou cancelamento
    Concluida --> [*]
    Encerrada --> [*]
```

A figura simplifica o fluxo. Pausa, revogação, cancelamento e prazo são verificados em **todo** estado antes de agir, inclusive na espera. “Incerta” descreve o efeito de uma operação e pode coexistir com tarefa encerrada. Cancelar impede novos efeitos. Não apaga o histórico, o parcial recebido ou um efeito que possa ter acontecido. Uma retomada nunca herda automaticamente as permissões anteriores.

## O que precisa sobreviver à sessão

- **Identidade e autoridade.** Projeto, tarefa, revisão da meta, frente, operação e versão da política aplicável. Distinguir titular, coordenador e escritor efetivo.
- **Aceite.** Resultado concreto, prova a consultar, revisão esperada, prazo ou ausência dele, fuso, custo, reservas e limites de uso. Separar máximo de tentativas de uma ação e duração total do objetivo.
- **Progresso.** Último fato útil, fonte e versão, alternativas descartadas com motivo, fila ainda não consumida e próxima ação verificável. Conservar razões públicas e evidências. Evitar transcrições extensas e dados sigilosos em registros.
- **Efeitos.** Intenção persistida antes de chamar um serviço, chave de idempotência, parâmetros necessários protegidos, contador de tentativas, estado observado, recibo e momento de releitura. Registrar resultado incerto mesmo se a sessão cair.
- **Controle.** Última ordem de pausa, retomada ou cancelamento com sequência crescente. Entre gravar a intenção e atuar, revalidar se houve mudança. Um agente antigo com permissão expirada deve perder o direito de escrever.

## Regra de retomada

1. Ler a revisão atual, pausas e eventos posteriores ao último ponto confirmado. Resolver conflitos de instrução e prazo antes de qualquer consulta protegida.
2. Verificar se o alvo e os serviços que podem observá-lo são compatíveis com a política. A pasta pode ser local e enviar dados a um sincronizador. Se a operação exigir exclusividade local e isso não estiver estabelecido, preservar a espera.
3. Reconciliar operações incertas. Consultar o destino somente quando autorizado. Uma intenção sem efeito visível pode ainda estar em trânsito. Tratar efeito múltiplo, conteúdo divergente, ausência de observação e indisponibilidade como estados distintos.
4. Escolher uma frente pronta respeitando dependências. Garantir um coordenador e um escritor por alvo. Atribuir um prazo de posse ao escritor e recusar gravações com versão vencida. Preservar a chave da intenção ao retomar.
5. Executar uma unidade verificável. Conferir o resultado por leitura do destino com versão, tamanho, conteúdo ou outra propriedade adequada ao caso.
6. Registrar o que mudou e promover somente o que passou pelo aceite. Antes de compactar o histórico, conferir mensagens ainda não aplicadas, efeitos desconhecidos, reservas e divergências. Antes de concluir, esvaziar ou classificar toda a fila.

[AWS, repetição segura](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) discute intenção e pedidos tardios. [Microsoft, orquestrações duráveis](https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-eternal-orchestrations) documenta diferenças entre ambientes ao renovar o histórico. O [relato de engenharia da Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) descreve avanços incrementais entre sessões. O comportamento acima combina lições dessas referências com as decisões do titular.

## Persistência inteligente diante de estagnação

**Progresso verificável** inclui encontrar uma evidência nova, refutar uma hipótese, resolver uma divergência, concluir um passo testável ou reduzir uma incerteza com fundamento. Duração, quantidade de tokens, número de abas e mensagens de agentes não são evidência suficiente.

| Situação | Adaptação autorizada | Condição para voltar |
| --- | --- | --- |
| A mesma pesquisa repete as mesmas referências | Tentar título original, DOI ou vocabulário alternativo. Em seguida, passar da descoberta à leitura, procurar uma réplica ou consultar um especialista autorizado. | Uma fonte nova, outro método ou alteração concreta da pergunta. |
| Duas tentativas equivalentes sem mudança útil | No piloto, marcar estagnação da rota. Comparar custo e possível ganho de uma hipótese diferente. | Uma abordagem distinta dentro dos limites. O número dois é parâmetro do ensaio. |
| Serviço temporariamente indisponível | Respeitar orientação de espera do fornecedor, limitar tentativas e espaçar chamadas seguras com atraso crescente e variação. | Serviço recuperado, orçamento disponível e ação segura para repetição. |
| Falta autorização, a origem divergiu ou o destino é incerto | Suspender a etapa afetada e pedir somente a decisão indispensável. | Nova evidência ou instrução específica. Não mudar de canal para contornar uma recusa. |
| Modelo local indisponível ou memória insuficiente | Reduzir lote, selecionar uma alternativa permitida já avaliada ou voltar à busca textual. | Recurso compatível e nova verificação de qualidade. |
| Sem caminho útil no momento | Registrar a condição concreta de retorno e continuar as demais frentes. | Evento legítimo, nova fonte ou retorno explícito. Evitar laços de verificação ociosos. |

**Métrica de confiança.** Contar efeitos duplicados, tentativas evitadas, retomadas corretas, evidências rejeitadas, pausas obedecidas, custo útil e tempo de espera. [τ-bench](https://arxiv.org/abs/2406.12045) inspira a inspeção do estado final. [SRE, sobrecarga](https://sre.google/sre-book/handling-overload/) ajuda a tratar repetição e orçamento como escolhas de confiabilidade.

**Teste de implantação ainda necessário.** Interromper uma cópia descartável após a confirmação do destino, reiniciar outro processo e entregar ao novo executor uma pausa ou revogação anterior à retomada. Comprovar que nenhuma nova operação ocorre. Depois de retorno explícito e permissão válida, conferir uma única confirmação e a frente independente intacta. [Até onde os ensaios chegaram](18-concorrencia.md).
