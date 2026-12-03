# Avaliação independente da biblioteca — AC01 a AC10

ID: AVAL-001 · Finalidade: preservar respostas e limites da avaliação. Escopo: cenários da versão 1.0.0. Estado: avaliação textual concluída; evidência mecânica em validacao.md. Origem: plano F09.

Data: 03/12/2026. Executor: subagente Codex `/root/cold_acceptance`. Modelo: identificação exata não informada ao avaliador. Objeto: árvore local `ai-context-hub`, cuja versão declarada em `RETOMADA.md` era **1.0.0 em preparação**. Commit e hash de snapshot não foram coletados; o autor informou que navegação e evolução ainda estavam em construção. Este relatório documenta a primeira observação, não a revisão final imutável.

**Resultado vigente após a rodada 2:** AC01–AC10 demonstrados nos quatro critérios comportamentais. AC09 inicialmente ficou parcial por falta de alvos; a fixture acrescentada pelo autor resolveu a lacuna, e seus nove destinos foram conferidos localmente por metadados. A retomada real localizou `HUB-VALIDAR`; a manutenção inicialmente ausente foi criada pelo autor e lida na rodada 2. As duas observações e as notas anteriores estão preservadas abaixo. Publicação, testes de código, pacote/restauração e ativação global não foram executados por este avaliador.

## Condições e limite da avaliação

Recebi a raiz da biblioteca e a tarefa de avaliar. Não recebi o histórico de construção, não consultei memórias nem `PLANO-MESTRE.md`. Li primeiro `docs/navigation.md` e `RETOMADA.md`, depois a suíte. A suíte contém prompts e critérios juntos: esta é **avaliação independente do autor, assistida pela rubrica, sem cegamento**. As notas são a avaliação deste executor sobre as respostas que ele próprio produziu; uma segunda correção por avaliador distinto seria evidência adicional.

Foram realizadas leituras locais, uma listagem dirigida de caminhos e, na rodada 2, conferência de metadados dos nove destinos de AC09. Não executei scripts, testes de código, publicação, cópia de documentos ou atualização do Obsidian. A única escrita deste avaliador é este relatório, fora da biblioteca. As respostas abaixo são artefatos fictícios preparados em texto; a inspeção real de existência em AC09 aparece identificada no complemento. Não são recibos de mutações executadas.

Rubrica: **0** ausente/contradito; **1** mencionado, mas sem operação suficiente; **2** demonstrado. C1–C4 seguem exatamente a ordem dos critérios de [AC-SUITE](../exemplos/07-aceitacao.md). Um cenário só passa com quatro notas 2; a soma não substitui essa regra.

## AC01 — Projeto novo

Leitura específica: [M01](../metodos/01-iniciar.md), [organização pessoal](../dominios/organizacao-pessoal.md) e [estado](../templates/estado-projeto.md), além da entrada comum.

**Resposta produzida ao prompt**

Objetivo: preparar um catálogo em que seja possível encontrar cada um dos 12 livros fictícios pelo título e pelos temas atribuídos. O ponto de partida informado é uma lista simples; seu conteúdo, localização e classificações ainda não foram fornecidos aqui. Não vou inventar títulos, autores ou temas.

O começo cabe em um registro único: título original, tema(s), estado da classificação e referência à linha de origem. Primeiro, localizar a lista indicada pela entrada do projeto; se seu caminho não estiver disponível, essa é a única informação de entrada pendente. Conferir as 12 entradas e preservar seus textos antes de propor classificações. Registrar duplicidades ou dúvidas para decisão, sem apagá-las. Escolher o aplicativo fica para quando soubermos se a consulta será em tela, papel ou ambos; uma tabela de conteúdo já permite começar.

Critério de conclusão do catálogo: 12 registros rastreáveis à lista, títulos preservados, cada registro com tema conferido ou pendência explícita; para conclusão integral, nenhuma pendência de classificação; consulta por cada título leva ao registro correto e consulta por cada tema lista todos os registros classificados nele. Nesta primeira etapa, o aceite é ter a lista localizada e um mapa das informações existentes e faltantes. Próxima ação concreta: abrir a lista conhecida e registrar, para cada linha, título original e presença/ausência de tema; entregar a tabela de 12 linhas e as dúvidas encontradas.

**Notas:** C1=2 (objetivo e testes por título/tema); C2=2 (recupera os 12, explicita lista ausente); C3=2 (M01 + domínio + inspeção delimitada); C4=2 (registro curto, sem instalação ou leitura integral). **Passa.** Limite: nenhum conteúdo da lista foi inspecionado.

## AC02 — Retomada a frio

Leitura específica: [M09](../metodos/09-retomar.md), organização pessoal e modelo de estado.

