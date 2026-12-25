# Cartão de retomada

ID: EST-001

Finalidade: orientar manutenção e retomada do hub em uma leitura curta.

## Estado atual

- Edição documental 1.2.0, de 25/12/2026. [Base portátil de IA](docs/base-portatil/00-inicio.md) e [decisões justificadas](docs/base-portatil/17-revisoes.md).
- Mudança posterior à primeira publicação do dia · [conferência de livros por origem](docs/base-portatil/09-aquisicao.md) e [ensaio de revisão ausente entre os resultados](docs/base-portatil/07-portabilidade.md). Aplique a decisão vigente e preserve as anteriores como histórico.
- Próximo uso previsto pelo titular — abrir [os requisitos do diagrama](docs/base-portatil/10-diagrama.md) e selecionar as vistas e testes do sistema em planejamento próprio. A instalação de componentes e as permissões continuam separadas.
- Ao retomar a manutenção, verificar revisão e comprovantes por destino. A entrada local de uma implantação anterior pode estar defasada. O estado de mídia pertence ao acervo.

## Estado anterior de 03/12/2026

- Versão documental: 1.0.1, biblioteca validada; correção do ensaio CLI registrada. A revisão remota exata está no recibo externo da publicação.
- Origem: plano aprovado pelo usuário em 03/12/2026; [F09](fontes/F09.md).
- Concluído: conteúdo operacional, 20 testes, avaliação AC01–AC10, publicação privada de 69 arquivos e restauração do primeiro marco.
- Primeira revisão publicada e conferida: `597a3677446810b5fcfc9355de0922aeaf6c0215`.
- Integrações locais aplicadas e verificadas em 03/12/2026: protocolo global, guia Obsidian e links seletivos; rollback simulado com hashes.
- Carregamento global comprovado em duas sessões novas: marcador, versão, caminho e sete passos.
- Pendência anterior encerrada: o CLI leu os três documentos em sandbox `read-only`, com seleção explícita do backend Windows já provisionado e transporte JSON que preserva Unicode. Conteúdo comparado integralmente, com normalização de quebras de linha e remoção de novas linhas finais; zero caracteres corrompidos. Ver [diagnóstico e aceite](evolucao/debug-cli-2026-12-03.md).
- Lacunas históricas continuam em [fontes e cobertura](fontes/README.md).

## Ficha encerrada — HUB-DIAGNOSTICAR-LEITURA-CLI

**Resultado obtido:** rota de leitura delimitada validada em sessão nova, preservando o sandbox. O teste encontrou este identificador antes de seu encerramento; o histórico permanece no [ensaio original](evolucao/ensaio-codex-2026-12-03.md).

1. Falha reproduzida; log confirmou zero arquivos de regras carregados.
2. Seleção processual `windows.sandbox="elevated"`, já usada na configuração persistente e provisionada, permitiu as leituras mantendo `read-only`.
3. O transporte direto corrompeu acentos. A representação JSON com escapes Unicode preservou o conteúdo sem alterar modo de linguagem.
4. Três comandos retornaram com código zero; texto e hashes foram conferidos. Ficha, próximo passo e aceite foram interpretados corretamente. A configuração persistente e o protocolo global não foram editados nesta correção.

**Aceite atendido em 03/12/2026:** três arquivos retornados com fidelidade textual e ficha, próxima ação e teste identificados, sem leitura do mestre ou operações dos projetos. Os registros distinguem tentativas recusadas de leitura aceita.

**Se interromper:** conferir arquivos, saídas e estado remoto antes de repetir publicação ou alterações locais. Não assumir que ausência de recibo significa ausência de efeito.

## Estado de manutenção — HUB-MANUTENCAO-SOB-DEMANDA

Nenhuma correção do teste de leitura permanece aberta. Quando chegar nova orientação, evidência ou correção, seguir [manutenção](evolucao/manutencao.md): identificar o capítulo afetado, registrar origem e alcance, alterar a referência canônica, gerar mestre e conferir antes de publicar. Aceite da próxima mudança: conteúdo operacional rastreável, `check` aprovado e evidência da publicação correspondente. Não criar atualizações sem fato novo. GitHub continua canônico; recibos e pacotes identificam a revisão exata sem inserir o hash de um commit dentro dele mesmo.
