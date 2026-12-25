# Registro de validação

ID: EVO-005 · Finalidade: distinguir controles previstos e resultados observados. Escopo das edições 1.0.0, 1.0.1, 1.1.0, 1.2.0 e 1.2.1. Estado: biblioteca e integrações verificadas; aceite da leitura pelo CLI concluído. Origem: plano [F09](../fontes/F09.md) e continuação autorizada em 03/12/2026.

## Correção da prova e retomada em 25/12/2026

A revisão 1.2.0 foi relida nos dois destinos. A restauração em outro diretório do mesmo PC conferiu os 94 arquivos do repositório, 1.642 links locais e o primeiro resultado de quinze consultas por cópia. Os 22 arquivos da coleção técnica correspondiam aos do cofre. Uma cópia para consulta, com 32 arquivos declarados além do manifesto, reproduziu as duas séries e a comparação com SQLite.

O Hub revisou a documentação e identificou uma perda de informação. O verificador de 1.2.0 produziu a mesma saída para dois valores negados distintos. A [correção da revisão 1.2.1](../docs/base-portatil/18-concorrencia.md) passou em 16 casos com ordem direta e inversa. Dois processos Python sucessivos testaram a retomada em SQLite local. Os controles de acesso e o destino eram simulados. A demonstração não abrange credenciais, serviço real, falha em trânsito ou máquina diferente.

## Recuperação e conferência de vigência em 25/12/2026

A edição 1.1.0 foi relida no GitHub privado. Os 94 arquivos restaurados em diretório vazio corresponderam ao recibo da revisão. O verificador conferiu 1.603 links locais no conjunto restaurado. As 21 notas e o catálogo corresponderam à cópia do Obsidian. Doze consultas deram o mesmo primeiro resultado nos dois diretórios, incluindo uma sem correspondência. As classificações das duas séries e o controle com SQLite foram reproduzidos. Os tempos de construção e consulta variaram.

O [ensaio de vigência](../docs/base-portatil/07-portabilidade.md) aplicou dez critérios a dados fictícios diferentes sobre cada uma das duas bases. A versão válida ficou de fora dos cinco itens mais bem classificados. Foi possível resolver o caso a partir de uma revisão esperada fornecida separadamente. Esse teste revela uma condição do método. Não mede a capacidade de um agente sem histórico, nem a disponibilidade de uma autoridade externa real.

## Evidência técnica complementar de 25/12/2026

A [série de desenvolvimento](../docs/base-portatil/11-ensaio.md) avaliou 30 fichas e 24 consultas. A [segunda série](../docs/base-portatil/19-novas-perguntas.md) usou 12 novas perguntas de verificação. A [troca de mecanismo](../docs/base-portatil/15-contraprova.md) preservou o primeiro resultado nos 24 casos, inclusive onde estava errado. A [refutação](../docs/base-portatil/16-refutacao.md) e a [concorrência local](../docs/base-portatil/18-concorrencia.md) mediram condições textuais, pausas e reconciliação. O [catálogo](../docs/base-portatil/catalogo.json) permite comparar as 21 notas. Esses controles não demonstram migração física, acesso universal, execução contínua ou segurança de mídia.

## Registro das edições iniciais

Os cenários estão definidos em [AC01–AC10](../exemplos/07-aceitacao.md). A definição de um teste não significa que ele foi executado. Resultados desta implantação serão registrados aqui após cada controle; recibos com revisão remota e hashes ficam fora do commit para evitar autorreferência.

| Controle | Estado observado |
|---|---|
| Corpus: 12 chats únicos, 14 páginas, 49 turnos no snapshot | Conferido por leitura e verificador Python |
| Navegação, IDs, links, mestre | `check` aprovado, com zero erros; mestre gerado dos capítulos |
| Scripts e recuperação | Revisão estática por dois agentes; 20 testes aprovados, sem skips |
| AC01–AC10 comportamentais | Avaliação independente e revisão do coordenador; quatro critérios demonstrados por cenário, após ajuste da fixture AC09 |
| Recuperação mecânica, complementar a AC10 | Primeiro marco `597a3677446810b5fcfc9355de0922aeaf6c0215`: 69 arquivos restaurados com hashes corretos e check aprovado na pasta separada |
| GitHub privado e igualdade dos arquivos | Primeiro marco publicado e comparado por SHA Git dos 69 arquivos; revisão final identificada no recibo externo |
| Codex global em sessão nova | Ativado; marcador, versão, caminho e sete passos reconhecidos em duas sessões efêmeras |
| Leitura dos três documentos pelo CLI isolado | Falha inicial preservada; quatro novas variantes, última aceita: três leituras com texto integral correspondente e zero U+FFFD, sandbox read-only mantido |
| Guia e links Obsidian | Guia criado; links no Início e organização; quatro wikilinks novos conferidos |
| Recuperação das integrações | Três originais e quatro estados posteriores conferidos; rollback simulado sem alterar os alvos |

O [relatório independente](avaliacao-independente.md) conserva prompts, respostas, notas, leituras e as duas rodadas. Não houve leitura do mestre por esse executor. AC09 conferiu nove destinos reais usando apenas a fixture e a ficha; os demais exercícios são respostas operacionais textuais. A avaliação usou a rubrica visível, sem cegamento, e não representa benchmark de modelo menor. As condições da primeira observação não eram um snapshot imutável; os arquivos finais e o relatório serão preservados no marco publicado.

Os testes Python cobrem mestre desatualizado, links e âncoras ausentes, IDs duplicados, corpus inconsistente, determinismo, restauração, ZIP adulterado, travessia de caminhos, links simbólicos, colisões de nomes e recusa de sobrescrever marcos. As correções do recuperador foram revisadas antes da execução.

Limites permanentes: fontes e anexos têm cobertura parcial; exemplos são simulações explicitamente identificadas; não há benchmark de modelo menor, teste dos projetos externos nem comprovação de sincronização remota do vault.

O [ensaio do Codex](ensaio-codex-2026-12-03.md) registra versões, parâmetros temporários, consumo e bloqueio inicial. O [diagnóstico posterior](debug-cli-2026-12-03.md) distingue a reprodução, a correção processual e o aceite. Os recibos locais conservam hashes e cópias pessoais; não foram publicados neste repositório. O AGENTS global tem 5.182 bytes e conserva integralmente seu texto anterior; seu hash e o de config.toml permaneceram iguais nos quatro testes. No Home, a única mudança da implantação foi inserir o link do guia.