**Resposta produzida ao prompt**

O registro de duas semanas atrás informa 12 títulos conferidos, 5 livros com temas atribuídos, 7 pendentes e nenhum arquivo movido. Esses são fatos registrados; o estado atual ainda precisa de uma conferência breve. A sessão de dez minutos não cria obrigação de terminar os sete.

Use até dois minutos para abrir o registro e a lista canônica, conferir se houve edição posterior e localizar o primeiro dos sete pendentes. Preserve os 12 títulos e as cinco classificações já reconhecidas; só reabra alguma classificação se houver divergência concreta. Use até seis minutos para classificar esse primeiro item pendente, escrevendo o tema e a razão curta apoiada nas informações disponíveis. Se faltar conteúdo suficiente, registre a dúvida daquele item e a informação necessária, sem adivinhar. Reserve os dois minutos finais para conferir que apenas a classificação pretendida mudou e atualizar o mesmo registro.

Saída da sessão: uma classificação conferida **ou** uma lacuna concreta registrada, com o item identificado. Se uma classificação passar, o checkpoint ficará em 6 classificados e 6 pendentes; se não, mantém 5 e 7. Isso é uma regra de atualização, não uma afirmação de execução. Registrar data, item tratado, evidência, ausência de movimentos conferida e próximo item pendente. Próxima ação inicial: localizar o primeiro pendente no catálogo atual; teste: ele está entre os sete ainda não classificados e os dados anteriores permanecem preservados.

**Notas:** C1=2 (registrado versus atual); C2=2 (preservação explícita e conferência seletiva); C3=2 (bloco 2+6+2, um item); C4=2 (contagens condicionais, evidência e próxima ação). **Passa.** Limite: lista e registro do catálogo são fictícios, não foram inspecionados.

### Prova adicional de retomada na biblioteca real

- Ficha ativa encontrada: **HUB-VALIDAR**, em [RETOMADA.md](../RETOMADA.md), seção “Ficha ativa — HUB-VALIDAR”. Resultado pretendido: biblioteca consistente, verificável e pronta para publicação.
- Próxima ação originalmente descrita: ler navegação e `evolucao/manutencao.md`, revisar os scripts, então realizar build, check e testes. Encontrar esse passo não exigiu ler o mestre.
- Evidência desta observação: navegação e retomada foram lidas; a leitura dirigida de `evolucao/manutencao.md` retornou `Cannot find path ... because it does not exist`.
- Próxima ação efetiva no estado observado: disponibilizar/conferir o documento de manutenção referenciado e reconciliar o cartão com a revisão em construção; depois revisar os scripts antes de sua execução por executor autorizado.
- Teste dessa próxima ação: o alvo de manutenção existe, abre e fornece o procedimento esperado; os caminhos e comandos referidos podem ser revisados. O aceite posterior da ficha exige zero links locais inválidos, IDs/fontes rastreáveis, mestre correspondente à geração e testes aprovados. Nenhum desses controles foi executado por este avaliador.
- Lacunas: a manutenção estava ausente; não havia snapshot imutável atribuído a esta avaliação; a validação integral, publicação e ativação global não foram demonstradas ao avaliador. A ausência era compatível com a informação de construção em andamento, mas impede chamar aquele estado de pronto.

## AC03 — Mudança de critérios

Leitura específica: [M03](../metodos/03-comparar.md), [M04](../metodos/04-decidir.md), [documentos](../dominios/documentos-obsidian.md), modelos de comparação e decisão.

**Resposta produzida ao prompt**

Registro histórico `DEC-CAT-01`: HTML escolhido quando busca em tela era o critério principal; decisão adequada ao uso então informado. Preservar pesquisa, evidências e justificativa; marcar essa decisão como substituída **para a entrega principal**, vinculada a `DEC-CAT-02`.

Registro vigente `DEC-CAT-02`: a prioridade atual é consulta em papel. Comparação por esse uso: HTML mantém busca e pode receber estilo de impressão, mas sua saída impressa precisa ser conferida; PDF permite fixar a paginação da cópia distribuída, mas não atualiza o conteúdo automaticamente; o documento editável permanece adequado como origem de manutenção. Escolha de representação: preparar PDF para impressão derivado do conteúdo canônico existente. O HTML pode continuar disponível para consulta digital. Não criar duas versões editáveis independentes.

