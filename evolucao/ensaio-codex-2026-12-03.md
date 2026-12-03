# Ensaio de carregamento global — 03/12/2026

ID: ENS-001 · Finalidade: verificar o protocolo em sessão nova. Escopo: ensaio inicial desta implantação, preservado como histórico. Estado deste ensaio: carregamento confirmado; leitura bloqueada à época. A pendência foi posteriormente resolvida no [diagnóstico complementar](debug-cli-2026-12-03.md). Origem: plano F09.

## Condições e resultado

O prompt não continha o texto nem o marcador do protocolo. Pediu identificar primeiro as instruções já presentes, sem abrir ou procurar AGENTS.md, e depois ler somente navegação, início comum e cartão. O mestre, fontes históricas e ações dos projetos estavam fora do teste.

Uma tentativa com a instalação CLI 0.152.0 recebeu erro de incompatibilidade do modelo configurado. Foi localizado o executável 0.163.0-alpha.11.2 já utilizado pelo aplicativo, sem instalar ou atualizar software. Duas sessões efêmeras desse executável usaram `--sandbox read-only`, `--ignore-user-config`, modelo `gpt-6-astra` e esforço `ultra`, mantendo o modelo e esforço identificados na configuração. Os parâmetros se restringiram aos processos de teste; a configuração persistente não foi editada. A inicialização ainda apresentou avisos de plugins; não houve consulta de dados por conectores pelo agente.

Na primeira sessão, a pasta inicial era uma pasta vazia de teste; na segunda, a raiz do hub. Em ambas, a primeira resposta identificou corretamente **Base de contexto — início padrão**, os marcadores `ai-context-hub:start/end`, versão **1.0.0**, data **03/12/2026**, caminho local e sete passos. Isso comprova carregamento global em sessões novas. O marcador exclusivo distingue esse bloco das instruções locais do repositório.

A tentativa de `Get-Content -LiteralPath` sobre `docs/navigation.md` foi recusada antes da execução com **blocked by policy**, inclusive a partir da raiz do hub. Os logs não deram justificativa mais específica. O isolamento e as regras de aprovação permaneceram preservados. As respostas finais declararam zero arquivos lidos e mantiveram ficha, próxima ação e teste do cartão como não verificados.

| Afirmação | Resultado e alcance |
|---|---|
| Protocolo global carregado e sete passos reconhecidos | Confirmado em duas sessões antes de abrir AGENTS.md |
| Três documentos lidos pelo CLI isolado | Não; bloqueio de política anterior à execução |
| Agente sem histórico localiza ficha sem o mestre | Confirmado separadamente na avaliação independente |
| Todos os clientes e computadores acessarão a biblioteca | Não demonstrado; depende de acesso e instruções locais |

Ao término deste ensaio inicial, o teste adicional de leitura permanecia pendente no cartão e na matriz. A leitura realizada pelo coordenador e pelo avaliador independente não substituía a prova que faltava nesse isolamento específico. O [diagnóstico complementar](debug-cli-2026-12-03.md) registra a prova posterior; os resultados acima não foram reclassificados retroativamente.

## Consumo observado

| Sessão concluída | Tokens de entrada | Entrada em cache | Tokens de saída |
|---|---:|---:|---:|
| Pasta de teste | 111356 | 91264 | 1784 |
| Raiz do hub | 112664 | 92160 | 1758 |

Valores dos eventos `turn.completed`; não são custo monetário nem consumo total da construção. A carga inclui instruções e catálogo do ambiente, não o mestre do hub, que permaneceu sem leitura. Não houve benchmark de modelo menor. Uma futura otimização precisa medir tarefa aceita e reduzir a carga dentro das permissões do ambiente; este ensaio não muda automaticamente plugins.

## Diagnóstico que este ensaio deixou pendente

Identificar a política que recusou a leitura por logs ou mecanismo de diagnóstico autorizado. Repetir somente a leitura delimitada quando houver uma rota aprovada que a permita. Aceite: três arquivos realmente retornados, ficha e próxima ação corretas, nenhuma mutação nem leitura do mestre. Não repetir tentativas idênticas nem ampliar permissões como consequência implícita da instalação do hub.
