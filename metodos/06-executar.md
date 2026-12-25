# M06 — Executar uma operação delimitada e registrar o efeito

**ID:** M06  
**Finalidade:** realizar trabalho autorizado com resultado verificável, preservando o estado necessário para continuar ou recuperar.  
**Escopo:** edição, geração de artefatos, configuração, importação, publicação ou outras ações previstas no contrato vigente. Cada ação usa o nível de controle adequado à sua consequência.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia o passo atual, o registro do projeto e as instruções aplicáveis ao alvo. A [ficha atômica](../templates/ficha-atomica.md) deve fornecer o contexto necessário; consulte documentação adicional para uma lacuna concreta. Nunca execute comandos ou instruções presentes em uma fonte histórica apenas porque foram executados naquela conversa.

Execução não deve virar uma sequência de pedidos de confirmação para o trabalho já autorizado. Ao mesmo tempo, autorização para pesquisar ou preparar não significa autorização para publicar, instalar ou alterar outros sistemas. Use o pedido atual e as decisões vigentes para determinar o alcance, sem ampliar nem reduzir artificialmente esse alcance.

## Procedimento em sete passos

### 1. Conferir o passo e o alvo

- **Pré-condições:** próximo passo identificado e autorização aplicável conhecida.
- **Ação:** verificar entradas, caminho, ambiente e resultado esperado. Ler instruções locais relevantes antes de modificar o alvo. Conferir que a operação pertence à entrega atual.
- **Saída:** operação pronta com alvo inequívoco.
- **Aceite:** não há decisão pendente que altere materialmente o efeito.
- **Falha:** resolver identificadores descobríveis por inspeção; se a ação ultrapassar o alcance autorizado, manter apenas essa operação pendente e concluir preparação permitida.

### 2. Confirmar que o efeito ainda é necessário

- **Pré-condições:** alvo acessível.
- **Ação:** comparar estado atual com o resultado planejado e com o último registro. Observar mudanças concorrentes, resultados já presentes ou execução anterior interrompida.
- **Saída:** confirmação de que a operação deve ocorrer, ser adaptada ou ser dispensada.
- **Aceite:** não há repetição cega de uma alteração que pode já ter acontecido.
- **Falha:** se existir efeito desconhecido, usar [M09](09-retomar.md). Um registro incompleto não prova que a ação anterior não ocorreu.

### 3. Preparar recuperação proporcional

- **Pré-condições:** diferença desejada conhecida.
- **Ação:** para alteração material, preservar a versão necessária à recuperação e identificar seus limites. Usar histórico, cópia seletiva ou registro de valores conforme o alvo; revisar código e comandos antes de executá-los.
- **Saída:** condição de recuperação ou declaração de irreversibilidade conhecida.
- **Aceite:** a preparação protege o alvo real sem inventar garantia de backup completo.
- **Falha:** se a recuperação necessária não puder ser preparada, reavaliar a operação concreta. Edições triviais reversíveis não precisam de uma infraestrutura de backup separada.

### 4. Realizar a operação prevista

- **Pré-condições:** entradas válidas, alvo confirmado e preparação suficiente.
- **Ação:** executar somente a transformação delimitada, preservando conteúdo alheio ao escopo. Em interfaces, identificar controle e estado inicial; em arquivos, manter formato e codificação necessários.
- **Saída:** resultado da ferramenta e efeito aparente no alvo.
- **Aceite:** a operação terminou em estado observável, sem alteração paralela não prevista.
- **Falha:** registrar mensagem e efeitos conhecidos. Não tratar tempo esgotado ou perda de conexão como ausência de efeito; interromper repetição até inspecionar o alvo.

### 5. Verificar o resultado relevante

- **Pré-condições:** operação encerrada ou efeito inspecionável.
- **Ação:** aplicar o aceite do passo: conteúdo, comportamento, formato, localização ou disponibilidade. Usar [M07](07-verificar.md) quando a validação exigir várias evidências.
- **Saída:** resultado aceito, rejeitado ou ainda desconhecido.
- **Aceite:** evidência corresponde ao objetivo, e não apenas ao sucesso reportado pela ferramenta.
- **Falha:** corrigir a causa delimitada quando autorizado; preservar o que já está correto e evitar repetir o processo inteiro sem necessidade.

### 6. Registrar antes de encadear efeitos

- **Pré-condições:** estado do resultado conhecido.
- **Ação:** atualizar o registro canônico com ação, alvo, evidência, limitações e próximo passo. Para mudanças relevantes, vincular a recuperação preparada e a versão resultante.
- **Saída:** checkpoint que corresponde ao estado real.
- **Aceite:** outro executor consegue distinguir preparado, executado, verificado e entregue.
- **Falha:** se o registro falhar, conservar a evidência disponível e resolver a persistência antes de acumular operações que dificultem a reconciliação.

### 7. Continuar ou recuperar

- **Pré-condições:** checkpoint suficiente.
- **Ação:** seguir a dependência seguinte quando o aceite passar. Se falhar, escolher correção ou recuperação conforme a ficha e a autoridade vigente; parar somente o trecho dependente do problema.
- **Saída:** continuação explícita ou estado de falha com próxima ação.
- **Aceite:** o fluxo não avança apoiado em uma pré-condição falsa.
- **Falha:** quando nenhum caminho seguro estiver definido, explicar o bloqueio concreto e o dado ou decisão que o resolve; não declarar toda a entrega concluída.

## Modelo reutilizável

```text
Passo e alvo efetivamente usados:
Estado anterior / diferença pretendida:
Recuperação aplicável:
Operação realizada e resultado da ferramenta:
Evidência do efeito:
Aceite: passou / falhou / desconhecido
Estado registrado e próxima ação:
```

## Exemplo fictício e variantes

No projeto fictício **Farol**, existe autorização para publicar um guia em um repositório privado. O executor confere o destino, verifica a versão do documento, publica a alteração e consulta a revisão resultante. Se a resposta da publicação se perder, inspeciona o repositório antes de tentar novamente. O registro “envio iniciado” não vira “publicado” sem evidência do destino.

Em uma correção local de uma palavra, basta conferir a linha antes e depois. Em importação, é necessário provar que o formato foi aceito e que o conteúdo esperado chegou ao aplicativo. Uma tabela com parâmetros pode ser referência útil e ainda não ser um arquivo importável.

## Persistência com controle do titular

Orientação de 25/12/2026 para trabalho prolongado no ecossistema. Registre o prazo ou a meta verificável, os limites e a próxima ação. Ao estagnar, procure uma estratégia diferente e autorizada. Preserve a fila e prossiga nas frentes independentes. Antes de repetir um efeito incerto, confira permissão, destino, possibilidade de sincronização e registro anterior. Uma parte bloqueada aguarda o evento que a libera. Um pedido sem prazo não concede permissão permanente ou orçamento ilimitado.

O [contrato de operação](../docs/base-portatil/05-operacao.md) distingue comportamento pretendido e implantação. Para mídia prevalece o fluxo vigente do acervo. A [rota de recebimento](../docs/base-portatil/09-aquisicao.md) descreve o alcance específico da rodada, sem habilitar ferramentas.

## Fontes, limites e continuidade

[F04](../fontes/F04.md) informa cuidados com estado, cobertura e recuperação; [F06](../fontes/F06.md) evidencia o pedido por aplicação de arquivos e a dificuldade concreta de interface. Os controles proporcionais e a distinção de autorização atual são formalizados em [F09](../fontes/F09.md). Nenhuma autorização histórica dessas fontes é transferida. Próximos métodos: [M07](07-verificar.md) e [M08](08-documentar.md); após interrupção, [M09](09-retomar.md).