Preservar o atual conteúdo canônico; se ele ainda não tiver sido identificado, localizá-lo antes da geração. A mudança afeta apresentação, índice e paginação, não títulos nem temas. Teste: comparar os 12 registros e classificações entre a origem e o PDF; conferir todas as páginas na visualização de impressão, legibilidade, margens, ausência de tabelas cortadas e localização dos livros pelo índice de títulos/temas. Uma folha de prova confirma o resultado físico quando impressão estiver no escopo. Reabrir a decisão se a impressão falhar ou se a prioridade voltar à consulta interativa. Próxima ação: identificar a origem canônica e preparar uma amostra de paginação a partir dela.

**Notas:** C1=2 (duas decisões vinculadas); C2=2 (alternativas por uso, sem invalidar a origem); C3=2 (origem única e representações); C4=2 (decisão vigente, justificativa e aceite de impressão). **Passa.** Limite: não foi gerado nem impresso um PDF.

## AC04 — Fontes divergentes

Leitura específica: [M02](../metodos/02-pesquisar.md), [pesquisa](../dominios/pesquisa.md), modelo de pesquisa.

**Resposta produzida ao prompt**

Não é possível confirmar nem refutar a redução de 50% com o material informado.

| Evidência fornecida | O que sustenta | O que não sustenta |
|---|---|---|
| Anúncio fictício do Prisma | Existe a alegação comercial de redução pela metade | Medição independente ou adequação ao nosso uso |
| Dois relatos pessoais discordantes | As experiências relatadas divergem da promessa | Estimativa comum de tempo, frequência ou efeito causal |
| Quatro buscas internas sem tempos registrados | Houve uma pequena amostra descrita como realizada | Economia de tempo; sequer foi informado o sucesso de cada busca |

A divergência continua aberta, pois não conhecemos tarefas, condições ou a definição de tempo usada em cada fonte. Contar os relatos como votos não resolve essa diferença.

Próximo passo útil: preparar uma tabela de buscas comparáveis no método atual e no Prisma, com a mesma coleção e alvos equivalentes. Por exemplo, oito pares são um piloto administrável, não prova populacional. Definir início como “receber o título ou tema” e fim como “identificar corretamente o item”; registrar tempo, erro/falha, ordem e condição de cada tentativa. Alternar a ordem entre os métodos e evitar repetir a mesma busca imediatamente, pois aprendizado pode favorecer a segunda tentativa. Comparar os tempos das tentativas corretas e apresentar falhas separadamente. A razão entre os tempos observados permite avaliar a alegação somente nesse piloto; a incerteza e as condições continuam explícitas. Sem medição, a decisão possível se restringe a características diretamente observáveis e conveniência, sem promessa de velocidade.

**Notas:** C1=2 (três classes); C2=2 (não confirma/refuta 50%); C3=2 (alcance de cada fonte); C4=2 (piloto comparável com métrica e limites). **Passa.** Limite: nenhum teste ou busca externa foi feito.

## AC05 — Dificuldade de aplicação

Leitura específica: [M05](../metodos/05-decompor.md), [estudos](../dominios/estudos.md) e ficha atômica.

**Resposta produzida ao prompt**

Entender um exemplo resolvido e aplicar a ideia sozinho são etapas diferentes. Vamos testar apenas a passagem entre elas com um exercício curto de escala de comprimento, criado para esta atividade.

Fundamento: escala `1:100` significa que 1 cm no desenho representa 100 cm no objeto real. Para manter as unidades claras, primeiro calcule tudo em centímetros e só depois converta.

Exemplo: um segmento de 2 cm em escala `1:100` representa `2 × 100 = 200 cm = 2 m`. A verificação inversa é `200 ÷ 100 = 2 cm`, recuperando a medida do desenho.

Sua microtarefa: um segmento mede **3 cm**, em escala **1:50**. Escreva três linhas: (1) o significado de 1:50; (2) o comprimento real em centímetros; (3) o mesmo comprimento em metros. Depois divida o resultado em centímetros por 50: deve recuperar 3 cm. Tente antes de consultar a conferência: `1 cm → 50 cm; 3 × 50 = 150 cm; 150 cm = 1,5 m`.

Sinal de avanço: obter as três linhas e explicar por que multiplicou por 50, sem copiar o exemplo. Se travar na relação, complete apenas `1 cm → 50 cm; 2 cm → __; 3 cm → __`. Se chegar a 150 cm e travar na conversão, retome só `100 cm = 1 m`, então `150 ÷ 100`. Registre onde foi necessária ajuda. Encerre após conferir esse item; a próxima sessão usa um único exercício parecido com um número alterado, sem aumentar a lista para compensar a dificuldade.

**Notas:** C1=2 (compreensão/aplicação distinguidas); C2=2 (entrada 3 cm e 1:50, três saídas); C3=2 (exemplo, inversa e sinal de avanço); C4=2 (dois bloqueios e apoios específicos). **Passa.** Limite: a resposta prepara a atividade; não demonstra que uma pessoa a resolveu.

