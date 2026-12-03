# EX04 — Atualizar uma nota fictícia preservando texto manual

| Campo | Valor |
|---|---|
| ID | EX04 |
| Finalidade | Demonstrar alteração seletiva, validação local e recuperação condicionada ao estado atual. |
| Escopo | Cofre fictício com uma nota e um índice; nomes e estados são exemplos, não caminhos reais a executar. |
| Estado | Exemplo preenchido; nenhuma alteração real representada. |
| Origem | [F04](../fontes/F04.md), [F10](../fontes/F10.md), [F12](../fontes/F12.md); aplicação de [D04](../dominios/documentos-obsidian.md). |

## Objetivo e preparação

O pedido fictício autoriza acrescentar os resultados de uma pesquisa à nota `Exposição Aurora.md` e ligar a nota no índice. Critérios: preservar os dois parágrafos manuais existentes, adicionar uma seção de resultados, manter links válidos e permitir recuperação dos dois alvos.

Estado inicial: a nota existe; o índice ainda não contém o atalho. Há uma cópia seletiva dos dois arquivos. Os rótulos `H-nota-antes` e `H-indice-antes` representam hashes a serem calculados em execução real; **não são valores SHA-256 válidos**.

## Evidências e decisão fictícias

X04-E1 representa a comparação que mostra os dois parágrafos originais intactos. X04-E2 representa a leitura local do novo link e sua resolução. X04-E3 representa os hashes posteriores conhecidos. A decisão é considerar concluída a publicação local, mantendo sincronização remota como não verificada.

Uma mudança posterior fictícia altera o primeiro parágrafo da nota. Nesse momento, restaurar automaticamente a cópia anterior apagaria trabalho que não pertence à publicação. A recuperação dessa nota passa a exigir reconciliação; a existência do backup não autoriza sobrescrita cega.

## Ficha atômica preenchida

- **Ação X04-A1:** acrescentar a seção “Resultados da pesquisa” ao final da nota autorizada.
- **Pré-condição:** destino confirmado, cópia seletiva existente e estado inicial registrado.
- **Resultado observável:** seção nova com três resultados e referências, preservando o texto anterior.
- **Verificação:** reabrir o arquivo, comparar o trecho original e conferir os links adicionados.
- **Falha/limite:** se o arquivo mudar entre leitura e escrita, reconciliar antes de aplicar; não usar a versão antiga como verdade atual.
- **Recuperação:** restaurar somente quando o hash atual corresponder ao posterior esperado; divergência exige revisão seletiva.
- **Próximo passo:** inserir o atalho no índice e verificar os dois caminhos.

A entrega fictícia informaria os alvos, o conteúdo acrescentado e a verificação local. Não afirmaria backup integral do cofre, sincronização remota ou restauração executada. A cópia de recuperação tem alcance limitado aos arquivos selecionados.

Percurso: [executar](../metodos/06-executar.md) → [verificar](../metodos/07-verificar.md) → [documentar](../metodos/08-documentar.md) → [encerrar](../metodos/10-encerrar.md).
