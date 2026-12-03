# Cartão de retomada

ID: EST-001

Finalidade: orientar manutenção e retomada do hub em uma leitura curta.

## Estado atual

- Versão documental: 1.0.0, em preparação.
- Origem: plano aprovado pelo usuário em 03/12/2026; [F09](fontes/F09.md).
- Concluído nesta etapa: arquitetura editorial e divisão de autoria.
- Em andamento: capítulos, fontes, exemplos e ferramentas.
- Ainda não comprovado: validação integral, publicação, ativação global e guia no Obsidian.

## Ficha ativa — HUB-VALIDAR

**Resultado:** biblioteca consistente, verificável e pronta para publicação.

1. Ler [navegação](docs/navigation.md) e [manutenção](evolucao/manutencao.md).
2. Revisar scripts; executar `python scripts/hub.py build`, `python scripts/hub.py check` e `python -m unittest discover -s tests` na raiz.
3. Resolver os erros apontados, repetir somente os controles afetados e manter o mestre atualizado.
4. Aplicar os cenários de [aceitação](exemplos/07-aceitacao.md), registrando evidências reais em `evolucao/validacao.md`.

**Aceite:** zero links locais inválidos, fonte/ID rastreáveis, mestre igual à geração, testes aprovados e próximo passo encontrado por agente independente.

**Se interromper:** conferir arquivos, saídas e estado remoto antes de repetir publicação ou alterações locais. Não assumir que ausência de recibo significa ausência de efeito.

## Próxima ação após aceite

Publicar a revisão privada; comparar os arquivos remotos com os locais; gerar e restaurar o pacote; ativar integração global e guia Obsidian com cópias seletivas. Atualizar este cartão com evidência e próxima ação efetiva.
