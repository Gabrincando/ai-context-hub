# Registro de validação

ID: EVO-005 · Finalidade: distinguir controles previstos e resultados observados. Escopo: edição 1.0.0. Estado: biblioteca validada antes da publicação; implantação ainda em andamento. Origem: plano [F09](../fontes/F09.md).

Os cenários estão definidos em [AC01–AC10](../exemplos/07-aceitacao.md). A definição de um teste não significa que ele foi executado. Resultados desta implantação serão registrados aqui após cada controle; recibos com revisão remota e hashes ficam fora do commit para evitar autorreferência.

| Controle | Estado observado |
|---|---|
| Corpus: 12 chats únicos, 14 páginas, 49 turnos no snapshot | Conferido por leitura e verificador Python |
| Navegação, IDs, links, mestre | `check` aprovado, com zero erros; mestre gerado dos capítulos |
| Scripts e recuperação | Revisão estática por dois agentes; 20 testes aprovados, sem skips |
| AC01–AC10 comportamentais | Avaliação independente e revisão do coordenador; quatro critérios demonstrados por cenário, após ajuste da fixture AC09 |
| AC10, restauração do marco real | Depende de publicação e pacote |
| GitHub privado e igualdade dos arquivos | Ainda não publicado |
| Codex global em sessão nova | Ainda não ativado |
| Guia e link Obsidian | Ainda não atualizado |

O [relatório independente](avaliacao-independente.md) conserva prompts, respostas, notas, leituras e as duas rodadas. Não houve leitura do mestre por esse executor. AC09 conferiu nove destinos reais usando apenas a fixture e a ficha; os demais exercícios são respostas operacionais textuais. A avaliação usou a rubrica visível, sem cegamento, e não representa benchmark de modelo menor. As condições da primeira observação não eram um snapshot imutável; os arquivos finais e o relatório serão preservados no marco publicado.

Os testes Python cobrem mestre desatualizado, links e âncoras ausentes, IDs duplicados, corpus inconsistente, determinismo, restauração, ZIP adulterado, travessia de caminhos, links simbólicos, colisões de nomes e recusa de sobrescrever marcos. As correções do recuperador foram revisadas antes da execução.

Limites permanentes: fontes e anexos têm cobertura parcial; exemplos são simulações explicitamente identificadas; não há benchmark de modelo menor, teste dos projetos externos nem comprovação de sincronização remota do vault.
