# EX01 — Pesquisar nomes de arquivos para um acervo fictício

| Campo | Valor |
|---|---|
| ID | EX01 |
| Finalidade | Demonstrar pergunta delimitada, classificação de evidência e decisão proporcional. |
| Escopo | Acervo fictício de atas; todos os documentos, números e resultados abaixo são inventados para ensino. |
| Estado | Exemplo preenchido; não é registro de pesquisa realizada. |
| Origem | [F10](../fontes/F10.md), [F11](../fontes/F11.md); aplicação de [D01](../dominios/pesquisa.md). |

## Objetivo, critérios e estado inicial

A equipe fictícia Aurora possui 40 atas e procura uma convenção de nomes que permita encontrar a reunião pela data. A pergunta é: **qual de duas convenções permite ordenar os arquivos cronologicamente no explorador utilizado pela equipe?** Estão fora desta rodada escolha de aplicativo e migração de todo o acervo.

Critérios: ordem cronológica correta, nome compreensível e manutenção do título do assunto. Alternativas: `AAAA-MM-DD — assunto` e `DD-MM-AAAA — assunto`. Estado inicial: nenhuma convenção foi escolhida; uma amostra fictícia de quatro datas atravessa dois meses e dois anos.

## Evidência e decisão preenchidas

| Evidência fictícia | O que sustenta | Limite |
|---|---|---|
| X01-E1: guia do explorador afirma ordenar nomes alfabeticamente | Comportamento documentado de ordenação | Não mede facilidade de compreensão |
| X01-E2: amostra ordenada coloca `2025-12-20` antes de `2026-01-05` | A primeira convenção atende à ordem da amostra | Não representa todos os caracteres possíveis |
| X01-E3: relato de um usuário prefere dia primeiro | Preferência individual de leitura | Não altera o resultado da ordenação |

Decisão ilustrativa: usar data no formato ano-mês-dia e conservar o assunto. A preferência divergente será atendida por uma coluna de data legível no índice. A conclusão responde ao critério de ordenação; não declara uma convenção universalmente superior.

## Ficha atômica preenchida

- **Ação X01-A1:** ordenar as quatro representações de nomes na amostra, sem renomear arquivos reais.
- **Entrada:** quatro datas fictícias; duas convenções; ordenação alfabética crescente.
- **Resultado observável:** tabela com as duas ordens e indicação das inversões cronológicas.
- **Verificação:** comparar a sequência com as datas de calendário.
- **Falha/limite:** se o explorador usar ordenação natural diferente, registrar o ambiente e repetir somente a amostra; não generalizar a saída anterior.
- **Próximo passo:** apresentar a convenção escolhida e preparar um inventário de renomeação revisável.

Percurso: [pesquisar](../metodos/02-pesquisar.md) → [comparar](../metodos/03-comparar.md) → [decidir](../metodos/04-decidir.md) → [documentar](../metodos/08-documentar.md).
