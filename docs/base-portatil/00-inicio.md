# Base portátil de IA

ID: BPI-000 · Edição documental 1.2.1 · 25/12/2026

**Para retomar em dois minutos**, abra [as decisões e seus motivos](17-revisoes.md). Para planejar o sistema, use [os requisitos do diagrama](10-diagrama.md). Para localizar um trecho sem modelo, use [a consulta local](20-consulta.md).

A primeira entrega reúne pesquisa, catálogo e ensaios reproduzíveis. O GitHub privado mantém o método. O Obsidian dá acesso à mesma coleção técnica. Cada projeto conserva seus próprios estados e permissões. A coleção não contém livros integrais, credenciais ou dados de conta.

**Para citar sem ambiguidade**, combine documento e referência. `BPI-012/E11` indica uma ficha técnica desta coleção. Os códigos E01–E24 da matriz histórica do repositório pertencem a outro documento. Para citar uma decisão, use por exemplo `BPI-017/D02`.

## Escolha a pergunta

| Preciso de… | Onde entrar |
| --- | --- |
| Conferir o anexo, artigos, vídeos e horários recebidos | [01 · Cobertura das fontes](01-fontes-do-pedido.md) |
| Saber se as recomendações atribuídas ao Google procedem | [02 · Veredito por afirmação](02-evidencias.md) |
| Melhorar busca, indexação e recuperação | [03 · Rotas de pesquisa](03-busca.md) e [12 · Trinta leituras](12-colecao.md) |
| Saber quando responder, revisar ou reconhecer uma lacuna | [04 · Conferência e abstenção](04-verificacao.md) |
| Trabalhar por prazo ou até a meta | [05 · Operação e retomada](05-operacao.md) |
| Separar um complemento, experimento ou projeto | [06 · Organização de projetos](06-projetos.md) |
| Trocar ambiente, agente, modelo ou hardware | [07 · Portabilidade](07-portabilidade.md) |
| Escolher livros e edições ou conferir uma cota | [08 · Catálogo](08-livros.md) e [09 · Recebimento](09-aquisicao.md) |
| Preparar o próximo planejamento | [10 · Fluxos, componentes e testes](10-diagrama.md) |
| Refazer as medições | [11 · Série 1](11-ensaio.md), [13 · Perguntas](13-casos.md) e [14 · Reprodução](14-reproduzir.md) |
| Conferir um erro e a tentativa de corrigi-lo | [15 · Contraprova](15-contraprova.md), [16 · Refutação](16-refutacao.md) e [18 · Concorrência](18-concorrencia.md) |
| Entender o que mudou com a revisão crítica | [17 · Decisões e pareceres](17-revisoes.md) e [19 · Outras 12 perguntas](19-novas-perguntas.md) |
| Procurar uma expressão em todas as notas | [20 · Consulta offline e validação do catálogo](20-consulta.md) |

## Quando uma resposta pode estar desatualizada

Para responder “qual regra vale hoje?”, encontre a revisão vigente na fonte do projeto. Na [simulação com sete revisões](07-portabilidade.md), os cinco primeiros resultados de busca estavam desatualizados. Para uma decisão concreta que mudou nesta rodada, confira [como verificar um livro conforme a origem](09-aquisicao.md).

## O que os ensaios mudaram

- **Busca.** O BM25 por ficha recuperou uma fonte esperada no trio em 22/24 consultas iniciais e 11/12 consultas adicionais. Os trigramas chegaram a 23/24 e 10/12. Manter os dois como alternativas mensuráveis. Ainda falta testar vetores com o mesmo controle.
- **Resposta.** Um campo preparado antecipadamente escondia uma atribuição indevida. Ao retirar essa pista, foi possível testar valor, negação e condição de entrada em uma gramática pequena. O [teste da negação](18-concorrencia.md) agora registra o valor negado e o trecho exato. A resposta geral em linguagem natural continua em avaliação.
- **Continuidade.** Uma simulação conservou um único efeito após interromper a etapa do recibo. Outra exercitou duas conexões concorrentes e preservou a pausa de uma frente. Dois processos sucessivos preservaram uma reserva enquanto o acesso estava bloqueado. Foram controles simulados em um único computador.

**Próxima decisão de projeto.** Escolher as vistas e os cenários de aceite do sistema a partir dos [três percursos](10-diagrama.md). A primeira versão deve demonstrar que uma pessoa consegue reencontrar uma decisão, a justificativa e a fonte sem depender da conversa anterior. Permanecem para outra etapa a implantação dos serviços, a escolha dos modelos e a ativação de rotinas contínuas.
