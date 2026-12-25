# Decisões e pareceres com histórico

ID: BPI-017 · Revisão documental 1.2.1 · 25/12/2026 · [Início](00-inicio.md) · [Futuro diagrama](10-diagrama.md)

**Como usar.** As decisões do titular definem o comportamento desejado e o escopo autorizado. Uma conclusão de ensaio só vale para o conjunto descrito. Parecer técnico não é aprovação de acesso, implantação ou transferência. As revisões abaixo pertencem à mesma ideia sobre continuidade e organização do conhecimento. Os identificadores de conversas, recibos e estados operacionais ficam no registro privado da rodada.

## Decisões e alternativas

### D01 · Acervo legível, busca substituível e assistência adaptável

**Orientação explícita.** Manter a base técnica completa no Obsidian e no repositório privado. O método pertence ao GitHub e cada projeto mantém seu estado. Obsidian é a entrada de consulta. Legibilidade offline, índice reconstruível e IA local compatível são camadas cumulativas. A troca de máquina não transfere credenciais, autorização ou garantia de desempenho. [Roteiro de retomada](07-portabilidade.md).

**Alternativa adiada.** Usar um serviço de busca ou histórico de chat como único local de conhecimento cria uma dependência que impede reconstrução se o serviço faltar. A decisão será reavaliada se houver um formato mais útil que preserve origem, revisão e exportação completa.

### D02 · O campo certo pode esconder um erro de interpretação

**O que mudou.** A primeira medição [acertou os doze pares com resposta e recusou as doze lacunas](11-ensaio.md) com metadados previamente preparados. A segunda revisão observou que o nome do campo já distinguia os casos. A [contraprova](15-contraprova.md) reproduziu um falso aceite ao usar o campo genérico. Atribuir compreensão de linguagem àquele controle seria incorreto.

**Decisão atual de engenharia.** Verificar o conteúdo da passagem e a condição da pergunta. Na [terceira etapa](16-refutacao.md), alterar valor, negação ou entrada mudou a resposta. A [quarta etapa](18-concorrencia.md) testou material irrelevante e correção ambígua. O parecer r4 identificou que duas negações distintas ainda resultavam na mesma classificação. Preservar o valor exato, o sinal, a condição, a localização e a frase que fundamenta a decisão. O método continua limitado a uma gramática pequena. Reabrir quando houver avaliação independente de linguagem aberta.

### D03 · Busca textual como referência de custo e qualidade

**Evidência.** Na [primeira amostra](11-ensaio.md), trigramas alcançaram a maior cobertura entre três resultados. Na [segunda](19-novas-perguntas.md), BM25 por ficha obteve mais acertos no topo. A concordância no primeiro resultado entre implementações não garante correção. E11 e E03 ficaram fora dos trios em ao menos uma pergunta relevante.

**Proposta.** Manter a referência por ficha e alternativas lexicais. Comparar vetores, fusão semântica e reordenação em conjunto reservado. Ganho sustentado em paráfrases sem perda de precisão, privacidade e custo justificaria rever a escolha. Não há avaliação local de vetores nesta rodada.

### D04 · Trabalho prolongado com interrupção e retomada

**Orientação explícita.** Permitir prazo ou meta sem prazo. Se não houver progresso verificável, mudar de estratégia no escopo autorizado, consultar especialistas quando permitido e continuar as partes independentes. Preservar controle de pausa, cancelamento e limites. [Contrato operacional](05-operacao.md).

**Motivo da revisão técnica.** Um conjunto em memória escondia tentativas repetidas de registrar um efeito. [Medição do efeito persistido](16-refutacao.md) e [duas conexões simultâneas](18-concorrencia.md) passaram a separar intenção, tentativa, efeito e recibo. O ensaio seguinte preservou a reserva ao trocar de processo com bloqueios simulados. Falta validar outras máquinas, serviços e atrasos reais.

### D05 · Projetos proporcionais à responsabilidade

**Orientação explícita.** Uma nova mensagem normalmente entra na fila do trabalho. Uma frente temporária pode avançar de forma autônoma e reversível. Se já existe projeto responsável, aproveitar o registro existente. Um novo projeto permanente ou uma mudança de acesso exige justificativa e aprovação. [Critérios e exemplos](06-projetos.md).

**Alternativas descartadas neste recorte.** Um projeto por mensagem fragmenta a história. Uma memória indiscriminada para todas as tarefas mistura permissões. Retomar a decisão se uma frente adquirir manutenção contínua, responsável próprio ou uma fronteira de dados diferente.

### D06 · Contabilizar reservas e observar o destino real

**Decisão operacional e aprendizado.** Conferir o acervo, a autorização, o saldo e o teto pessoal antes de transferir. O consentimento para receber precede o relatório e a decisão de incorporar. [Regras do fluxo](09-aquisicao.md).