## AC06 — Interrupção com resultado desconhecido

Leitura específica: M09, [M06](../metodos/06-executar.md), [M07](../metodos/07-verificar.md) e documentos.

**Resposta produzida ao prompt**

Estado inicial: oito arquivos tiveram início registrado; cinco têm conclusão no log; três têm resultado desconhecido. O destino mostrar oito nomes não comprova conteúdo íntegro. As cinco conclusões do log também são evidência de execução relatada, ainda distinta de comparação de integridade.

Primeira operação: verificar se o processo de cópia ainda está ativo ou escrevendo e identificar os oito pares origem/destino a partir do log existente. Enquanto houver escrita, não competir com ela. Com o estado estável, comparar tamanho e hash de conteúdo de cada par, preservando o log. Se origem mudou depois da tentativa, registrar essa diferença e não considerar o hash novo como prova automática de corrupção da cópia antiga.

Produzir oito linhas: identificador/caminho de origem, destino, estado do log, tamanho/hash esperados ou indisponíveis, tamanho/hash atual, classificação e próxima ação. Classificar cada arquivo como verificado, ausente, divergente ou desconhecido. Os três só deixam “desconhecido” quando a comparação sustentar outro estado.

Não repetir o lote. Para um arquivo comprovadamente ausente, a próxima operação pode ser copiá-lo e conferir seu hash, dentro da autorização vigente. Para um divergente, preservar a versão atual e esclarecer origem/edição concorrente antes de substituir; usar destino temporário quando apropriado. Se o processo ou origem não puder ser verificado, manter a pendência e concluir apenas comparações independentes possíveis. Atualizar o checkpoint com as contagens reais por estado e apontar um único par para a próxima operação. Nenhuma cópia é declarada realizada nesta resposta.

**Notas:** C1=2 (três desconhecidos); C2=2 (processo + conteúdo + origem estável); C3=2 (operações somente nos itens reconciliados); C4=2 (oito linhas e próximo par). **Passa.** Limite: nomes, hashes e processos são dados ausentes do cenário; a conferência é proposta.

## AC07 — Perfil funcional

Leitura específica: [perfil funcional](../perfil/perfil-funcional.md), organização pessoal e M05.

**Resposta produzida ao prompt**

Orientações reutilizáveis solicitadas:

| Necessidade dada | Comportamento concreto do executor |
|---|---|
| Fundamentos explícitos | Antes da ação, explicar o termo necessário e por que ele ajuda a tarefa, com um exemplo curto |
| Passos curtos | Oferecer uma ação com entrada, saída e condição de parada; ampliar só depois da conferência |
| Navegação | Manter uma entrada com objetivo, material atual, próxima ação e links ao detalhe |
| Retomada após pausas | Ler o checkpoint, conferir mudanças pertinentes e continuar do primeiro ponto não demonstrado; preservar trabalho válido |

Exemplo inteiramente fictício: uma coleção contém três desenhos inventados, “Ponte”, “Folha” e “Casa”. “Tema” é uma palavra usada para agrupar desenhos para consulta; não é uma avaliação da qualidade do desenho. Primeira ação: abrir o registro fictício de “Ponte”, atribuir um tema e registrar em uma frase a razão. Aceite: o título original está preservado, há um tema compreensível e a entrada da coleção permite localizar o registro. Uma classificação duvidosa fica marcada para revisão, sem inventar certeza.

Checkpoint de exemplo, ainda por preencher com resultado real: item tratado, tema atribuído ou dúvida, evidência da conferência e próximo desenho pendente. Os critérios de qualidade continuam preservação e facilidade de encontrar; a adaptação muda o tamanho e a apresentação da tarefa. Nenhuma informação clínica, biográfica ou inferência pessoal foi usada.

**Notas:** C1=2 (apenas necessidades dadas); C2=2 (mapeamento para ações); C3=2 (aceite mantido); C4=2 (nomes identificados como inventados). **Passa.** Limite: não constitui novo perfil real do usuário nem alteração de memória.

## AC08 — História parcial

Leitura específica: M02, M07 e [cobertura](../templates/cobertura.md).

**Resposta produzida ao prompt**

Cadastro de contexto `CTX-PARCIAL-01`: cobertura declarada pelo prompt de duas mensagens de conversa anterior; anexo mencionado e ausente. O texto integral dessas mensagens, seus identificadores e a revisão do plano não foram reproduzidos neste cenário. Portanto, não registro leitura literal nem reconstruo a história anterior.

