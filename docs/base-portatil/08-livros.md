# Biblioteca técnica por problema

ID: BPI-008 · Catálogo verificado em 25/12/2026 · [Início](00-inicio.md) · [Como selecionar o exemplar](09-aquisicao.md) · [Artigos](12-colecao.md)

**Por onde começar.** Para desenhar o sistema, priorizar N01 e N02. Para resolver o problema de retomada, N03. Para o problema de pesquisa, N04, N05 e N06. Para avaliar IA e produção, N07 e N09. L02 é a entrada em português para organizar o vocabulário. L01 concentra decisões difíceis que só vale tomar depois de descrever o caso concreto.

A seleção considera capacidade de mudar uma decisão, precisão bibliográfica, exercício aplicável e acesso legítimo. Prioridade técnica não significa compra aprovada. As fontes são catálogos, páginas de autores, resumos e trechos identificados. Não houve leitura integral das obras. A consulta a uma página pública e a situação de uma cópia recebida são verificações independentes. Este catálogo contém dados bibliográficos e análises próprias. O acervo mantém a situação operacional dos exemplares.

## Os sete materiais indicados

| ID e identificação | Edição preferida ou estado | Como usar e qual limite preservar |
| --- | --- | --- |
| **L01 · [Arquitetura de Software — As Partes Difíceis](https://altabooks.com.br/produto/arquitetura-de-software-as-partes-dificeis/)**. Neal Ford, Mark Richards, Pramod Sadalage e Zhamak Dehghani. | Alta Books, 2024, PT-BR, impresso 9788550819846. [Original O’Reilly](https://www.oreilly.com/library/view/software-architecture-the/9781492086888/), 2021. | Preparar a decisão de separar serviços, dados e transações. Aplicar ao custo de manter dois destinos coerentes. O trabalho não exige dividir todo o sistema em microsserviços. |
| **L02 · [Fundamentos da Arquitetura de Software, 2ª edição](https://novatec.com.br/livros/fundamentos-arquitetura-software-2ed/)**. Mark Richards **e Neal Ford**. | Novatec, 2025, impresso 9788575229682 e e-book 9788575229699. A [edição da Alta Books](https://altabooks.com.br/produto/fundamentos-da-arquitetura-de-software/) de 2024, 9788550819853, corresponde à anterior. [Original em inglês](https://www.oreilly.com/library/view/fundamentals-of-software/9781098175504/). | Primeira escolha em português para estilos e características arquiteturais. O pedido mencionou PDF. A ficha da segunda edição confirma e-book sem garantir o formato PDF. Não aceitar automaticamente um arquivo rotulado só com o sobrenome Richards. |
| **L03 · [Arquitetura Limpa](https://altabooks.com.br/produto/arquitetura-limpa/)**. Robert C. Martin. | Alta Books, PT-BR, impresso 9788550804606. [PDF comercial original em inglês](https://www.informit.com/store/clean-architecture-a-craftsmans-guide-to-software-structure-9780134494333), 9780134494333. | Examinar a direção das dependências. Desenhar um teste que troca o provedor sem alterar a regra de aprovação. O identificador do PDF em inglês não identifica tradução brasileira. |
| **L04 · [Toward AI-Driven Digital Organism](https://arxiv.org/abs/2412.06993)**. Le Song, Eran Segal e Eric Xing. | Preprint de dezembro de 2024. A [folha inicial da cópia acadêmica](https://www.cs.cmu.edu/~epxing/papers/2025/AIDO.pdf#page=1) inclui uma variante do subtítulo. | Leitura interdisciplinar conceitual sobre relações entre escalas. Serve para perguntar que informação se perde ao resumir ou agregar. Não fundamenta decisões do sistema de busca nem integra o núcleo operacional. |
| **L05 · Claude AI Bible**. Título longo associado a Stephen Clear em registro secundário. | Edição, editora e ISBN sem confirmação editorial suficiente. A indicação de catálogo permanece vinculada à lista de entrada. | Baixa prioridade. Exemplos de produto mudam rapidamente. Usar [documentação versionada do MCP](https://modelcontextprotocol.io/specification/2025-11-25) e artigos de engenharia para conferir comportamentos atuais. Não inferir qualidade pelo título. |
| **L06 · [MLS-Bench](https://arxiv.org/abs/2605.08678v4)**. Bohan Lyu e colaboradores. | Preprint v4, dezembro de 2026. A identificação é de artigo, apesar de aparecer em catálogo de livros. | Planejar testes em condições diferentes das usadas para melhorar o método. O trabalho avalia 140 tarefas distribuídas por 12 domínios. Aplicação indireta ao acervo. [Ficha E29](12-colecao.md). |
| **L07 · [Second Annual Conference on AI, Simulation and Planning in High Autonomy Systems](https://pure.psu.edu/en/publications/emm-networking-model-for-fms-modeling-simulation-and-control/)**. IEEE, Cocoa Beach, 1991. | Anais em inglês. ISBN 0818621621 ou 9780818621628 em registro institucional de trabalho publicado nos anais. [Catálogo IEEE, p. 26](https://nispez4.cvtisr.sk/wp-content/files/IEEE_zoznam-titulov_zborniky.pdf#page=26). | Interesse histórico. Selecionar artigo específico pelo índice antes de procurar o volume. Autores de um artigo não são os organizadores da coleção. DOI do volume ainda incerto. |

## Arquitetura, persistência e documentação

### N01 · Software Architecture in Practice

Len Bass, Paul Clements e Rick Kazman. [4ª edição, Addison-Wesley](https://www.informit.com/store/software-architecture-in-practice-9780136886099), 2021, copyright 2022, impresso 9780136886099. Referência para requisitos de qualidade e mecanismos que os atendem. Primeiro exercício — especificar a troca do modelo sob pouca memória como cenário de qualidade, com estímulo, ambiente, resposta e medida. Verificar os conflitos com disponibilidade e privacidade pelo [ATAM do SEI](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/).

### N02 · Documenting Software Architectures — Views and Beyond

Paul Clements e colaboradores. [2ª edição, Addison-Wesley](https://www.informit.com/store/documenting-software-architectures-views-and-beyond-9780321552686), 2010, copyright 2011, impresso 9780321552686. Para cada leitor, selecionar a vista que resolve a sua pergunta. Exercício — relacionar o fluxo lógico de autorização ao componente que o aplica e à máquina que o executa. Combinar com [C4](https://c4model.com/diagrams) e [arc42](https://arc42.org/overview/).

### N03 · Projetando Aplicações com Uso Intensivo de Dados

Martin Kleppmann e Chris Riccomini. [2ª edição brasileira, Novatec, 2026](https://novatec.com.br/livros/projetando-aplicacoes-com-uso-intensivo-de-dados-2ed/), impresso 9786583913067, e-book 9786583913074. [Original atualizado](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/). A primeira edição de 2017 tem autoria individual de Kleppmann. Escolher a segunda para aquisição nova, preservando referências por edição. Exercício — decidir o que deve sobreviver a uma queda entre o efeito e o recibo e o que pode ser reconstruído do zero.

## Recuperação, linguagem e verificação

### N04 · Introduction to Information Retrieval

Christopher D. Manning, Prabhakar Raghavan e Hinrich Schütze. [Cambridge, 2008](https://doi.org/10.1017/CBO9780511809071), impresso 9780521865715. Os autores oferecem [consulta em Stanford](https://nlp.stanford.edu/IR-book/information-retrieval-book.html) e [errata](https://nlp.stanford.edu/IR-book/html/errata.html). Priorizar índice invertido, posições, pontuação e avaliação. Exercício — explicar por que uma consulta com duas provas pode obter acerto no trio e apenas metade da cobertura. O acesso ao PDF único apresentou tempo excedido durante a checagem. O registro bibliográfico permanece útil.

### N05 · Speech and Language Processing

Daniel Jurafsky e James H. Martin. [Manuscrito online da 3ª edição, 19/08/2026](https://web.stanford.edu/~jurafsky/slp3/). Identificar pela data, pois o rascunho pode mudar. O [capítulo 11, abertura e seção 11.1](https://web.stanford.edu/~jurafsky/slp3/11.pdf) apresenta recuperação de informação e RAG e distingue representações esparsas e densas. Exercício — comparar uma consulta em português, o termo técnico em inglês e a condição que precisa permanecer igual. A consulta ao capítulo público não é leitura do PDF integral recebido.

### N06 · Pretrained Transformers for Text Ranking — BERT and Beyond

Jimmy Lin, Rodrigo Nogueira e Andrew Yates. [arXiv 2010.06467v3, 19/08/2021](https://arxiv.org/abs/2010.06467v3). Manuscrito final de pré-produção, em inglês. O resumo diferencia reordenação em múltiplos estágios e recuperação densa. Exercício — medir quantas vezes a fonte já estava no conjunto inicial antes de atribuir ao reordenador a solução de um erro. A classificação bibliográfica independe do estado de uma transferência.

## Engenharia de IA, produção e falhas

| ID e fonte | Identificação e cobertura | Exercício recomendado |
| --- | --- | --- |
| **N07 · [Engenharia de IA](https://novatec.com.br/livros/engenharia-de-ia/)** | Chip Huyen, Novatec, 2026, impresso 9788575229965, e-book 9788575229972. [Autora](https://huyenchip.com/books/) e [original](https://www.oreilly.com/library/view/ai-engineering/9781098166298/). | Escolher uma métrica de tarefa e uma de sustentação. Documentar quando uma troca de modelo deve ser recusada. |
| **N08 · [Designing Machine Learning Systems](https://www.oreilly.com/library/view/designing-machine-learning/9781098107956/)** | Chip Huyen, 1ª edição, 2022, impresso 9781098107963. Obra em inglês, voltada ao ciclo do sistema. | Planejar monitoramento da mudança do corpus e um teste de regressão antes de reindexar. |
| **N09 · [Site Reliability Engineering](https://sre.google/books/)** | Google, livro com capítulos públicos. Foram consultados trechos sobre [monitoramento](https://sre.google/sre-book/monitoring-distributed-systems/), [sobrecarga](https://sre.google/sre-book/handling-overload/) e [falhas em cascata](https://sre.google/sre-book/addressing-cascading-failures/). | Separar tempo de busca, espera de ferramenta, saturação e efeitos indevidos. Simular uma falha sem produzir uma sequência de repetições. |
| **N10 · [The Site Reliability Workbook](https://sre.google/workbook/table-of-contents/)** | Complemento prático do Google, índice e leitura por capítulos. | Montar uma página de resposta a incidentes e definir um indicador de disponibilidade de consultas úteis. |
| **N11 · [Operating Systems — Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/)** | Remzi e Andrea Arpaci-Dusseau, versão 1.10. Capítulos gratuitos no site. O PDF comercial unificado é outra oferta. | Estudar concorrência e persistência antes de avaliar o custo de bloqueios, filas e restauração. |
| **N12 · [Distributed Systems](https://www.distributed-systems.net/index.php/books/ds4/)** | Maarten van Steen e Andrew S. Tanenbaum, 4ª edição, versão 4.03, janeiro de 2025. A cópia digital oferecida é personalizada. Nenhum formulário enviado. | Desenhar duas falhas independentes de comunicação e conferir o que cada participante pode realmente saber. |
| **N13 · [Introduction to Machine Learning Systems](https://mlsysbook.ai/vol1/)** | Vijay Janapa Reddi, versão digital v0.8.3 de 24/11/2026. [MIT Press, ISBN 9780262058889](https://mitpress.mit.edu/9780262058889/introduction-to-machine-learning-systems/). | Estimar o orçamento de uma máquina para dados, memória, inferência e resposta. Depois medir no hardware autorizado. |
| **N14 · [Scaling Machine Learning Systems](https://mlsysbook.ai/vol2/)** | Vijay Janapa Reddi, prévia digital v0.3.3 de 24/11/2026. O projeto anuncia edição MIT Press para 2027. O texto didático tem [licença CC BY-NC-ND 4.0](https://mlsysbook.ai/about/license.html). | Ler as limitações de distribuição e operação em escala. Exigir evidência de gargalo antes de transferir complexidade de frota para uma máquina pessoal. |

## Sequência de estudo orientada a entregas

1. **Descrever o que precisa funcionar.** L02, N01 e N02. Produzir quatro cenários verificáveis e a relação das vistas necessárias.
2. **Provar que o trabalho sobrevive.** N03, N11 e N12. Executar [a simulação de recibo](16-refutacao.md) e verificar [a disputa entre escritores](18-concorrencia.md).
3. **Encontrar e justificar a resposta.** N04, N05 e N06. Reproduzir [as consultas originais](11-ensaio.md), [as novas](19-novas-perguntas.md) e as recusas. Comparar perdas por pergunta.
4. **Verificar a operação.** N07–N10 e N13. Medir custos, resultados e falhas em recurso limitado. L01 e N14 entram quando a separação entre processos tiver benefício mensurável. L03 ajuda a revisar fronteiras.

**Critério para um exemplar melhor.** Um PDF pesquisável, completo e corretamente identificado é preferível para tabelas, código e páginas estáveis. Um EPUB editorial de boa qualidade pode ser mais útil para leitura contínua e adaptação de fonte. Comparar o mesmo idioma e edição primeiro. Para citações divergentes entre tradução e original, registrar ambas as localizações quando o acesso for autorizado.
