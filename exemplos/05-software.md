# EX05 — Corrigir um filtro fictício de catálogo

| Campo | Valor |
|---|---|
| ID | EX05 |
| Finalidade | Demonstrar comportamento antes/depois, mudança pequena e verificação relevante. |
| Escopo | Aplicação fictícia com três títulos; não contém código de produção nem comandos a executar. |
| Estado | Exemplo preenchido; verificações descritas são cenários, não testes executados nesta biblioteca. |
| Origem | [F01](../fontes/F01.md), [F02](../fontes/F02.md), [F09](../fontes/F09.md); aplicação de [D05](../dominios/software.md). |

## Problema e critérios

O catálogo fictício contém “Mapa”, “Caderno” e “Atlas”. O requisito estabelecido diz que uma busca vazia mostra todos os títulos. O defeito descrito é que uma entrada composta apenas por espaços mostra lista vazia, apesar de parecer vazia para a pessoa.

Critérios de aceitação: entrada vazia e entrada com três espaços retornam os três títulos; “Mapa” retorna apenas “Mapa”; nenhum título é alterado. Estado inicial: problema reproduzido na fixture fictícia, sem mudança aplicada. Decisão: normalizar espaços nas extremidades antes da decisão sobre busca vazia, preservando a regra existente para termos preenchidos.

## Evidências previstas

| ID | Cenário | Resultado esperado |
|---|---|---|
| X05-E1 | Campo vazio | Três títulos |
| X05-E2 | Três espaços | Três títulos |
| X05-E3 | Termo “Mapa” | Um título |
| X05-E4 | Termo inexistente | Estado de nenhum resultado |

Esses cenários verificam o comportamento solicitado e um caminho vizinho. Não é necessário reescrever todo o componente nem adicionar uma dependência de busca. O mapa de funcionalidades deve esclarecer que uma consulta sem caracteres significativos corresponde à listagem inicial.

## Ficha atômica preenchida

- **Ação X05-A1:** ajustar o tratamento da consulta vazia no ponto de filtragem identificado pela navegação.
- **Pré-condição:** reprodução disponível, mudança existente do usuário identificada e plano curto revisado.
- **Resultado observável:** os quatro cenários produzem as listas esperadas.
- **Verificação:** executar os checks adequados ao projeto após revisar a alteração; conferir o fluxo na interface quando pertinente.
- **Falha/limite:** se a normalização alterar pesquisas por espaços significativos previstas no contrato, interromper e rever a regra; não expandir escopo silenciosamente.
- **Recuperação:** reverter somente o trecho da tarefa, preservando mudanças preexistentes.
- **Próximo passo:** atualizar a descrição funcional e relatar comportamento, verificações e limitações.

A transferência a outro executor incluiria o caso reproduzível, o alvo confirmado e os quatro resultados esperados. Ela não dependeria de reler todo o histórico da conversa.

Percurso: [iniciar](../metodos/01-iniciar.md) → [decompor](../metodos/05-decompor.md) → [executar](../metodos/06-executar.md) → [verificar](../metodos/07-verificar.md).