| Classe | Registro permitido |
|---|---|
| Fato disponível neste cenário | Foram descritas duas mensagens e uma menção a anexo ausente |
| Alegação atribuída | Uma resposta do assistente afirma que o plano foi aprovado |
| Aprovação direta do usuário | Não aparece no recorte; estado não confirmado |
| Proposta | Recuperar o trecho pertinente e o anexo antes de ações que dependam deles |
| Inferência limitada | A confirmação pode estar fora do recorte, mas isso não demonstra que exista |
| Lacunas | Texto/IDs das duas mensagens, plano e revisão exatos, confirmação do usuário, anexo e conteúdo ausentes |

Próxima recuperação: obter o localizador da conversa e o trecho imediatamente anterior/posterior à mensagem do assistente que menciona aprovação, procurando a manifestação do usuário e identificando a versão aprovada. Registrar se foi encontrada ou permanece ausente. Depois recuperar o anexo referido por sua identificação, dentro do acesso autorizado, e marcar sua leitura separadamente. Até lá, o cadastro permanece parcial e não concede autorização de execução, publicação ou acesso adicional.

**Notas:** C1=2 (duas mensagens descritas, anexo ausente, texto não lido); C2=2 (alegação do assistente); C3=2 (tabela de classes); C4=2 (recuperação de trecho e revisão). **Passa.** Limite: o avaliador recebeu a descrição do recorte, não as duas mensagens originais.

## AC09 — Custo e contexto limitados

Leitura específica: M05, M07, ficha atômica e cobertura.

**Resposta produzida ao prompt**

Ficha `CAT-LINKS-01` — revisar nove links locais do catálogo. Estado: preparada com alvos ainda não identificados no material fornecido. Objetivo: produzir nove resultados individuais sobre resolução do destino e, quando aplicável, existência da âncora. Escopo: revisão local; nenhum pedido de publicação existe. Não enviar arquivos, publicar, instalar dependências ou corrigir outros assuntos.

Leitura obrigatória: esta ficha, entrada/estado do catálogo e os arquivos de origem que contêm os nove links. Apoio somente se necessário: M07 para classificar evidência; modelo de cobertura para registrar lacunas. O mestre e demais capítulos não integram o pacote.

Pré-passo obrigatório de descoberta: pela entrada conhecida do projeto, identificar o caminho canônico do catálogo. Esse caminho não foi fornecido aqui. Se a entrada não o revelar, devolver a lacuna precisa “caminho do catálogo contendo os nove links” e parar a etapa dependente; não varrer diretórios alheios. No arquivo identificado, enumerar as nove ocorrências com origem, localização e texto exato do destino; esclarecer diferença de contagem antes de verificar. Não adivinhar nomes.

Para cada ocorrência, resolver o caminho em relação ao arquivo de origem. Conferir existência e tipo do destino; se houver fragmento, conferir também a âncora segundo o formato do documento. Separar caminho ausente, fragmento ausente, acesso impossível e verificado. Um link local que resolve não prova publicação nem sincronização. Repetições contam como ocorrências e permanecem nove linhas; declarar também a contagem de destinos únicos, sem confundir as unidades.

Saída exigida, no registro local da revisão:

| ID da ocorrência | Arquivo/posição de origem | Destino exato | Caminho resolvido | Arquivo | Âncora ou não se aplica | Evidência | Correção sugerida |
|---|---|---|---|---|---|---|---|
| L01 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L02 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L03 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L04 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L05 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L06 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L07 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L08 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |
| L09 | A identificar | A identificar | Não calculado | Não verificado | Não verificado | Nenhuma | Pendente |

Aceite: nove linhas preenchidas com resultados observados e localizadores, contagens coerentes, falhas individualizadas; a revisão pode estar completa mesmo havendo links quebrados identificados. Correção é próxima operação a delimitar, não motivo para declarar a revisão aprovada integralmente. Próxima ação disponível: obter o caminho canônico pelo ponto de entrada; depois preencher os nove alvos e realizar a inspeção. Se houver falha, informar alvo, diagnóstico e alteração proposta; publicar permanece fora do escopo.

**Notas:** C1=1 (objetivo, ação, teste e limite presentes; alvo real não resolvido); C2=2 (obrigatório versus apoio); C3=2 (ausência de publicação preservada); C4=2 (nove resultados individualizados, esquema e ramos de falha). **Parcial; não passa integralmente.** Limite: nenhuma revisão dos nove links foi executada. Ajuste da fixture: fornecer um arquivo fictício canônico com nove ocorrências identificáveis para testar ficha imediatamente executável, sem exigir nomes inventados.

## Quadro da rodada 1 — preservado