**Evidência da rodada.** Durante o recebimento, um vínculo temporário para uma área de sincronização indicou que um arquivo pode ganhar outro observador depois de gravado. A existência do vínculo não demonstra conclusão de envio remoto. A próxima operação foi suspensa. O requisito de confirmar observadores e circulação do dado passou a integrar o [futuro diagrama](10-diagrama.md). Não registrar dados da conta ou hashes de mídia nesta base de método.

**Complemento posterior em 25/12/2026.** Antes desta decisão, a consulta de reputação pelo SHA-256 era prevista para toda nova mídia. Por orientação explícita do titular, livros baixados da Z-Library ficam dispensados de testes de vírus, inclusive da consulta ao VirusTotal. A alteração depende da origem real do arquivo, qualquer que seja o meio de acesso. O titular não informou um motivo. Permanecem as demais verificações locais e o controle de aquisição. As fontes diretas continuam sob a regra geral. [Três situações de aplicação](09-aquisicao.md).

### D07 · Parecer progressivo da mesma ideia

**Orientação explícita.** Encaminhar quando uma evidência relevante estiver pronta e complementar o mesmo registro quando houver mudança de conclusão, risco ou pendência. Conservar versões substituídas. Recebimento, leitura da fonte, parecer e implementação correspondem a provas diferentes.

### D08 · Conferir a vigência fora da classificação por semelhança

**Resultado observado.** No [ensaio de retomada](07-portabilidade.md), os cinco resultados mais parecidos eram todos antigos. A versão 7 só pôde ser tratada como vigente porque havia uma referência de estado independente e uma cadeia verificável.

**Decisão técnica proposta.** Recuperar por similaridade para localizar explicações. Para determinar vigência, usar o identificador da decisão, a autoridade do projeto, a revisão esperada e o vínculo com a anterior. Preservar os motivos que existem e reconhecer os ausentes. Um inteiro maior sozinho não resolve revisões concorrentes, datas de efeito futuras ou uma cópia que deixou de receber atualizações.

## Evolução da revisão crítica

| Revisão | O que o Hub informou ter examinado | Efeito na decisão |
| --- | --- | --- |
| r1 | Contexto original, plano, fontes, roteiro e recontagem de um ensaio histórico. | Separar recuperação, suficiência da prova, fundamentação e abstenção. |
| r2 | Cinco rascunhos da pesquisa e dos controles, em análise documental. | Retirar a pista do nome do campo e medir tentativas de registro além do tamanho final de uma coleção. |
| r3 | [Contraprova](15-contraprova.md) e [refutação](16-refutacao.md), incluindo o código, sem executá-lo no Hub. | Aceite documental limitado. Tratar riscos de sincronização, concorrência de gravadores e contaminação por informação irrelevante. |
| Resposta da origem à r3 | [Ensaio de concorrência](18-concorrencia.md) e [12 perguntas adicionais](19-novas-perguntas.md). | Separar estados de reconciliação, preservar fila entre conexões e comparar resultados em uma amostra diferente. |
| r4 | Edição 1.2.0. O Hub informou leitura integral das notas 00, 07, 08, 09, 10, 17, 18, 19 e 20 e do catálogo, com consulta dirigida das demais. A análise foi documental. | Parecer favorável ao uso no planejamento. Cobrar o valor negado e sua prova. Separar posição inicial e cobertura do trio. Testar retomada com mudança nas condições de acesso. |
| Resposta da origem à r4 | [Correção e duas execuções sucessivas](18-concorrencia.md) e [comparação por métrica](19-novas-perguntas.md). | As restrições simuladas impediram o uso das tabelas protegidas nos 12 pedidos bloqueados. A frente independente avançou. [Critérios para o desenho](10-diagrama.md). |

**Evidência histórica trazida pela r1.** O Hub relatou recontagem de uma coleção fictícia com Qwen3-Embedding-0.6B em CPU. Selecionar sempre o melhor trecho acertou 16 de 16 perguntas respondíveis e também indicou resposta indevida para as 16 lacunas. O corte histórico que eliminou as indicações indevidas preservou 9 acertos. No exemplo do pluviômetro, o trecho sobre frequência teve similaridade 0,6251 para a pergunta pertinente e 0,7252 para a capacidade ausente. O histórico não foi reexecutado nesta rodada. Serve para formular a hipótese de teste, sem recomendar limiar universal ou inferir modelo atualmente disponível.

## O que continua aberto

- Julgar perguntas escritas por usuários reais e reservadas antes da avaliação. Medir a correção e a suficiência dos trechos para respostas completas.
- Demonstrar que isolamento, cancelamento e idempotência atravessam máquinas, serviços e processos com identidades distintas. Verificar serviços que observem o destino e tratar estado desconhecido sem repetição.
- Avaliar uma alternativa semântica com português nativo e termos em inglês quando houver ambiente autorizado. Comparar custos e casos perdidos, incluindo falsos positivos.
- Confirmar cada exemplar, formato e cobertura de leitura na autoridade do acervo. O catálogo não representa aprovações de aquisição.
- Usar os requisitos do próximo planejamento para escolher a implantação. Registrar o que está ausente, o que se recupera sem IA e a prova de restauração de cada função.
