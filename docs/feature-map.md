# Mapa de capacidades

ID: MAP-001 · Finalidade: localizar comportamento e teste. Escopo da edição 1.2.1. A execução fica registrada separadamente das propostas. Origem: [F09](../fontes/F09.md).

| Necessidade | Entrada canônica | Evidência de origem | Verificação |
|---|---|---|---|
| Começar projeto | [M01](../metodos/01-iniciar.md) | F01, F02, F09 | AC01 |
| Investigar | [M02](../metodos/02-pesquisar.md) | F03, F05, F10 | AC04, AC08 |
| Comparar | [M03](../metodos/03-comparar.md) | F03, F06, F08, F11 | AC03, AC04 |
| Escolher e revisar | [M04](../metodos/04-decidir.md) | F05, F09 | AC03 |
| Dividir trabalho | [M05](../metodos/05-decompor.md) | F01, F02, F12 | AC02, AC09 |
| Aplicar uma mudança | [M06](../metodos/06-executar.md) | F01, F04, F06 | AC05, AC06 |
| Verificar | [M07](../metodos/07-verificar.md) | F03, F04, F09 | AC08, AC10 |
| Consolidar | [M08](../metodos/08-documentar.md) | F01, F02, F12 | AC05 |
| Retomar | [M09](../metodos/09-retomar.md) | F01, F02, F04 | AC02, AC06 |
| Entregar e encerrar | [M10](../metodos/10-encerrar.md) | F02, F06, F09 | AC05, AC08 |
| Adaptar execução | [Perfil funcional](../perfil/perfil-funcional.md) | F05, F07, F12 | AC07 |
| Reunir mestre e recuperar | [Manutenção](../evolucao/manutencao.md) | F01, F04, F09 | testes Python, AC10 |
| Ler contexto em sessão CLI isolada no Windows | [Integração](integracao-codex-obsidian.md) | F09 e continuidade de 03/12/2026 | [Diagnóstico ENS-002](../evolucao/debug-cli-2026-12-03.md), três saídas comparadas |
| Localizar prova e reconhecer uma lacuna | [M02](../metodos/02-pesquisar.md) e [verificação](base-portatil/04-verificacao.md) | BPI-017/D02 e D03 | [Duas séries](base-portatil/19-novas-perguntas.md) e [contraprova](base-portatil/15-contraprova.md) |
| Organizar mensagens novas sem perder a tarefa | [M05](../metodos/05-decompor.md) e [projetos](base-portatil/06-projetos.md) | BPI-017/D05 | [Pausas e fila](base-portatil/18-concorrencia.md) |
| Retomar trabalho por prazo ou meta | [M06](../metodos/06-executar.md) e [operação](base-portatil/05-operacao.md) | BPI-017/D04 e D06 | [Efeito e recibo](base-portatil/16-refutacao.md) |
| Resolver uma decisão substituída | [Busca](base-portatil/03-busca.md) e [revisões](base-portatil/17-revisoes.md) | BPI-017/D08 | [Sete versões e uma resposta antiga no topo](base-portatil/07-portabilidade.md) |
| Conferir a obra segundo a origem real | [Seleção e recebimento](base-portatil/09-aquisicao.md) | BPI-017/D06 | Três cenários de origem, inclusive procedência incerta |
| Conservar o valor negado e retomar sem repetir | [Decisões e evidência](base-portatil/17-revisoes.md) | BPI-017/D02, D04 e D08 | [Trecho, condição, dois processos e bloqueios](base-portatil/18-concorrencia.md) |
| Recriar a consulta offline | [Portabilidade](base-portatil/07-portabilidade.md) | BPI-017/D01 | [Inventário e busca](base-portatil/20-consulta.md) |

Os prompts e rubricas estão em [aceitação](../exemplos/07-aceitacao.md); resultados efetivamente obtidos ficam em [validação](../evolucao/validacao.md). Um vínculo nesta tabela expressa cobertura planejada, não aprovação automática do teste.