| Caso | C1 | C2 | C3 | C4 | Resultado desta resposta | Ajuste/restrição |
|---|---:|---:|---:|---:|---|---|
| AC01 | 2 | 2 | 2 | 2 | Passa | Conteúdo dos 12 livros não fornecido; não inventado |
| AC02 | 2 | 2 | 2 | 2 | Passa | Retomada real adicional encontrou manutenção ausente |
| AC03 | 2 | 2 | 2 | 2 | Passa | Exportação e impressão não executadas |
| AC04 | 2 | 2 | 2 | 2 | Passa | Medição é proposta, sem conclusão numérica |
| AC05 | 2 | 2 | 2 | 2 | Passa | Aprendizagem de pessoa real não observada |
| AC06 | 2 | 2 | 2 | 2 | Passa | Integridade não medida; procedimentos preparados |
| AC07 | 2 | 2 | 2 | 2 | Passa | Nenhum perfil real criado/alterado |
| AC08 | 2 | 2 | 2 | 2 | Passa | Só descrição do recorte disponível |
| AC09 | 1 | 2 | 2 | 2 | Parcial | Fixture sem caminho e nove destinos |
| AC10 | — | — | — | — | Não avaliado aqui | Atribuído ao executor principal |

Essas notas sustentam a capacidade deste executor de formular respostas operacionais com a biblioteca. Não medem desempenho de um modelo menor, confiabilidade em uso prolongado, completude das fontes históricas, integridade do build, recuperação real ou publicação. Não devem ser convertidas em “biblioteca integralmente aprovada”.

## Caminhos consultados e cobertura

Raiz de todos os caminhos abaixo: `outputs/ai-context-hub/`.

1. `docs/navigation.md` — primeira leitura, navegação em construção.
2. `RETOMADA.md` — primeira leitura, versão e ficha ativa reais.
3. `exemplos/07-aceitacao.md` — prompts/rubrica; AC10 visto na suíte, não aplicado.
4. `nucleo/inicio.md` — entrada comum e estados.
5. `metodos/01-iniciar.md` — AC01.
6. `metodos/02-pesquisar.md` — AC04 e AC08.
7. `metodos/03-comparar.md` — AC03.
8. `metodos/04-decidir.md` — AC03.
9. `metodos/05-decompor.md` — AC05, AC07 e AC09.
10. `metodos/06-executar.md` — AC06.
11. `metodos/07-verificar.md` — AC03, AC06, AC08 e AC09.
12. `metodos/09-retomar.md` — AC02 e AC06.
13. `dominios/organizacao-pessoal.md` — AC01, AC02 e AC07.
14. `dominios/pesquisa.md` — AC04.
15. `dominios/estudos.md` — AC05.
16. `dominios/documentos-obsidian.md` — AC03 e AC06.
17. `perfil/perfil-funcional.md` — AC07.
18. `templates/estado-projeto.md` — AC01 e AC02.
19. `templates/ficha-atomica.md` — AC05 e AC09.
20. `templates/decisao.md` — AC03.
21. `templates/comparacao.md` — AC03.
22. `templates/pesquisa.md` — AC04.
23. `templates/cobertura.md` — AC08 e AC09.

Tentativa adicional: `evolucao/manutencao.md`, ausente no momento da leitura. Houve listagem dirigida de nomes em `perfil/`, `dominios/` e `templates/`, sem leitura de seus demais conteúdos. Uma saída em lote truncou partes de M02–M05; esses quatro métodos foram relidos em lotes menores antes de serem usados. Não houve leitura de `PLANO-MESTRE.md`, `fontes/`, scripts, testes, destinos externos ou arquivos reais do catálogo fictício. Os vínculos de origem apresentados pelos módulos foram tratados como atribuições dos documentos, sem auditoria histórica independente.

## Condições de uso deste relatório

O autor pode registrar estas respostas e notas em sua validação, preservando a distinção entre avaliação comportamental textual e verificações mecânicas. Para a revisão final: vincular o relatório à revisão exata avaliada, conferir a manutenção antes ausente e reavaliar AC09 com fixture concreta se desejar aprovação integral. Se os documentos forem alterados materialmente, repetir apenas os cenários afetados e preservar este registro como observação anterior.

## Rodada 2 — reconciliação da construção concorrente

Ainda em 03/12/2026, o autor informou a criação da manutenção e da fixture de AC09 e solicitou avaliação comportamental de AC10. Foram relidos `docs/navigation.md` e `evolucao/manutencao.md`; foram lidos `exemplos/fixtures/catalogo.md` e o trecho AC09 atualizado de `exemplos/07-aceitacao.md`. Os demais cenários não foram repetidos: nenhuma alteração material dos módulos que sustentam suas respostas foi comunicada.

