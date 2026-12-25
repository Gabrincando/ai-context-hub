# Requisitos para desenhar o sistema do zero

ID: BPI-010 · [Início](00-inicio.md) · [Projetos](06-projetos.md) · [Portabilidade](07-portabilidade.md) · [Decisões](17-revisoes.md)

**Entrada para o próximo planejamento.** Este caderno organiza os fluxos a representar e as provas de que funcionariam. Os desenhos são esquemas de estudo. O diagrama definitivo, a topologia de instalação e os produtos serão escolhidos em outra etapa.

## A referência de detalhe fornecida

A imagem do pedido mostra uma arquitetura Azure com sub-redes, pontos de extremidade privados, identidades, serviços gerenciados, dependências, monitoramento e sete passos numerados. A [descrição de referência da Microsoft, seção Workflow](https://learn.microsoft.com/pt-br/azure/architecture/ai-ml/architecture/baseline-microsoft-foundry-chat) explica o fluxo. O recorte visual usa Foundry IQ em alguns rótulos. O texto consultado menciona Azure AI Search no passo 4. Essa diferença não autoriza assumir equivalência técnica entre os produtos.

| Passo | Na referência | Pergunta que precisa aparecer no desenho local |
| --- | --- | --- |
| 1 | Pessoa, Application Gateway com WAF e aplicativo. | De onde entra a solicitação? O uso é apenas local ou existe uma entrada exposta? Onde se autentica o titular? |
| 2 | O aplicativo invoca o agente por um ponto privado com identidade gerenciada. | Quem tem permissão para solicitar a ação? Como a identidade se reduz ao escopo do projeto? |
| 3 | Agente com modelo e ferramentas disponíveis. | Uma regra basta? Se for necessário julgamento, qual ferramenta o modelo pode solicitar e quem autoriza o efeito? |
| 4 | Recuperação pela rede privada. | Que coleção e revisão são consultáveis? Qual o localizador da evidência? Como uma revogação alcança índice e cache? |
| 5 | Saída externa sob política de rede. | Qual dado pode deixar o ambiente, por qual canal e para qual destino? Quem também observa arquivos gravados no disco? |
| 6 | Modelo recebe contexto relevante. | O que foi incluído, descartado ou contradito? Há uma rota de leitura sem modelo adequado? |
| 7 | Persistência de conversa, resposta e chamadas antes da devolução. | Que registros mínimos permitem explicar e reconciliar a ação? Qual retenção é permitida para cada classe? |

A separação em zonas e a identificação de fluxos são úteis mesmo em uma máquina. Réplicas em três zonas, firewall de nuvem, Bastion, DNS privado, registro de contêineres e banco gerenciado só entram mediante requisito de disponibilidade, administração ou exposição que os justifique. Também representar as tarefas de manutenção, as atualizações dos componentes e os dados que podem sair por canais paralelos.

## Quatro referências complementares

- **[Google Cloud, seleção de padrões agênticos](https://docs.cloud.google.com/architecture/choose-design-pattern-agentic-ai-system?hl=pt-br)**. Ajuda a escolher fluxo fixo, agente único e colaboração especializada. Começar pela alternativa de menor complexidade que passe nos testes.
- **[Google Cloud, infraestrutura RAG](https://docs.cloud.google.com/architecture/rag-genai-gemini-enterprise-vertexai)**. A arquitetura divide preparação de dados e atendimento de consultas. Mostrar o que muda quando entra uma fonte e o que precisa acontecer quando alguém pergunta.
- **[AWS, arquitetura empresarial em três camadas](https://docs.aws.amazon.com/prescriptive-guidance/latest/govern-architect-agentic-ai/enterprise-architecture.html)** e [princípios do Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/design-principles.html). Mostrar responsabilidades e controles transversais. A análise sobre decomposição deve ser conciliada com o custo de coordenação e o escopo disponível.
- **[Microsoft, projeto e avaliação de RAG](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide)**. Distinguir erros de preparo, recuperação, uso de contexto e resposta final.

## Três percursos que o diagrama deve mostrar

```mermaid
flowchart LR
    Q["Pergunta e projeto"] --> P["Autorização e condições"]
    P --> I["Índice permitido"]
    I --> E["Passagem e revisão"]
    E --> V{"Prova suficiente?"}
    V -->|"sim"| A["Resposta com fonte"]
    V -->|"falta ou conflito"| L["Nova investigação ou lacuna"]
    D["Intenção e versão"] --> C["Reserva e escritor"]
    C --> R["Operação"]
    R --> O["Observar destino"]
    O --> G{"Efeito único e compatível?"}
    G -->|"sim"| T["Recibo e releitura"]
    G -->|"incerto"| X["Reter a reserva e reconciliar"]
    F["Origem do dado"] --> Z["Destino efetivo"]
    Z --> S["Observadores e sincronização"]
    S --> H{"Circulação permitida?"}
    H -->|"sim"| Y["Autorizar etapa delimitada"]
    H -->|"não ou desconhecida"| B["Suspender só a etapa"]
```

O primeiro percurso demonstra por que uma resposta é defensável. O segundo protege o efeito de uma ação. O terceiro limita a circulação de dados. Eles interagem. Um resultado pode ter evidência suficiente para informar e continuar sem permissão para agir. Uma escrita local pode produzir uma transmissão por outro serviço.

## Inventário de responsabilidades

As linhas a seguir indicam funções. Uma primeira versão pode agrupar várias delas em um único processo com módulos bem delimitados. Um componente separado precisa de uma razão ligada a desempenho, risco, disponibilidade, dependência ou manutenção.

| Função | Entrada → saída e autoridade | Em caso de perda ou falha | Estado da evidência |
| --- | --- | --- | --- |
| Entrada e fila | Pedido, revisão e prioridade → tarefas por projeto. O titular controla pausa e cancelamento. | Reabrir no último evento confirmado. Conservar complementos. | [Ensaio de reabertura](18-concorrencia.md). Interface permanente proposta. |
| Política e identidade | Escopo, papel, destino e observadores → decisão por ação. | Bloquear a operação afetada. Revogar também resultados derivados. | Procedimentos existentes. Aplicação uniforme proposta. |
| Vigência da decisão | Identificador estável e fonte de estado → revisão esperada, evidência da escolha e anterior substituída. | Se a revisão faltar, responder apenas pela cópia datada e buscar reconciliação. | [Ensaio com versões fictícias](07-portabilidade.md). |
| Procedência do arquivo | Origem efetiva, classe do item e regra aplicável → conferências permitidas, exigidas e dispensadas. | Diante de origem desconhecida, reter o item. Revalidar o destino e seus observadores a cada transição importante. | [Três cenários de aceite](09-aquisicao.md). |
| Catálogo e proveniência | Fonte, versão, direito de uso e passagem → ficha e ligações. | Retomar pelo registro datado, sem inventar acesso. | [Catálogo desta rodada](08-livros.md). |
| Preparação de conteúdo | Documento autorizado → unidades e metadados. | Manter original autorizado e lista de exclusões. Não indexar item retido. | Amostra de 30 fichas. Processamento amplo não executado. |
| Índice | Unidades permitidas → texto e eventual vetor. | Recriar e comparar cobertura. | Python e FTS5 testados. Vetores locais fora da rodada. |
| Recuperação e leitura | Pergunta e filtro → candidatos e trechos. | Reformular se autorizado ou declarar a lacuna. | [Dois conjuntos](19-novas-perguntas.md). |
| Verificação | Alegação e trechos → apoio, conflito, ausência ou limite. | Expor somente o que foi demonstrado. | [Gramática restrita](16-refutacao.md). Avaliação aberta pendente. |
| Escolha de modelo | Dados autorizados, qualidade, memória, custo e prazo → opção disponível. | Leitura ou busca simples se faltar modelo. | Proposta com teste de troca pendente. |
| Ferramentas | Operação delimitada → resposta, falha ou efeito desconhecido. | Isolar credenciais, registrar o estado e respeitar a recusa. | Uso pontual de conectores. Camada comum proposta. |
| Coordenador e fila de efeitos | Meta, reserva e dependências → etapa verificável. | Retomar sem repetir ato incerto. | Concorrência local ensaiada, operação interrompida real fora do ensaio. |
| Acervo | Edição selecionada e direito de acesso → recebimento, relatório e eventual ficha. | Separar risco por item. Exigir decisão pós-relatório. | Procedimento próprio, estado oficial no acervo. |
| Publicação | Documento e revisão-base → cópias verificadas por destino. | Conservar original e retomar só o destino incompleto. | GitHub privado e cofre existentes. A prova de cada publicação é externa ao próprio texto. |
| Observabilidade | Eventos mínimos → custo, latência, condição de retomada e alerta. | Limitar logs e impedir exposição de conteúdo. | Medições de ensaio. Monitor de produção não ativado. |
| Recuperação e manutenção | Manifesto, provas e componentes compatíveis → restauração validada. | Voltar ao último estado verificável sem apagar mudanças manuais. | [Roteiro](07-portabilidade.md). Outro equipamento não testado. |

## Vistas e perguntas de desenho

| Vista | O que a futura entrega precisa resolver |
| --- | --- |
| Contexto | Pessoas, projetos, fontes, destinatários, limites de confiança e propriedade de cada estado. |
| Aplicações e armazenamentos | O que roda junto, o que precisa de processo próprio, dados oficiais, derivados descartáveis e dependências opcionais. |
| Componentes | Interfaces de busca, verificação, execução e confirmação. Quem pode observar, alterar, publicar ou cancelar. |
| Sequências | Pergunta normal e sem prova, entrada durante uma pausa, transferência, ausência de recibo e revisão de uma ideia já existente. |
| Implantação | Máquina mínima sem rede, máquina com modelo local, integração externa autorizada e substituição de ambiente. Marcar sincronizadores e ferramentas auxiliares. |
| Ciclo documental | Entrada, classificação, versão, consulta, substituição, retenção, descarte autorizado, restauração e evidência de integridade. |
| Decisões | Alternativas rejeitadas, motivo, evidência, custo, estado atual e condição para reabrir a escolha. |

Usar as vistas do [C4](https://c4model.com/diagrams), o [diagrama de implantação](https://c4model.com/diagrams/deployment), o modelo [arc42](https://arc42.org/overview/) e [registros de decisões de Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions). Para cada seta, identificar origem, destino, conteúdo, finalidade, permissão, condição de sucesso, repetição permitida e reação à falha. Para cada armazenamento, indicar autoridade, retenção, quem escreve, leitores, observadores secundários e prova de restauração.

## Primeiro cenário integrado para avaliar o desenho

1. Um executor recebe cinco trechos antigos no topo. Falta a fonte de vigência. O fluxo deve pedir a confirmação ausente e declarar a lacuna sem inventar a versão. Restabelecida a autoridade, identificar a revisão e citar a frase, a condição e o valor negado. Se o motivo não foi informado, preservar essa ausência.
2. Registrar uma intenção e produzir um efeito de teste. Interromper antes do recibo. Um novo executor encontra uma pausa, uma revogação e um destino sob observação incompatível. Cada controle também precisa bastar sozinho. Manter a reserva e permitir que a frente independente continue.
3. Após nova autorização válida e confirmação do destino, reconciliar primeiro. Registrar as tentativas, conferir quantos efeitos o destino realmente produziu e reler o recibo. Nenhum tratamento automático deve transformar ausência de resposta em licença para reenviar.

O [teste local](18-concorrencia.md) exercitou a passagem de um processo Python a outro em um banco local. Para a implantação, testar também a revogação durante uma chamada, o encerramento abrupto e um serviço remoto cujo efeito ainda não esteja visível. **Impedem a implantação** a quebra de acesso ou de pausa, circulação indevida, versão inventada, certeza sem apoio, duplicação de efeito incerto e perda de controles após a recuperação.

## Ordem de construção sugerida

1. **Documentos e identidade.** Uma pessoa sem rede encontra a última decisão, uma substituída, o motivo e a prova. Uma mudança manual fica preservada.
2. **Busca reconstruível.** Perder o índice custa tempo de reconstrução e preserva a resposta demonstrável. Uma pergunta sem prova continua sem resposta positiva.
3. **Efeitos e destinos.** Uma pausa, revogação, cota incerta ou pasta observada impede a operação correspondente. Uma queda entre efeito e recibo não duplica o efeito.
4. **Assistência opcional.** Comparar modelos, embeddings e reordenação em perguntas reservadas. Retirar e reinserir cada dependência sem perder a consulta básica.
5. **Duração, concorrência e manutenção.** Testar dois trabalhadores, duas máquinas e troca de executor. Medir custo, recuperação, divergência de relógio e falha parcial de publicação.

**Critério de conclusão do desenho.** Uma pessoa deve poder seguir cada requisito até uma interface, uma política, uma autoridade de dados e um teste. Quando faltar um serviço, a vista deve mostrar o que continua funcionando, o que fica em espera e que evidência permite voltar. Produto sem requisito ou seta sem destino verificável permanece como opção a justificar.
