# Checagem das recomendações atribuídas ao Google

ID: BPI-002 · [Início](00-inicio.md) · [Citações recebidas](01-fontes-do-pedido.md) · [Leituras](12-colecao.md)

**Veredito.** Os três grupos reúnem práticas úteis, com prioridades diferentes. Controle de acesso, rastreabilidade, verificação e separação das decisões do domínio entram desde o primeiro uso com dados reais. Busca híbrida, seleção automática entre modelos e caches persistentes dependem de benefício medido. Condições de autorização e falhas pesam mais que uma pontuação média.

A formulação foi fornecida como recomendação de IA. A atribuição ao Google identifica a origem relatada. Não há prova de que o Google Cloud tenha publicado esse conjunto como norma. V01 apoia o sentido do desacoplamento, V02 aborda recuperação híbrida em outro horário, G02 diferencia mecanismos de cache e A03 oferece uma lista comunitária. O artigo da Splunk apresenta frameworks. Essas referências motivam a verificação a seguir.

## 1 · Dados e contexto

| Afirmação | Avaliação e evidência | Decisão, custo e condição para rever |
| --- | --- | --- |
| Dividir documentos em trechos | **Procede com condições.** É útil para localizar passagens de textos extensos. [Qu e colaboradores](https://aclanthology.org/2025.naacl-findings.114/) não encontraram vantagem consistente em pagar o custo da segmentação semântica nas tarefas estudadas. | Manter fichas curtas inteiras. Preservar título, exceção, tabela e unidades. Comparar janelas simples se a estrutura for ruim. Mudar se a passagem correta deixar de caber ou se a divisão separar a regra da exceção. |
| Combinar palavras e vetores | **Candidato a teste.** [DPR](https://arxiv.org/abs/2004.04906) mostra ganhos em perguntas abertas. [BEIR](https://arxiv.org/abs/2104.08663) mostra variação entre domínios. | Primeiro, medir busca textual, identificadores e aliases. Vetores exigem modelo, memória e nova indexação. Adicionar se recuperarem paráfrases que as duas rotas textuais perdem e preservarem escopo. |
| Reordenar resultados | **Útil se o candidato já estiver presente.** [A comparação BEIR](https://arxiv.org/pdf/2104.08663#page=7) mostra ganhos médios e custo de processamento. [RRF](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) combina posições de listas. | Reordenação por um modelo e fusão de rankings são etapas distintas. Reordenar não recupera um item ausente de todas as listas de entrada. Medir melhora no topo, custo por pergunta e efeito sobre ausências. |
| Aplicar LRU e TTL | **Conceitos diferentes.** [Redis](https://redis.io/docs/latest/develop/reference/eviction/) descreve descarte por uso recente sob pressão de memória. [Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) trata validade e inconsistência. | TTL limita a vida de uma entrada. LRU escolhe o que descartar quando falta espaço. Usá-los em conjunto ainda deixa janelas de desatualização. Invalidar ao mudar revisão, acesso ou fonte. Sem reutilização mensurável, evitar o cache. |
| Reutilizar prompts e tokens | **Varia por provedor.** Na [documentação da OpenAI](https://developers.openai.com/api/docs/guides/prompt-caching/), o trabalho de processar prefixos coincidentes pode ser reutilizado conforme o modelo. | Medir tokens efetivamente reaproveitados, custo líquido e latência. Uma sessão antiga não garante acerto. O mecanismo não certifica a resposta anterior nem substitui memória, controle de acesso ou atualização documental. |
| Isolar memória | **Prioridade inicial.** [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) recomenda validar permissão em cada solicitação. A [Microsoft](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) alerta contra reutilizar respostas semanticamente parecidas entre pessoas distintas. | Separar fonte, índice, resumo, cache e logs por autoridade e finalidade. Testar título igual em dois projetos e revogação durante uma sessão. Uma única exposição bloqueia a promoção da configuração. |

## 2 · Operação

| Afirmação | Avaliação e evidência | Decisão, custo e condição para rever |
| --- | --- | --- |
| Autenticar e autorizar | **Necessário em cada fronteira relevante.** [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) distingue identidade de direito à operação. O [MCP na revisão de 25/11/2025](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) diferencia transportes HTTP e stdio. | Aproveitar identidades já autorizadas e restringir a ferramenta. Uma aplicação local não exige por princípio um serviço de identidade na nuvem. Autenticar uma pessoa não autoriza toda ação do agente. |
| Encaminhar ao melhor modelo | **Otimização condicional.** [RouteLLM, Ong e colaboradores](https://arxiv.org/abs/2406.18665) estuda custo e qualidade entre modelos. | Excluir rotas incompatíveis com dados, ferramenta ou orçamento. Entre as restantes, medir qualidade por tipo de consulta. Se uma rota simples cumprir os objetivos, manter a seleção simples. |
| Limitar chamadas e custo | **Procede.** [Rate limiting da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/patterns/rate-limiting-pattern) e o [capítulo de sobrecarga do Google SRE](https://sre.google/sre-book/handling-overload/) tratam de limites e pressão de carga. | Controlar simultaneidade, taxa, orçamento e cota diária em contadores próprios. Uma repetição também pode consumir saldo. O custo administrativo cresce quando há vários clientes concorrentes. |
| Repetir ou usar uma alternativa | **Condicionado ao efeito e à permissão.** [AWS](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) descreve duplicação após incerteza. O [padrão Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) limita chamadas a dependências com falha. | Repetir leitura transitória com limite. Reconciliar escritas incertas. Um destino com menos proteção não é alternativa elegível. Sem modelo autorizado, oferecer evidência textual. |
| Registrar e avaliar continuamente | **Procede com minimização.** [OpenTelemetry](https://opentelemetry.io/docs/security/handling-sensitive-data/) recomenda reduzir dados sensíveis. [Avaliação de agentes](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) distingue o resultado externo da frase final. | Guardar versão, evento, duração, consumo e resultado verificado. Amostrar falhas e repetir casos críticos em cada mudança. Evitar copiar prompts, credenciais, histórico e documentos pessoais. Ajustar o volume conforme custo e finalidade. |

## 3 · Separar responsabilidades

**Recomendado.** Em [arquitetura hexagonal](https://alistair.cockburn.us/hexagonal-architecture/), a aplicação define o propósito das interações. O fornecedor fica atrás de um adaptador. A [análise de compromissos do SEI](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/) ajuda a comparar modificabilidade, confiabilidade e desempenho em cenários concretos.

| Regra pertencente ao sistema | Detalhe substituível | Prova de desacoplamento |
| --- | --- | --- |
| Quem pode ler quais fontes e com qual finalidade | SDK, servidor MCP, transporte ou biblioteca de acesso | Trocar o conector e manter as recusas corretas. |
| O que caracteriza uma resposta suficientemente sustentada | Modelo de geração, reordenador ou provedor de embeddings | Trocar um componente e manter a exigência de condições, trecho e revisão. |
| Quando uma ação está concluída e quando precisa de reconciliação | Cliente HTTP, fila, executor de tarefas ou agendador | Interromper após o efeito e antes do recibo, recuperar sem duplicar. |
| O que constitui a mesma obra ou uma nova edição | Catálogo, leitor, armazenamento ou site | ISBN de formato distinto não deve duplicar a obra nem apagar o vínculo com a edição. |

**Limite da recomendação.** Criar uma interface para toda função eleva o trabalho de manutenção. Uma porta se justifica quando existe variação concreta de tecnologia, teste, acesso ou efeito. O [ensaio com SQLite](15-contraprova.md) mostrou onde o contrato precisa preservar a finalidade mesmo com resultados intermediários diferentes.

## Ordem de investimento

1. Definir perguntas e registrar quais fontes e permissões sustentam as respostas. Medir o comportamento diante de lacunas.
2. Tornar os documentos legíveis sem ferramentas especiais e a busca textual reconstruível. Testar substituição e recuperação.
3. Acrescentar verificação de condições, invalidação por revisão e reconciliação de efeitos.
4. Reservar busca densa, reordenação, novos agentes, caches persistentes e infraestrutura distribuída para experimentos que resolvam uma falha concreta.

O [protocolo de verificação](04-verificacao.md) explica como tentar refutar uma resposta. A [operação por metas](05-operacao.md) descreve como encerrar ou retomar trabalho sem perder os limites.
