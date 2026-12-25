# Selecionar a edição e controlar o recebimento

ID: BPI-009 · [Início](00-inicio.md) · [Biblioteca](08-livros.md) · [Retomada](05-operacao.md) · [Histórico](17-revisoes.md)

**Escolha para este sistema.** Começar pelo inventário autorizado e pelos catálogos dos autores e editoras. Usar navegação assistida no Chrome Dev quando a página exigir interação ou quando uma informação da conta estiver expressamente autorizada. Manter o conector MCP atrás de uma interface pequena e auditada. Toda rota passa pela mesma política de autorização, reserva, conferência e incorporação.

Esta nota registra o método e os requisitos da avaliação de 25/12/2026. O procedimento vigente do acervo, as permissões do titular e o parecer aplicável prevalecem na operação. Nenhum exemplo desta nota habilita um conector, transfere uma obra ou renova uma autorização.

## Buscar por área e escolher o melhor exemplar

1. Traduzir a necessidade para uma pergunta. Para “por que a tarefa repetiu o efeito?”, procurar persistência, idempotência, retomada e sistemas distribuídos. Para “por que citou a página errada?”, buscar edição, proveniência, recuperação e avaliação.
2. Conferir o acervo por título normalizado, títulos alternativos, autores, tradutor, edição, idioma e ISBN por formato. Comparar a pasta autorizada e as fichas. Uma ficha sem arquivo é um registro bibliográfico. Um arquivo sem edição confirmada é um candidato.
3. Separar exclusões obrigatórias de preferências. Origem permitida, identidade, licença ou direito de acesso, versão exigida, completude e integridade vêm primeiro. Se PDF for obrigatório, e-book sem formato declarado fica em espera. Evitar somar pontos para compensar um requisito não atendido.
4. Entre equivalentes, preferir edição tecnicamente mais adequada, tradução revisada, errata disponível, texto pesquisável, diagramas e código legíveis, tabelas com cabeçalho e navegação estável. Antes de ter acesso ao exemplar, marcar esses atributos como não verificados.
5. Distinguir edição publicada, rascunho datado, prévia, versão de artigo, anais e resumo. Reimpressão corrigida não implica edição nova. Uma mesma obra pode requerer o original para precisão e a tradução para estudo. Obter duas cópias só se houver necessidade concreta e autorização para ambas.
6. Se o melhor exemplar já existir, reutilizar a referência autorizada. Se a escolha disser respeito a uma área ampla, apresentar a seleção com justificativa e aguardar a escolha prevista pelo acervo.

## Escolher a rota

| Atividade | Preferência | O que exige interrupção |
| --- | --- | --- |
| Conferir edição e disponibilidade pública | Autor, editora, DOI, biblioteca ou repositório institucional. | Título ou edição ambígua, identificação por vendedor sem apoio editorial. |
| Ler um campo autorizado em página interativa | Chrome Dev de IA validado, aba da tarefa, leitura mínima. Checar conexão e condição de observação antes e depois. | Login que demande intervenção, domínio inesperado, foco indevido, pausa humana ou identidade incerta. |
| Coleta estruturada | Conector com origem e operações restritas ou Browser MCP com isolamento validado. | Ferramenta desativada, autorização insuficiente, respostas sem procedência ou risco de misturar sessões. |
| Obter item autorizado em fonte direta | HTTPS do responsável, tamanho e formato previstos, um arquivo por vez, sem cookies de outros provedores nem redirecionamento não conferido. | Divergência, necessidade de login não previsto, mudança de nome ou tamanho, supervisão interrompida, diretório incompatível. |
| Integrar um fornecedor via MCP no futuro | Separar capacidades de consulta bibliográfica, leitura da cota e transferência autorizada. Expor somente o necessário a cada tarefa. | Falta de parecer ou de teste com escopo real. Falha do conector não autoriza contornar o impedimento por outra ferramenta. |

No recorte verificado, o ensaio local do MCP da Z-Library se restringia a um adaptador offline, com o perfil experimental desativado e uso conectado pendente de avaliação. O navegador foi suficiente para observar o indicador diário autorizado. A navegação não comprova que o MCP funciona nem modifica seu estado. O número observado pertence ao registro datado da operação e pode mudar.

## A cota que o conector conhece