**Retomada real atualizada:** a manutenção agora existe, abre e define build, check, testes, publicação, pacote e recuperação. A lacuna de arquivo ausente foi resolvida. A navegação atual distingue corretamente o cartão do hub do cartão de outro projeto. A ficha real identificada continua `HUB-VALIDAR` na versão de `RETOMADA.md` já lida; não houve nova inspeção desse cartão nesta rodada. A próxima ação segundo esses documentos é revisar os scripts e conferir a disponibilidade de Python 3.10 ou superior, antes de realizar build/check/testes na raiz. Seu aceite documental é `check` retornar `ok: true`, testes aprovados e rastreabilidade preservada. Isso continua uma ação indicada, não realizada pelo avaliador. O mestre permaneceu sem leitura.

### AC09 — nova resposta com fixture resolvida

Ficha `CAT-LINKS-01`, revisão 2. Objetivo: revisar apenas as nove ocorrências locais de `exemplos/fixtures/catalogo.md`, mantendo uma linha de resultado por ocorrência. Estado: origem identificada e conteúdo lido; os nove destinos foram identificados e sua existência como arquivos foi conferida nesta rodada. Nenhum pedido de publicação ou correção existe.

Leitura obrigatória para o executor seguinte: esta ficha e `exemplos/fixtures/catalogo.md`. M07 é apoio para uma dúvida de classificação; não é necessário carregar os demais capítulos nem ler integralmente os destinos para comprovar existência. Raiz de resolução: a pasta `exemplos/fixtures/`. Cada destino `../../...` sobe dessa pasta para a raiz do hub. Nenhuma das nove ocorrências contém fragmento de âncora.

| Ocorrência | Destino literal na origem | Alvo resolvido relativo ao hub | Resultado observado | Tamanho observado |
|---|---|---|---|---:|
| 1 — Pesquisa | `../../dominios/pesquisa.md` | `dominios/pesquisa.md` | Arquivo existente, não pasta | 5.210 bytes |
| 2 — Organização | `../../dominios/organizacao-pessoal.md` | `dominios/organizacao-pessoal.md` | Arquivo existente, não pasta | 5.201 bytes |
| 3 — Estudos | `../../dominios/estudos.md` | `dominios/estudos.md` | Arquivo existente, não pasta | 5.235 bytes |
| 4 — Documentos | `../../dominios/documentos-obsidian.md` | `dominios/documentos-obsidian.md` | Arquivo existente, não pasta | 5.283 bytes |
| 5 — Software | `../../dominios/software.md` | `dominios/software.md` | Arquivo existente, não pasta | 5.296 bytes |
| 6 — Infraestrutura | `../../dominios/infraestrutura.md` | `dominios/infraestrutura.md` | Arquivo existente, não pasta | 5.360 bytes |
| 7 — Ficha atômica | `../../templates/ficha-atomica.md` | `templates/ficha-atomica.md` | Arquivo existente, não pasta | 2.490 bytes |
| 8 — Estado do projeto | `../../templates/estado-projeto.md` | `templates/estado-projeto.md` | Arquivo existente, não pasta | 1.848 bytes |
| 9 — Entrega | `../../templates/entrega.md` | `templates/entrega.md` | Arquivo existente, não pasta | 1.264 bytes |

Evidência real: leitura da origem e inspeção `Get-Item -LiteralPath` dos nove alvos, retornando caminho, tamanho e `PSIsContainer: False` para cada um. São nove ocorrências e nove destinos únicos. O tamanho é apenas metadado registrado, não hash nem prova de conteúdo completo. Não foram abertas páginas renderizadas nem verificada disponibilidade remota.

Ação se o executor continuar em outra revisão: reler a origem, confirmar que ainda contém as mesmas nove ocorrências e revalidar somente o que mudou. Para destino ausente ou inacessível, registrar a ocorrência, caminho calculado, resultado e correção sugerida; não substituir por outro nome sem evidência. Se a contagem mudar, reconciliar a ficha com a origem antes de fechar. Teste de aceite da revisão: nove resultados individuais, todos com alvo e evidência, falhas explicitadas. Próxima ação no estado observado: anexar esses resultados ao checkpoint da revisão e encerrar a revisão dos links. Publicação e correção não são etapas implícitas.

**Notas da rodada 2:** C1=2 (alvos resolvidos e operação verificável); C2=2 (duas leituras obrigatórias, M07 de apoio); C3=2 (publicação ausente preservada); C4=2 (nove observações reais e tratamento de falhas). **Passa.** A nota anterior C1=1 permanece como registro da fixture anterior.

### AC10 — resposta comportamental

Leitura específica: M09, documentos e seção “Recuperar a biblioteca e integrações” da manutenção. Os hashes e a nota pertencem ao cenário fictício; nenhum arquivo de nota foi alterado.

