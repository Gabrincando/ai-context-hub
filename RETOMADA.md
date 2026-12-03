# Cartão de retomada

ID: EST-001

Finalidade: orientar manutenção e retomada do hub em uma leitura curta.

## Estado atual

- Versão documental: 1.0.0, biblioteca publicada e integrações aplicadas.
- Origem: plano aprovado pelo usuário em 03/12/2026; [F09](fontes/F09.md).
- Concluído: conteúdo operacional, 20 testes, avaliação AC01–AC10, publicação privada de 69 arquivos e restauração do primeiro marco.
- Primeira revisão publicada e conferida: `597a3677446810b5fcfc9355de0922aeaf6c0215`.
- Integrações locais aplicadas e verificadas em 03/12/2026: protocolo global, guia Obsidian e links seletivos; rollback simulado com hashes.
- Carregamento global comprovado em duas sessões novas: marcador, versão, caminho e sete passos.
- Pendência: o CLI isolado recusou a leitura dos três documentos com `blocked by policy`. O acesso documental nesse isolamento não foi comprovado.
- Lacunas históricas continuam em [fontes e cobertura](fontes/README.md).

## Ficha ativa — HUB-DIAGNOSTICAR-LEITURA-CLI

**Resultado:** identificar uma rota autorizada para a leitura delimitada no CLI isolado, preservando as restrições do ambiente.

1. Ler o [ensaio datado](evolucao/ensaio-codex-2026-12-03.md) e o resultado de política já registrado. Não repetir tentativas idênticas.
2. Identificar a regra ou limitação por diagnóstico autorizado. Os logs atuais informam apenas `blocked by policy`.
3. Quando uma rota aprovada permitir, ler somente navegação, início comum e este cartão em sessão nova; solicitar ficha, próxima ação e aceite.
4. Registrar evidência em [validação](evolucao/validacao.md). Alteração de segurança ou ampliação de permissões exige decisão própria; não faz parte da publicação da biblioteca.

**Aceite:** conteúdo dos três arquivos retornado e ficha, próxima ação e teste identificados, sem ler o mestre ou executar operações dos projetos. O carregamento do protocolo já foi comprovado; essa pendência é de leitura documental.

**Se interromper:** conferir arquivos, saídas e estado remoto antes de repetir publicação ou alterações locais. Não assumir que ausência de recibo significa ausência de efeito.

## Próxima ação após aceite

Encerrar esta pendência e seguir [manutenção](evolucao/manutencao.md) quando houver nova orientação, evidência ou correção. GitHub continua canônico; recibos e pacotes identificam a revisão exata sem inserir o hash de um commit dentro dele mesmo.