A [documentação da revisão auditada, linhas 288–304](https://github.com/rookslog/zlibrary-mcp/blob/70eebdae00a0499819c06c6eb1dcb132883084a5/docs/api.md#L288-L304) confirma a operação `get_limits`. O modo local padrão informa capacidades e política, sem chamada à conta. O [modo conectado, linhas 380–385](https://github.com/rookslog/zlibrary-mcp/blob/70eebdae00a0499819c06c6eb1dcb132883084a5/docs/api.md#L380-L385) pode devolver o teto diário, o consumo, o saldo e o instante de observação. Um perfil com teto conhecido e consumo desconhecido pode não fornecer saldo. A identificação de plano premium não basta.

**Regra conservadora para a rodada.** Controlar o teto pessoal de dez livros por dia e, separadamente, o limite de cada fornecedor quando aplicável. Uma cópia servida por uma universidade não gera solicitação na conta da Z-Library. O controle pessoal registra a aquisição por sua origem real. Não confundir contador congelado, número de arquivos, quantidade de obras, livros incorporados e reservas.

- Para o teto pessoal, calcular o máximo entre zero e dez menos as aquisições confirmadas no período e as reservas ainda não refletidas nessas aquisições.
- Para o provedor, usar o menor saldo confirmado disponível, reduzido apenas pelas reservas daquele provedor ainda fora do contador. Em um único provedor, a regra do acervo equivale a `máx(0, mín(10, limite) − uso confirmado − reservas pendentes)` quando os períodos e o conjunto de operações coincidem.
- Com mais de uma origem, respeitar simultaneamente os tetos aplicáveis. Usar uma chave por intenção e confirmar se o contador já incorporou aquela reserva. Substituir a reserva por consumo na mesma atualização do registro. Não subtrair a mesma reserva duas vezes.
- Se houver relógios ou períodos distintos, não presumir renovação à meia-noite. Conferir a data, o fuso e a validade da observação. Em dúvida sobre a tentativa anterior, segurar a reserva e reconciliar o estado antes de enviar novo pedido.

**Exemplo fictício.** Oito obras já recebidas por várias rotas e uma reserva em aberto deixam uma vaga pessoal. Mesmo que um fornecedor exiba quatro disponíveis, só uma nova intenção cabe no teto. Se dois agentes disputarem a vaga, a consulta e a reserva precisam ocorrer sob uma única decisão de escrita. Um contador lido por ambos antes da gravação não impede a duplicação. [Ensaio local de concorrência](18-concorrencia.md).

## Antes e depois da transferência

1. Registrar a escolha do titular, a origem conferida, o formato, a versão esperada, o tamanho, o método e a área autorizada. Bloquear destino que seja cofre, pasta final, atalho inseguro ou diretório monitorado em conflito com o procedimento. Conferir também os ancestrais e os serviços que podem ler a pasta. Um caminho que existe no disco não garante isolamento.
2. Aplicar o controle de cota e obter reserva exclusiva. Receber sob supervisão, com progresso, limites de tamanho, lista prevista, interrupção segura e ausência de visualização automática. Em divergência, reter. Um arquivo aparentemente completo ainda exige conferência.
3. Inventariar a pasta inteira, incluindo anexos e fluxos adicionais. Comparar tipo real, estrutura, tamanho, estabilidade e SHA-256 de cada arquivo. Registrar se faltar uma referência independente. [ETag HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3) identifica uma representação. Sua semântica não equivale necessariamente a [Content-Digest](https://www.rfc-editor.org/rfc/rfc9530.html).
4. **Aplicar a regra da origem real do arquivo.** Em 25/12/2026, após a primeira revisão desta nota, o titular dispensou os testes de vírus para livros baixados pela **Z-Library**. Nessa hipótese, não fazer testes antivírus nem consultar o VirusTotal. Registrar “dispensado pelo titular para esta origem”. Manter a conferência local de integridade, origem e versão. Para os demais arquivos, observar o procedimento do acervo. Quando ele prescrever a consulta ao [VirusTotal](https://docs.virustotal.com/reference/file-info), utilizar somente o SHA-256 completo, uma vez por arquivo distinto do pedido. Não enviar arquivo, amostra, nome, origem, caminho ou prefixo ao buscador e não pedir reanálise. Separar as datas da consulta e da última análise, as detecções, os mecanismos que concluíram, as suspeitas, as falhas, os tempos excedidos e os formatos sem suporte.
5. Apresentar o relatório e o conjunto elegível. “Sem relatório” deixa a contagem desconhecida. Ausência de detecções não é garantia de segurança. A decisão de incorporar vem depois do relatório. Um teste limitado só autoriza o teste indicado.
6. Após aprovação vinculada aos arquivos, revalidar inventário, tamanho, hash, vínculos e destino. Preservar o arquivo no acervo. Atualizar a ficha e o índice de leitura no Obsidian. No repositório privado, manter apenas metadados permitidos e análise própria. Se a ficha falhar, retomar pela ficha, sem repetir a aquisição.

### Três casos para conferir a regra

| Caso de teste | Resultado esperado |
| --- | --- |
| O livro veio da Z-Library por um conector permitido ou por um navegador autorizado. | Dispensar testes antivírus e consultas de reputação por hash nas duas rotas. Registrar a dispensa específica. |
| A ficha apareceu na Z-Library, mas o PDF foi recebido da universidade ou do autor. | Aplicar a regra geral à transferência direta. A descoberta bibliográfica não determina a origem dos bytes. |
| A procedência é incerta ou o arquivo veio acompanhado de outro item inesperado. | Reter e reconciliar antes de escolher a regra. Não estender a exceção a anexos por associação. |

A dispensa não é um resultado de exame. Também não equivale a “sem relatório”, que é o resultado de uma consulta efetivamente realizada. A orientação não altera a cota ou a aprovação de transferência e incorporação, nem habilita por si uma ferramenta. [Histórico da decisão](17-revisoes.md).

## Critérios de liberação futura do conector

- Demonstração isolada de que a consulta de capacidades não autentica e a consulta real de cota solicita somente o campo autorizado. Garantir que falhas de interpretação permanecem visíveis e que não se registra segredo ou histórico.
- Testes de cota desconhecida, resposta atrasada, última vaga em disputa, transferência parcial, revogação antes do efeito, pasta observada e reinício sem recibo. Provar que uma ação ambígua não se repete.
- Destino, fonte, permissões, limites, auditoria e recuperação aprovados para cada operação. Testar a rota de leitura independentemente da transferência. Preferir a menor superfície de acesso que satisfaça a tarefa.

A decisão de longo prazo é preservar a interface de pesquisa e o livro de registros do acervo mesmo se o provedor, o navegador ou a implementação MCP mudar. Trocar o mecanismo não deve alterar o significado de “recebido”, “conferido”, “aprovado”, “incorporado” ou “lido”.