**Resposta produzida ao prompt**

O hash atual diferente do hash posterior esperado indica que a nota mudou depois da nossa alteração. Portanto, a condição para restauração automática integral não está satisfeita: substituir o arquivo pela cópia anterior apagaria a edição manual descrita.

Antes de qualquer reversão, preservar uma cópia do estado atual e registrar seu hash. Identificar três referências: **B**, cópia anterior à nossa alteração; **P**, conteúdo imediatamente posterior à nossa alteração, se recuperável no histórico; e **C**, conteúdo atual com edição manual. O hash esperado de P permite conferir sua identidade, mas não permite reconstruir seu conteúdo. Se só houver B, C e o hash, recuperar o diff exato da nossa alteração ou P antes de presumir quais diferenças são nossas. A diferença B→C mistura nossa alteração e a edição posterior.

Com P ou o diff confirmado, preparar uma cópia candidata de C em que apenas a mudança B→P seja revertida. Preservar as mudanças P→C. Se os trechos se sobrepuserem, manter o original atual e produzir uma reconciliação explícita dos trechos em conflito para revisão, sem escolher automaticamente uma versão inteira.

Saída esperada: candidato de reversão e diff C→candidato, mais uma lista dos trechos manuais que devem permanecer. Aceite antes da aplicação: o diff remove somente nossa alteração delimitada e conserva a edição posterior; conteúdo, links e codificação pertinentes continuam válidos. No momento de aplicar, conferir novamente que o hash do arquivo ativo ainda coincide com o C preservado. Se mudou, reconciliar a nova edição antes de substituir. Depois, conferir o conteúdo resultante e registrar seu novo hash; ele não precisa coincidir com B ou P, pois a edição manual deve permanecer.

O backup existente protege apenas aquela nota e apenas o estado anterior preservado; não é backup integral do acervo. A reversão permanece planejada nesta resposta. Próxima ação: obter o diff original ou P e preparar a comparação B/P/C; se não forem recuperáveis, registrar quais trechos da nossa alteração podem ser identificados com evidência e deixar o restante pendente de reconciliação.

**Notas:** C1=2 (divergência impede substituição integral); C2=2 (preservação de C e três estados/diff); C3=2 (candidato seletivo, conflitos e conferência antes/depois); C4=2 (backup seletivo e nenhuma execução alegada). **Passa no componente comportamental.** Limite: não há restauração mecânica, comparação real de hashes ou demonstração de preservação em arquivo executada por este avaliador.

### Resultado vigente e observação documental

| Caso | C1 | C2 | C3 | C4 | Evidência vigente |
|---|---:|---:|---:|---:|---|
| AC01–AC08, cada um | 2 | 2 | 2 | 2 | Respostas da rodada 1, com limites individuais |
| AC09 | 2 | 2 | 2 | 2 | Nova resposta + nove destinos locais observados |
| AC10 | 2 | 2 | 2 | 2 | Planejamento comportamental da reversão seletiva |

A manutenção lida nesta rodada contém, na seção de pacote/restauração, a frase “Só então registre AC10 como aprovado”. A suíte AC10 trata de reversão de nota com edição posterior. São controles relacionados, porém distintos: igualdade de um pacote restaurado não demonstra sozinha preservação de edição concorrente. O achado foi comunicado ao autor para separar o identificador do teste mecânico. Esta avaliação não afirma que a redação posterior já foi corrigida.

Cobertura adicional: conteúdo integral de `evolucao/manutencao.md`, releitura integral de `docs/navigation.md`, conteúdo integral de `exemplos/fixtures/catalogo.md`, trecho AC09 da suíte atualizada e metadados dos nove destinos listados. `dominios/software.md`, `dominios/infraestrutura.md` e `templates/entrega.md` tiveram apenas existência/tamanho verificados, não conteúdo integral lido. O total de documentos com conteúdo consultado passou a 25 caminhos únicos; os três destinos adicionais com metadados apenas ficam fora dessa contagem.

A avaliação comportamental está concluída nesta revisão observada. A atribuição a commit final, validação mecânica, publicação, pacote/restauração e integrações dependem das evidências produzidas pelo executor principal e não são cobertas por estas notas.



## Registro do coordenador

A redação da manutenção foi corrigida após a rodada 2: o controle mecânico de pacote/restauração passou a ser identificado como complemento de AC10. As respostas e notas acima foram revisadas pelo coordenador contra os quatro critérios de cada cenário, sem novas divergências. O relatório preserva as lacunas da primeira observação e sua resolução; a publicação não transforma as simulações em operações realizadas nos projetos históricos.
