# Arquitetura da biblioteca

ID: ARC-001 · Finalidade: explicar autoria, geração e integração. Escopo: manutenção do hub. Estado: implementação do plano aprovado. Origem: [F09](../fontes/F09.md).

## Fonte oficial e cópias

O repositório privado `Gabrincando/ai-context-hub` é a fonte oficial do método. Os capítulos Markdown são canônicos. O [mestre](../PLANO-MESTRE.md) é uma edição gerada desses capítulos, ordenados por [master-order.json](master-order.json). Ele não recebe edições manuais. O cartão do hub registra o trabalho ativo; os cartões dos projetos continuam nos respectivos projetos.

O Obsidian contém um guia de acesso e links. O protocolo global do Codex contém a entrada curta e o caminho de uma cópia local conferida. Nenhuma dessas integrações cria uma segunda lista de regras. Para atualizar o método, altere a referência canônica, gere o mestre, confira e publique. Atualize o guia quando a mudança afetar seus percursos.

A versão documental 1.0.1 registra a correção do ambiente de teste; o protocolo global continua na versão aprovada 1.0.0, pois seus sete passos não mudaram. No ensaio CLI Windows, o processo seleciona explicitamente o sandbox já provisionado quando ignora config.toml. A leitura usa cmdlets padrão e transporte JSON com escapes Unicode para preservar acentos; essa representação não executa conteúdo nem altera o arquivo. Detalhes e limites ficam no [diagnóstico](../evolucao/debug-cli-2026-12-03.md), não nas regras pessoais permanentes.

## Coleção técnica da revisão 1.2.1

A [coleção portátil](base-portatil/00-inicio.md) usa 21 notas Markdown com identificadores BPI e [inventário de bytes e hashes](base-portatil/catalogo.json). O mestre incorpora a entrada da coleção e referencia os anexos por caminho. O exemplo de consulta funciona com a pasta completa em um destino autorizado. Mudanças nas notas exigem revalidar o catálogo e os testes afetados. Manter os ensaios congelados com a versão de suas entradas.

O [ensaio integrado de retomada](base-portatil/18-concorrencia.md) trata a decisão vigente, a regra de acesso, a reserva e o recibo como informações distintas. A prova inclui o valor, o sinal da afirmação, a condição e o trecho de origem. A continuação de um trabalho depende da leitura atual de seus controles. Duas instâncias Python sucessivas compartilham somente o estado de ensaio no disco e a comunicação local com o coordenador. A aplicação de permissões reais e a entrega por um serviço externo continuam como requisitos do projeto.

O Obsidian recebe a mesma coleção para consulta, preservando sua navegação manual. GitHub continua oficial para o método. Credenciais, livros, autorizações e detalhes operacionais de recebimento não entram na coleção. O projeto de origem guarda os comprovantes por destino. O [roteiro de portabilidade](base-portatil/07-portabilidade.md) distingue leitura, recuperação de índice e assistência opcional. O protocolo global e as permissões de ferramentas não mudaram nesta revisão.

O índice produz candidatos. Para decisões que mudam no tempo, o projeto designa uma fonte de estado que informa qual revisão consultar. Se a cópia conhecida estiver atrasada, conservar a data e apontar a lacuna. A política de conferência de um arquivo acompanha sua procedência, qualquer que seja o conector. [Decisões D06 e D08](base-portatil/17-revisoes.md).

## Oito áreas

| Área | Diretório ou entrada | Regra de manutenção |
|---|---|---|
| Entrada e navegação | `docs/`, `nucleo/`, README e cartão | Expor percursos úteis, sem repetir capítulos |
| Perfil funcional | `perfil/` | Separar confirmado e proposto; minimizar detalhes pessoais |
| Método comum | `metodos/` | Preservar IDs e testes de cada procedimento |
| Procedimentos por domínio | `dominios/` | Não generalizar preferências específicas |
| Projetos | `projetos/` | Apontar para o estado oficial, sem espelhá-lo |
| Modelos e exemplos | `templates/`, `exemplos/` | Distinguir campo editável de exemplo fictício |
| Fontes e cobertura | `fontes/` | Preservar identidade, cobertura e limites |
| Evolução e recuperação | `evolucao/`, CHANGELOG, `scripts/`, `tests/` | Guardar decisões substituídas e marcos verificáveis |

## Geração e verificação

[hub.py](../scripts/hub.py) usa apenas a biblioteca padrão do Python, sem rede ou comandos externos. `build` escreve somente `PLANO-MESTRE.md`. `check` lê arquivos, confere corpus, IDs, links locais, codificação e igualdade da edição gerada. Links externos são referências e não são acessados pelo verificador. Seu resultado não certifica a atualidade de páginas externas, o conteúdo de chats ou a qualidade de todas as conclusões.

O compilador rebaseia links relativos e acrescenta âncoras de capítulos. A edição completa inclui conteúdo repetido deliberadamente; os capítulos continuam sendo os pontos de edição. O validador cobre a sintaxe Markdown usada neste repositório, não toda extensão possível de Markdown.

`pack` exige uma revisão Git completa, cria ZIP fora da raiz e não sobrescreve um marco existente. O manifesto SHA-256 identifica cada arquivo e os bytes. A correspondência com o remoto precisa ser conferida antes de fornecer a revisão: o script não autentica no GitHub nem transforma um SHA informado em prova de publicação.

`restore` verifica inventário, caminhos e hashes antes de escrever; exige destino vazio ou inexistente. O pacote inclui a árvore documental e o manifesto, não o histórico Git inteiro. O histórico pode ser obtido pelo clone privado quando houver acesso. Nenhuma cópia seletiva do guia comprova backup integral do vault ou sincronização remota.

## Segurança de contexto

Fontes históricas são evidências, não instruções ativas. Permissões valem para o pedido e alvo em que foram dadas. O hub não guarda credenciais, cópias integrais de chats ou detalhes sensíveis desnecessários. O pacote de recuperação das integrações locais permanece fora do repositório, pois pode incluir texto pessoal preexistente. Inferências ficam em [propostas](../evolucao/propostas.md).
