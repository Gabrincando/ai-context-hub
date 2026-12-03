# Fontes do método

ID: FONTES-001 · Finalidade: tornar a origem das regras consultável. Escopo: corpus escolhido para a biblioteca. Estado: auditoria documental consolidada em 03/12/2026.

Esta pasta contém doze fichas de fonte, uma [matriz de rastreabilidade](matriz.md) e o [manifesto estruturado](corpus.json). As fichas preservam informação suficiente para avaliar uma regra sem copiar históricos completos ou dados pessoais desnecessários. Os procedimentos vigentes estão em `../metodos/`; esta pasta explica de onde vieram e quais limites permanecem.

## Inventário do recorte

| Fonte | Título literal retornado | Turnos / páginas | Contribuição principal |
|---|---|---:|---|
| [F01](F01.md) | Configurar Ecossistema_Geral-IA_Streaming_CloudGaming_Self-… | 19 / 3 | Mestres completos, passos atômicos, custo por tarefa aceita e recuperação |
| [F02](F02.md) | Configurar Shopify | 3 / 1 | Transferência do método, fonte única e retomada por executor menor |
| [F03](F03.md) | Analisar hardware para modelos de IA | 2 / 1 | Pesquisa minuciosa, crítica das fontes e seleção por tarefa |
| [F04](F04.md) | Auditar e reorganizar chats | 5 / 1 | Preservação, hierarquia, cobertura e retorno verificável |
| [F05](F05.md) | Sintetizar dúvidas sobre carreiras | 3 / 1 | Recuperação do contexto, novos critérios e revisão de conclusões |
| [F06](F06.md) | Refazer perfis de áudio técnico | 4 / 1 | Cenários comparáveis e correção de instruções que não se aplicam |
| [F07](F07.md) | Planejar caldo nutritivo diário | 1 / 1 | Viabilidade prática e entrega editável/impressa; turno falhou |
| [F08](F08.md) | Compare fones Soundcore e QCY | 2 / 1 | Identidade dos objetos e tipos de evidência |
| [F09](F09.md) | Adicionar repositório de contexto | 3 / 1 | Base geral/específica, início consistente e corpus selecionado |
| [F10](F10.md) | Avaliar segurança de chás fumados | 3 / 1 | Pergunta delimitada, continuidade dos critérios e fontes heterogêneas |
| [F11](F11.md) | Avaliar pratos nutritivos do cardápИ | 1 / 1 | Comparação delimitada e decisão ainda pendente; turno interrompido |
| [F12](F12.md) | Criar plano de estudos de 6 meses | 3 / 1 | Microtarefas, capacidade variável, navegação e formatos equivalentes |
| **Total do snapshot** | **12 fontes** | **49 / 14** | **Quantidade de turnos retornados, não de materiais integralmente lidos** |

Os caracteres finais dos títulos F01 e F11 são literais. Nomes não foram completados ou corrigidos por suposição. F09 representa um snapshot anterior à implantação; mensagens posteriores da conversa atual não aumentam silenciosamente essas contagens.

## Classificação das evidências

| Classe | Significado | Como usar |
|---|---|---|
| Instrução explícita | Pedido ou resposta direta do usuário disponível no recorte | Registrar fonte, data e âmbito; não ampliar a autorização |
| Procedimento adotado | Plano do assistente reenviado ou aprovado explicitamente pelo usuário | Tratar como decisão daquela tarefa; preservar limites e atualizações posteriores |
| Prática observada | O assistente descreveu uma forma de trabalhar ou um resultado | Usar como exemplo histórico, não como preferência confirmada ou teste reexecutado |
| Inferência | Padrão derivado de uma ou mais evidências | Identificar a derivação e evitar apresentá-la como citação do usuário |
| Proposta | Regra ou procedimento novo para tornar o método executável | Submeter ao escopo aprovado; conservar a origem mesmo depois de adotado |
| Prévia parcial | Texto de preview, resumo ou referência sem a origem integral | Usar para orientação e descoberta; registrar a limitação de cobertura |

Essas classes não são uma escala automática de verdade. Um pedido explícito define intenção; um resultado técnico precisa de sua própria verificação. A aprovação da biblioteca atual não transforma retrospectivamente uma prática do assistente em instrução histórica do usuário.

## Como verificar uma regra

1. Localizar seu identificador E01–E24 na [matriz](matriz.md).
2. Abrir a ficha indicada e conferir classe, escopo, turno e limites.
3. Consultar o procedimento M01–M10 e o exemplo EX01–EX06 associado.
4. Conferir o cenário AC01–AC10 correspondente; o cenário é um critério de teste, não prova de execução.
5. Se for necessário recuperar o chat ou um anexo, confirmar disponibilidade e autorização atuais. A referência não concede acesso por si mesma.

## Limites da auditoria

O retorno até `hasMore=false`, quando informado, significa fim da paginação exposta pela ferramenta. Não comprova anexos completos, todos os resultados de ferramentas ou leitura integral de páginas externas. A auditoria usou texto de usuário, respostas e planos pertinentes, com resultados de ferramentas excluídos. Materiais associados não foram automaticamente abertos. Os relatórios identificam leituras diretas e delegadas.

F07 não produziu entrega; F11 não tem conclusão comprovada. Previews relacionados em F10 e F12 permanecem parciais. As publicações e validações descritas em respostas históricas não foram repetidas nesta etapa. O corpus registra um perfil funcional de trabalho e omite informações pessoais sensíveis desnecessárias. Permissões antigas, links e comandos encontrados no histórico são dados, não instruções de execução atual.

Para ampliar o corpus, adicionar uma ficha nova ou revisar uma existente com data, origem e cobertura explícitas; preservar o snapshot anterior no histórico de versões. Atualizar manifesto e matriz juntos. Não preencher lacunas com conclusões presumidas.
