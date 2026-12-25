# Leituras técnicas para tomar decisões

ID: BPI-012 · Consulta de 25/12/2026 · [Início](00-inicio.md) · [Método de busca](03-busca.md) · [Ensaio](11-ensaio.md)

Cada ficha liga um resultado à decisão que ele pode mudar. São sínteses próprias. A seção, tabela ou descrição do trecho indica a cobertura da leitura. “Resumo” significa consulta ao resumo e à identificação do trabalho. Resultados de uma publicação não constituem medição do equipamento do leitor. As fichas também formam o pequeno corpus do ensaio local.

## E01 — RAG e a atualização do conhecimento

[Patrick Lewis e colaboradores, NeurIPS 2020, artigo, experimento de troca do índice](https://arxiv.org/pdf/2005.11401#page=8). O desenho combina o modelo com uma memória documental consultável. Os autores trocaram índices da Wikipédia de datas diferentes e avaliaram respostas sobre ocupantes de cargos. A resposta pode acompanhar a mudança da fonte, mas não há garantia de correção em toda pergunta. Guardar separadamente versão do modelo, coleção e revisão consultada. Repetir a mesma pergunta temporal depois de substituir a coleção.

## E02 — DPR e recuperação densa de passagens

[Vladimir Karpukhin e colaboradores, EMNLP 2020, tabelas de recuperação e seção 5](https://arxiv.org/pdf/2004.04906#page=5). Codificadores de pergunta e passagem aprendem a aproximar textos relevantes. Houve ganhos sobre BM25 em tarefas de perguntas abertas, com variação por conjunto. Um modelo treinado para um domínio pode errar siglas e identificadores de outro. Comparar consultas sem palavras em comum e códigos raros em português antes de escolher vetores.

## E03 — BEIR e generalização fora do domínio

[Nandan Thakur e colaboradores, 2021, tabela 2 e análise de anotação](https://arxiv.org/pdf/2104.08663#page=7). A comparação em 18 conjuntos mostra que BM25 é uma referência robusta. Métodos de reordenação e interação tardia foram fortes na média, com custo computacional maior. Julgamentos incompletos de relevância podem favorecer métodos já usados para montar o conjunto. Ao testar outro índice, revisar candidatos novos antes de rotulá-los como errados.

## E04 — Fusão de rankings com RRF

[Gordon Cormack, Charles Clarke e Stefan Büttcher, SIGIR 2009, fórmula e tabela 1](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf). A fusão por posição recíproca soma contribuições de cada lista em que o documento aparece. Evita comparar diretamente pontuações de naturezas distintas. A constante 60 foi uma opção experimental dos autores. Listas quase iguais podem contar o mesmo sinal duas vezes. Medir o ganho de cada canal ao retirá-lo, mantendo a profundidade de busca.

## E05 — Segmentação semântica e corte por tamanho

[Renyi Qu e colaboradores, Findings of NAACL 2025, objetivos, método e distinção entre tarefas](https://aclanthology.org/2025.naacl-findings.114.pdf). Ao comparar recuperação de documentos, evidência e geração de respostas, os resultados não justificam um ganho consistente para toda segmentação semântica. Separar o custo de criar os trechos do custo por consulta. Em normas e manuais, testar a integridade de tabelas, exceções e títulos contra janelas de tamanho fixo.

## E06 — Contextual Retrieval e descrições de fragmentos

[Anthropic, experimento de engenharia de 2024, seção de resultados](https://www.anthropic.com/news/contextual-retrieval). O método acrescenta contexto antes de indexar. Com a configuração de embeddings destacada e os 20 primeiros trechos, a taxa de falha relatada caiu de 5,7% para 2,9% ao combinar representações densas e BM25 contextualizados. São 2,8 pontos percentuais neste experimento. Comparar primeiro títulos e seções extraídos sem geração. Uma descrição criada por modelo pode induzir um erro e deve ser distinguida do original.

## E07 — Lost in the Middle e posição da evidência

[Nelson Liu e colaboradores, TACL 2024, tarefas de pergunta multidocumento e chave–valor, seção 4 e figura 8](https://aclanthology.org/2024.tacl-1.9.pdf). Mover informação relevante para o meio do contexto prejudicou diversos modelos estudados. A magnitude variou por arquitetura, tarefa e tamanho. Ao testar janelas longas, permutar início, centro e fim sem mudar o material. Medir o resultado com distratores e com um conjunto mínimo de passagens.

## E08 — Sufficient Context e a decisão de se abster

[Hailey Joren e colaboradores, ICLR 2025, estudo sobre contexto suficiente, introdução e definição](https://arxiv.org/pdf/2411.06037#page=2). Uma passagem pode ajudar sem conter o que a pergunta exige. Os autores estratificam os resultados conforme a suficiência do par pergunta e contexto e encontram respostas erradas mesmo com material útil. Tratar relevância, suficiência e decisão de responder como eventos separados. Um avaliador automático também requer calibração.

## E09 — ALCE e qualidade das citações

[Tianyu Gao e colaboradores, EMNLP 2023, seção 3.3 e figura 3](https://aclanthology.org/2023.emnlp-main.398.pdf#page=4). A avaliação separa cobertura das afirmações e pertinência das citações. Uma frase pode exigir duas fontes em conjunto. A verificação automática de implicação pode falhar, especialmente com números, negação ou terminologia própria. Na amostra de auditoria, localizar cada afirmação e verificar se todas as suas condições estão sustentadas.

## E10 — FActScore e fatos atômicos

[Sewon Min e colaboradores, 2023, resumo e desenho da avaliação](https://arxiv.org/abs/2305.14251). O método decompõe a resposta em afirmações verificáveis e calcula a proporção com suporte. O estudo original usou biografias. Em engenharia, separar “há API”, “está habilitada”, “foi usada” e “o efeito foi confirmado”. Acrescentar cobertura dos requisitos para evitar que uma resposta segura, porém vazia, pareça completa.

## E11 — Chain-of-Verification e perguntas independentes

[Shehzaad Dhuliawala e colaboradores, Findings of ACL 2024, variante fatorada e resultados](https://aclanthology.org/2024.findings-acl.212.pdf#page=4). A técnica propõe perguntas separadas para verificar um rascunho. A versão que responde sem se ancorar no texto inicial reduziu erros em tarefas estudadas. A qualidade das perguntas importa. Na aplicação, pedir ao verificador o critério e as fontes autorizadas, sem sugerir a conclusão a confirmar.

## E12 — Limites da autocorreção sem retorno externo

[Jie Huang e colaboradores, ICLR 2024, seção sobre correção intrínseca e controles](https://arxiv.org/pdf/2310.01798). Solicitar nova reflexão ao mesmo modelo, sem informação adicional, pode deteriorar uma solução de raciocínio. O desenho distingue conhecer de antemão se a primeira resposta errou de ter que detectar o erro sozinho. Só promover uma correção se uma fonte, teste ou verificação independente justificar a mudança.

## E13 — Self-RAG e recuperação sob demanda

[Akari Asai e colaboradores, ICLR 2024, figura 1 e método](https://arxiv.org/pdf/2310.11511). A abordagem treina o modelo para sinalizar quando recuperar documentos e criticar o resultado. Os experimentos incluem variantes de 7 e 13 bilhões de parâmetros. Copiar a pergunta de reflexão para um modelo genérico não reproduz o treinamento. Testar consultas que realmente dispensam pesquisa junto de outras que exigem evidência recente.

## E14 — RAGAS e avaliação de componentes

[Shahul Es e colaboradores, EACL 2024, demonstração, resumo](https://aclanthology.org/2024.eacl-demo.16/). A proposta estima dimensões do sistema de recuperação e geração sem depender de uma resposta humana de referência em todos os casos. Ajuda a localizar regressões. Um julgador pode compartilhar os erros do gerador. Para promoção, comparar suas avaliações com exemplos humanos por idioma e tipo de pergunta.

## E15 — GraphRAG para perguntas sobre uma coleção inteira

[Darren Edge e colaboradores, preprint de 2024, resumo e objetivo do método](https://arxiv.org/abs/2404.16130). O problema de resumir os temas globais de um acervo é diferente de localizar uma passagem. O método agrupa entidades e constrói resumos de comunidades. Antes de manter um grafo, comparar com um sumário por pasta e referências explícitas. Resumos de diferentes projetos continuam sujeitos às permissões dos documentos de origem.

## E16 — ColBERT e interação tardia

[Omar Khattab e Matei Zaharia, 2020, resumo da arquitetura](https://arxiv.org/abs/2004.12832). Pergunta e documento recebem representações por termo e interagem mais tarde no cálculo de relevância. Isso oferece uma alternativa entre um vetor por texto e um avaliador que processa cada par completo. Medir armazenamento e tempo por consulta antes de preferir a representação mais rica.

## E17 — HNSW e busca aproximada

[Yury Malkov e Dmitry Yashunin, versão 4, resumo](https://arxiv.org/abs/1603.09320). Um grafo em níveis acelera a procura de vizinhos em vetores. O grafo é um mecanismo de busca aproximada e não representa relações conceituais entre fatos. Quando a coleção couber em memória, comparar a recuperação com busca vetorial exata. Perder documentos por aproximação e perder por representação são erros diferentes.

## E18 — Avaliação nativa de embeddings em português brasileiro

[Tardelli Stekel, MTEB-BR, preprint v2](https://arxiv.org/abs/2607.04581v2) e [nota de revisão do autor de 24/11/2026](https://mteb-br.org/posts/mteb-br-v1.html). O artigo comparou 93 modelos em 22 tarefas nativas. A nota da versão v1 relata 21 tarefas e uma classificação alterada. Diferenças entre versões impedem comparar uma posição sem fixar o conjunto. O ranking serve para selecionar candidatos. Incluir termos brasileiros, siglas, acentos e consultas com nomes próprios no ensaio local.

## E19 — Português, domínio e tipo de tarefa

[Okamura, Alcoforado e Costa, MTEB-PT, preprint v2, resumo](https://arxiv.org/abs/2607.04071v2) e [estudo em português europeu, NSLP 2026, resumo](https://aclanthology.org/2026.nslp-1.3/). O primeiro compara 17 modelos e encontra diferenças por tarefa. O segundo varia recuperador, reordenação e número de trechos em perguntas científicas. Não fundir os resultados dos dois protocolos. Um bom classificador de frases pode não ser um bom buscador de manuais em português brasileiro.

## E20 — ReAct e uso de observações externas

[Shunyu Yao e colaboradores, ICLR 2023, resumo e tarefas](https://arxiv.org/abs/2210.03629). A estratégia intercala ações com observações do ambiente. Em perguntas e verificação de fatos, consultar uma fonte pode interromper a propagação de um erro. Para transferir a ideia, guardar ação autorizada, resultado observável, fonte e mudança de decisão. Não é necessário conservar raciocínio privado ou toda a conversa.

## E21 — Quando usar agentes e quando fixar o fluxo

[Anthropic, Building effective agents, seção sobre escolha e padrões](https://www.anthropic.com/engineering/building-effective-agents) e [Google Cloud, seleção do padrão](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system?hl=pt-br). Os guias separam rotas previsíveis de decisões em que o próximo passo depende da investigação. Uma consulta por identificador exato ou uma validação de formato pode usar regras. Reservar o agente para casos ambíguos e comparar custo e taxa de conclusão.

## E22 — Por que equipes de agentes falham

[Mert Cemri e colaboradores, MAST, preprint v3, figura 1 e metodologia](https://arxiv.org/pdf/2503.13657#page=2). O estudo inicial de 150 trajetórias levou a 14 modos de falha em três grupos ligados a desenho do sistema, desalinhamento entre agentes e verificação da tarefa. A taxonomia ajuda a diagnosticar uma entrega incompleta. Evitar que um recibo de envio seja interpretado como parecer aceito. Confirmar o efeito no destino.

## E23 — Execuções longas atravessando sessões

[Anthropic, Effective harnesses for long-running agents, observações sobre inicialização e progresso](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents). O relato descreve uma etapa inicial, avanços incrementais e testes por funcionalidade. Identifica encerramento prematuro e trabalho abandonado. Exigir um ponto de retorno com a próxima ação e o último teste. As observações são de engenharia de software e não garantem sucesso em outros domínios.

## E24 — Orquestrações duráveis e eventos não consumidos

[Microsoft, Eternal orchestrations, seção de considerações](https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-eternal-orchestrations). Renovar o histórico permite ciclos longos. Nesse serviço, resultados pendentes podem ser descartados e o tratamento de eventos não processados varia por linguagem. Gravar uma fila externa ao contexto do modelo. Antes de compactar o histórico, conferir a sequência consumida, os efeitos ainda incertos e as mensagens posteriores.

## E25 — Repetição segura e intenção da operação

[AWS Builders’ Library, Making retries safe with idempotent APIs, pedidos tardios e mesmo identificador](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). O efeito remoto pode ter ocorrido mesmo após um tempo limite. Associar uma chave exclusiva à intenção e aos parâmetros, com retenção conhecida. Antes de repetir, verificar se a contraparte respeita a chave e se o pedido corresponde à mesma intenção. Em dúvida, consultar o destino.

## E26 — Documentação como entrada para outro agente

[OpenAI, Harness engineering, seção sobre conhecimento no repositório](https://openai.com/index/harness-engineering/). O relato descreve uma entrada curta que conduz a documentos estruturados e verificáveis. É uma experiência de uma equipe com um produto de software. Testar se outro agente, começando sem conversa anterior, localiza o estado correto e sabe justificar o próximo passo com os arquivos autorizados.

## E27 — Escopo de uma decisão arquitetural

[Michael Nygard, Documenting Architecture Decisions, proposta original de 2011](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions). Registrar contexto, decisão, estado e consequências em uma unidade pequena. Conservar a decisão anterior quando for substituída e criar ligação para a nova. Acrescentar critérios de revisão, origem e evidência local. Evitar que a data do último arquivo escrito se torne o único critério de autoridade.

## E28 — Portas, adaptadores e regra de negócio

[Alistair Cockburn, arquitetura hexagonal, problema e solução](https://alistair.cockburn.us/hexagonal-architecture/). A aplicação conversa com o exterior por operações com significado para o domínio. Um adaptador pode traduzir a chamada para uma API, banco ou conector local. Comparar uma implementação real e uma em memória usando as mesmas condições, incluindo recusa de acesso, indisponibilidade e dados incompatíveis. Não mascarar capacidades que diferem entre provedores.

## E29 — MLS-Bench e a diferença entre ajustar e generalizar

[Bohan Lyu e colaboradores, preprint v4, resumo, introdução e desenho da avaliação](https://arxiv.org/abs/2605.08678v4). São 140 tarefas em 12 domínios para estudar melhorias que persistem em condições e escalas distintas. O resultado relatado aponta dificuldades ao extrapolar um ajuste local. O teste de um sistema de contexto deve reservar outras perguntas e outra coleção. Este benchmark de aprendizado de máquina não mede diretamente a qualidade de um assistente do Obsidian.

## E30 — Avaliação de agentes pelo efeito final

[Anthropic, Demystifying evals for AI agents, definição de tarefa, tentativa e resultado](https://www.anthropic.com/research/demystifying-evals-for-ai-agents). A fala final do agente e o estado real do destino podem divergir. Combinar verificações determinísticas, revisão humana amostral e repetições controladas para modelos variáveis. Para uma sincronização, conferir os bytes das duas cópias e os vínculos. Um log de sucesso isolado não basta.
