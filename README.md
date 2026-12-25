# ai-context-hub

ID: HUB-001

Biblioteca privada do método de pesquisa, organização e execução de Gabrincando. A finalidade é permitir que uma pessoa ou agente entenda o trabalho, encontre as fontes certas e execute a próxima ação com precisão, inclusive usando um modelo menor.

**Comece por [navegação](docs/navigation.md), [cartão de retomada](RETOMADA.md) e [início comum](nucleo/inicio.md).** Para leitura extensa, use o [mestre completo](PLANO-MESTRE.md). Os capítulos são a fonte editável; o mestre é uma edição gerada.

**[Base portátil de IA](docs/base-portatil/00-inicio.md)** · Consulta por evidência, projetos paralelos, retomada, referências técnicas, recuperação do índice e requisitos para mudar de ambiente. O conjunto de 25/12/2026 tem uma entrada curta e 20 notas de apoio.

## Quando usar

- Um projeto começa: definir objetivo, critérios e estado antes de selecionar um procedimento.
- Uma pesquisa continua: recuperar fontes, condições e critérios sem reconstruir tudo a partir de lembranças.
- Uma tarefa troca de executor: entregar cartão, ficha ativa e referências necessárias.
- Uma conclusão muda: preservar a decisão anterior e explicar a evidência ou prioridade nova.
- Um resultado precisa ser aplicado: distinguir documento de consulta, arquivo editável, artefato importável e ação executável.

## Como pedir contexto

> Consulte `Gabrincando/ai-context-hub`, começando por `docs/navigation.md`. Aplique o início comum ao projeto informado. Leia apenas a ficha, o módulo e as fontes necessários. Informe a versão consultada, a próxima ação e o critério de aceite. Se faltar acesso, declare a lacuna.

O [guia de integração](docs/integracao-codex-obsidian.md) descreve o padrão global e seu comportamento quando o GitHub estiver indisponível. O [perfil funcional](perfil/perfil-funcional.md) reúne preferências com escopo; ele não substitui o pedido atual.

## O que esta edição contém

Doze fichas de fonte; matriz de evidências; dez procedimentos operacionais; seis módulos por domínio; modelos; exemplos fictícios preenchidos; critérios de aceitação; validação de links e geração determinística do mestre. Consulte a [cobertura](fontes/README.md) para saber o que foi lido e o que permanece parcial.

A auditoria de origem percorreu 14 páginas e 49 turnos retornados de 12 chats únicos. Esse é um retrato da revisão, não um contador permanente. Mensagens posteriores pertencem à evolução. Os anexos e resultados antigos de ferramentas não foram integralmente reabertos. Relato histórico de teste não é medição refeita nesta edição.

## Manter a biblioteca

Requer Python 3.10 ou posterior, somente biblioteca padrão. Os comandos são executados na raiz deste repositório, depois de revisar os scripts:

```powershell
python scripts/hub.py build
python scripts/hub.py check
python -m unittest discover -s tests
```

O modo `build` escreve apenas `PLANO-MESTRE.md`. `check` não altera capítulos. Consulte [manutenção e recuperação](evolucao/manutencao.md) antes de publicar ou gerar um pacote.

## Fonte oficial e limites

Fonte oficial após publicação: [Gabrincando/ai-context-hub](https://github.com/Gabrincando/ai-context-hub). Idioma editorial: português. Versão documental vigente **1.2.0**, de **25/12/2026**, sucessora da edição 1.1.0. A correção do ensaio de leitura está no [diagnóstico do CLI](evolucao/debug-cli-2026-12-03.md).

As adaptações funcionais foram selecionadas para este repositório; detalhes pessoais sensíveis permanecem nas fontes. A publicação do método não torna disponíveis anexos privados nem concede permissões a outros projetos. Os cadastros de [ecossistema](projetos/ecossistema-ia.md) e [Shopify](projetos/shopify.md) apontam para suas fontes de estado, sem duplicá-las.
