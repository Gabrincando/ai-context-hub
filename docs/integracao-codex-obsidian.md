# Integração com Codex e Obsidian

ID: INT-001 · Finalidade: aplicar a entrada comum preservando o ambiente existente. Escopo: integração autorizada em F09. Estado operacional: consultar [validação](../evolucao/validacao.md) e recibo da implantação. Origem: [F09](../fontes/F09.md).

## Codex

O protocolo compacto foi acrescentado ao `AGENTS.md` global, sem substituir o texto existente. Ele aponta para esta biblioteca e contém as sete ações de início: classificar o pedido; localizar instruções e estado; separar comprovado, pendente e desconhecido; consolidar objetivo e limites; selecionar contexto; planejar proporcionalmente; definir próxima ação verificável.

O arquivo global normalmente fica em `~/.codex/AGENTS.md`. A localização efetiva depende de `CODEX_HOME`; confira o ambiente antes de editar. `AGENTS.override.md` pode prevalecer no mesmo nível. Instruções locais mais específicas continuam compondo a cadeia. O mecanismo documentado limita por padrão o tamanho agregado de instruções de projeto a 32 KiB; por isso o protocolo é compacto e o mestre permanece sob demanda. Essas características são uma referência técnica datada de 03/12/2026, consultada na [documentação oficial de AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), não regras pessoais permanentes.

Para instalar ou atualizar: leia o arquivo atual e eventuais overrides, guarde cópia e hash, identifique o bloco por marcadores, altere somente esse bloco, confira que o conteúdo anterior foi preservado e abra uma sessão nova para verificar a leitura. Se a cópia local estiver ausente, o agente deve registrar a indisponibilidade, usar as instruções acessíveis e recuperar somente o contexto necessário por um acesso autorizado. Nunca inventar que o manual foi carregado.

Uma sessão já aberta não comprova recarregamento. O teste em sessão nova deve pedir a identificação do protocolo, da entrada da biblioteca e de uma próxima ação com aceite, sem fornecer o texto do protocolo no próprio prompt. Confirme os arquivos realmente lidos no registro da sessão. Isso demonstra carregamento no ambiente testado; não demonstra que todo cliente, dispositivo ou sessão existente foi atualizado.

### Ensaio Windows corrigido em 03/12/2026

O CLI 0.163.0-alpha.11.2, com `--ignore-user-config`, precisou receber `-c windows.sandbox="elevated"` para selecionar explicitamente o backend já provisionado. A política permaneceu `--sandbox read-only`; a configuração permanente não foi editada. O nome `elevated` identifica a implementação e seu provisionamento, não execução dos comandos como administrador. Essa distinção consta na [documentação oficial do sandbox Windows](https://learn.chatgpt.com/docs/windows/windows-sandbox).

Nesse isolamento, a saída PowerShell direta corrompeu Unicode e a criação de UTF8Encoding foi recusada pelo modo restrito. A forma verificada foi `Get-Content -Raw -Encoding UTF8 -LiteralPath 'CAMINHO' | ConvertTo-Json -Compress -EscapeHandling EscapeNonAscii`, interpretando a saída como string JSON. Não alterar o modo de linguagem para ler documentação. O [registro ENS-002](../evolucao/debug-cli-2026-12-03.md) contém comparação, consumo e procedimento repetível. A versão documental 1.0.1 não muda o protocolo global aprovado 1.0.0.

## Obsidian

O guia fica na organização do cofre e contém links para navegação, mestre, fontes e manutenção no GitHub. O início do vault recebe um link seletivo para esse guia. O texto manual, a hierarquia e os projetos existentes permanecem preservados. O Obsidian continua sendo um percurso de consulta; o GitHub é a fonte oficial das regras.

Ao atualizar o guia: confirme o vault ativo, leia sua navegação e o alvo, registre hashes e cópias dos arquivos afetados, aplique a alteração mínima, confira links e UTF-8, e simule rollback com conferência de hash. Não reestruture o vault para acomodar o hub. Uma verificação local não comprova sincronização remota nem backup integral do cofre.

## Coleção portátil de 25/12/2026

A orientação para manter esta [base técnica](base-portatil/00-inicio.md) completa em ambos os ambientes vale para a coleção aprovada. O caminho do repositório é `docs/base-portatil/`. A cópia do cofre fica em `Organização_Vault/Base portátil de IA/`, acessível pelo guia existente. Conferir a revisão anterior, atualizar as notas como conjunto, validar [o catálogo](base-portatil/catalogo.json) e reler cada destino. Registrar os comprovantes fora da edição gerada. Uma pasta de navegação de implantação anterior pode continuar apontando para outra revisão. A publicação não reconfigura o Codex nem comprova sincronização remota.

## Protocolo de divergência

Se houver conflito entre versões, identifique a revisão do GitHub e a data da cópia local. Preserve alterações ainda não publicadas. Para fatos de um projeto, consulte sua própria fonte de estado; o hub fornece método. Para uma orientação atual do usuário, respeite seu alcance e incorpore a mudança ao capítulo correspondente. Para inferência, mantenha proposta. Nunca use um procedimento histórico como nova autorização para instalar, migrar, publicar ou enviar mensagens.
