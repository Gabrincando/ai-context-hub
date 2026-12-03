# Manutenção, marcos e reconstrução

ID: EVO-004 · Finalidade: manter a biblioteca consistente e recuperável. Escopo: revisão do método e suas integrações. Estado: procedimento aprovado no plano F09. Origens: [F01](../fontes/F01.md), [F04](../fontes/F04.md), [F09](../fontes/F09.md).

## Receber uma nova orientação

1. Identifique a mensagem ou decisão e seu alvo. Registre se é orientação explícita, prática adotada em um projeto, observação, inferência ou proposta.
2. Consulte a [matriz](../fontes/matriz.md) e o capítulo pertinente. Se já existir regra equivalente, amplie sua evidência e alcance justificado, em vez de criar uma lista concorrente.
3. Edite o capítulo canônico. Uma orientação explícita pode ser incorporada ao alcance autorizado. Uma inferência fica em [propostas](propostas.md) até confirmação. Uma mudança de preferência registra o que substituiu e por quê.
4. Corrija os exemplos e testes afetados. Acrescente a mudança ao [histórico](../CHANGELOG.md) e atualize o cartão quando houver trabalho pendente.
5. Revise o código antes de executá-lo quando tiver mudado. Na raiz do repositório, use os comandos abaixo. `python` deve resolver para uma instalação Python 3.10 ou superior; confirme com `python --version`.

```powershell
python scripts/hub.py build
python scripts/hub.py check
python -m unittest discover -s tests -v
```

**Aceite:** `check` retorna `ok: true`, testes passam e as mudanças preservam origem e alcance. Se falhar, leia a mensagem e corrija o capítulo ou script correspondente; não edite o mestre para esconder divergência. Repita somente o controle afetado, além de gerar novamente o mestre quando um capítulo incluído mudar.

## Publicar uma revisão

Confira nome e visibilidade privada do repositório e leia o estado remoto atual. Publique os arquivos validados em um commit. Evite forçar referências: se o remoto avançou, reconcilie as alterações. Compare o inventário e hashes de blobs do commit com os bytes locais. O hash Git de um arquivo inclui cabeçalho `blob`, tamanho e bytes; não o confunda com o SHA-256 do manifesto do pacote.

Guarde em recibo externo ao commit: revisão completa de 40 caracteres, árvore Git, data, visibilidade e comparação de todos os arquivos. Esse recibo evita tentar incluir o hash de um commit dentro dele mesmo. Nomes de ramos e permissões devem ser observados no repositório, não pressupostos. Não publicar backups locais do Obsidian ou de instruções preexistentes.

## Criar e conferir um marco

Depois de conferir a igualdade local/remota, substitua os dois parâmetros abaixo. `REVISAO_CONFIRMADA` vem do commit verificado. O destino deve ficar fora da raiz do repositório. Use um nome novo por marco.

```powershell
python scripts/hub.py pack --output ../ai-context-hub-REVISAO.zip --revision REVISAO_CONFIRMADA
python scripts/hub.py restore --package ../ai-context-hub-REVISAO.zip --destination ../restauracao-REVISAO
```

Guarde o SHA-256 retornado para o ZIP, o manifesto interno e a saída de restauração. Rode `check` na cópia restaurada para verificar a edição e a navegação. Compare seu inventário com o manifesto e o recibo remoto. Só então registre o controle mecânico de recuperação como aprovado. Ele complementa AC10, cujo cenário comportamental avalia a preservação de uma edição posterior; um teste não substitui o outro. Um pacote local verificado não prova que há uma cópia em outro dispositivo; mantenha o pacote onde sua política de backup já se aplica.

O restaurador não substitui arquivos existentes. Se houve interrupção durante a escrita, examine a pasta parcial. Preserve-a como evidência e repita em outra pasta vazia; não apague automaticamente uma pasta calculada. Se um hash divergir, interrompa a recuperação e procure o pacote correto antes de aplicar qualquer conteúdo ao ambiente ativo.

## Recuperar a biblioteca e integrações

Para consultar a biblioteca sem GitHub, restaure o pacote e abra `docs/navigation.md`. Para retomar edição com histórico, clone o repositório privado com seu mecanismo normal de autenticação e confira a revisão correspondente ao marco. O ZIP contém arquivos e manifesto; não contém credenciais nem todo o histórico Git.

Para desfazer o protocolo global ou guia Obsidian, use as cópias seletivas da implantação. Compare o hash atual de cada alvo com o hash posterior à implantação. Se houver edição posterior, pare e reconcilie manualmente. Se coincidir, restaure somente o conteúdo anterior daquele arquivo; para arquivo criado, remova somente esse alvo confirmado. Simule a operação antes de aplicá-la. Confira hashes, links e codificação depois.

## Versionamento e custo

Use versão documental nova quando a revisão mudar o comportamento descrito. Uma correção editorial pode avançar a versão de correção; alteração incompatível de contrato precisa de uma versão principal e nota de migração. Isso é uma convenção desta biblioteca, não uma preferência inferida do usuário.

Por tarefa aceita, registre quando disponível: resultado, tentativas, correções, tempo, tokens/custo, modelo e motivo de escalonamento. Não estime consumo ausente como medido. Validação determinística resolve igualdade, hashes, links e regras formais. Um executor menor pode receber cartão, ficha e fontes exigidas quando entradas e aceite estiverem resolvidos. Encaminhe uma ambiguidade específica quando exigir síntese ampla; registre qual decisão precisa do agente mais capaz. A biblioteca não comprova desempenho de nenhum modelo menor sem teste real.
