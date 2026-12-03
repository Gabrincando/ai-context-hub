# M09 — Retomar reconciliando registro e estado real

**ID:** M09  
**Finalidade:** continuar trabalho interrompido ou transferido sem repetir efeitos desconhecidos e sem reconstruir desnecessariamente todo o histórico.  
**Escopo:** nova sessão, troca de executor, interrupção, falha de ferramenta, resultado perdido ou retomada após mudança de contexto.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia [RETOMADA](../RETOMADA.md), o estado canônico do projeto, a última decisão pertinente e a ficha do passo interrompido. Consulte evidências e fontes adicionais somente para resolver inconsistência concreta. Se não houver registro, faça uma inspeção delimitada do alvo e do último pedido conhecido antes de formular uma nova sequência.

Um checkpoint é uma afirmação sobre o estado em determinado momento. Ele não substitui a inspeção quando uma operação pode ter ocorrido depois do registro, quando outra pessoa alterou o alvo ou quando o retorno da ferramenta se perdeu. “Interrompido” não significa “não executado”; “arquivo existente” não significa “arquivo correto”.

## Procedimento em sete passos

### 1. Recuperar objetivo e autorização vigentes

- **Pré-condições:** pedido atual e último registro disponíveis.
- **Ação:** identificar objetivo, critérios, limites e eventuais correções do usuário. Distinguir retomada do mesmo trabalho de novo objetivo incompatível; preservar autorização atual já concedida dentro de seu alcance.
- **Saída:** contrato vigente para a continuação.
- **Aceite:** a próxima ação atende ao pedido atual, sem reativar instruções ou permissões históricas fora do escopo.
- **Falha:** se o usuário mudou o objetivo, conservar resultados úteis e revisar apenas o trecho afetado antes de continuar.

### 2. Localizar a última operação relevante

- **Pré-condições:** contrato vigente identificado.
- **Ação:** ler passo, horário ou sequência, resultado da ferramenta e evidência registrada. Procurar especialmente o intervalo entre uma ação iniciada e a confirmação de seu efeito.
- **Saída:** operação concluída, falha conhecida ou operação de resultado desconhecido.
- **Aceite:** o diagnóstico aponta uma ação concreta e seu alvo, sem depender de resumo vago como “estava quase pronto”.
- **Falha:** quando faltar registro, inspecionar os alvos conhecidos; não executar novamente apenas para descobrir se a tentativa anterior funcionou.

### 3. Inspecionar o estado real

- **Pré-condições:** alvos da operação identificados.
- **Ação:** verificar arquivos, revisões, processos ou destino externo conforme o efeito possível. Preferir consulta sem mutação. Identificar alterações concorrentes e diferenças em relação à versão esperada.
- **Saída:** evidência atual do que existe e do que ocorreu.
- **Aceite:** a inspeção distingue efeito ausente, efeito presente, efeito parcial e estado ainda desconhecido.
- **Falha:** se o destino estiver inacessível, manter a incerteza explícita e suspender repetição com efeito material. Avançar apenas trabalho independente permitido.

### 4. Revalidar dependências que podem ter mudado

- **Pré-condições:** estado real compreendido no nível disponível.
- **Ação:** conferir versões, disponibilidade, critérios, recursos ou fontes voláteis que sustentam o próximo passo. Reutilizar fatos estáveis e decisões ainda válidas sem pesquisa redundante.
- **Saída:** dependências confirmadas e diferenças relevantes.
- **Aceite:** a operação seguinte não usa um parâmetro vencido ou uma prioridade substituída.
- **Falha:** se a mudança alterar a escolha, voltar a M03 ou M04 apenas para essa decisão; não descartar automaticamente todo o trabalho anterior.

### 5. Reconciliar o registro canônico

- **Pré-condições:** evidências suficientes para classificar o estado.
- **Ação:** corrigir o checkpoint para refletir preparado, executado, verificado, parcial, falho ou desconhecido. Preservar evidência da correção e indicar resultados válidos que serão reutilizados.
- **Saída:** registro coerente com a inspeção atual.
- **Aceite:** nenhum passo aparece concluído apenas por constar em um plano, nem pendente quando a execução já foi confirmada.
- **Falha:** em conflito entre cópias, identificar fonte e revisão corretas antes de sobrepor conteúdo; não escolher cegamente pelo nome ou data do arquivo.

### 6. Definir a menor continuação necessária

- **Pré-condições:** estado reconciliado e dependências atuais.
- **Ação:** escolher entre verificar efeito existente, completar parte ausente, corrigir, recuperar ou executar passo ainda não iniciado. Revisar comandos e parâmetros antes do uso.
- **Saída:** uma próxima ação delimitada com aceite.
- **Aceite:** a ação não repete comando de efeito desconhecido e não refaz material válido sem justificativa.
- **Falha:** se não houver continuação definida, registrar exatamente qual informação ou decisão falta; não transformar incerteza em sucesso nem inventar um caminho de recuperação.

### 7. Continuar e deixar novo checkpoint

- **Pré-condições:** próxima ação pronta dentro da autorização vigente.
- **Ação:** executar pelo M06, verificar o resultado e atualizar o registro antes de encadear novas mudanças. Comunicar brevemente o que foi confirmado e o que permanece pendente.
- **Saída:** trabalho retomado com rastro suficiente para outra continuidade.
- **Aceite:** um novo executor encontra objetivo, estado real e próximo passo sem precisar repetir a reconciliação inteira.
- **Falha:** se ocorrer nova interrupção, conservar a última evidência e marcar o intervalo de incerteza; nunca avançar o estado por suposição.

## Modelo reutilizável

```text
Objetivo e critérios vigentes:
Último checkpoint / operação iniciada:
Alvo e efeito possível:
Evidência atual:
Estado reconciliado:
Mudanças de condição desde o registro:
Resultados reutilizados / pendências:
Próxima ação, aceite e recuperação aplicável:
```

## Exemplo fictício e variantes

No projeto fictício **Farol**, a publicação de um manual perdeu conexão antes de retornar confirmação. Ao retomar, o executor consulta o destino e encontra a revisão com o conteúdo esperado. Marca a publicação como executada, verifica os links e segue para a entrega. Não envia novamente a mesma alteração para produzir uma segunda revisão desnecessária.

Em outro cenário, o PDF existe, mas contém a versão anterior do manual. O estado correto é exportação desatualizada; basta regenerar e conferir o formato. Se o destino remoto não puder ser consultado, a publicação permanece com resultado desconhecido, enquanto a revisão local independente pode continuar. Essa distinção evita que uma falha de observação vire duplicação de efeito.

## Fontes, limites e continuidade

[F01](../fontes/F01.md) e [F02](../fontes/F02.md) informam continuidade para execução; [F04](../fontes/F04.md), cobertura e estado de recuperação; [F12](../fontes/F12.md), retomada e microtarefas. A regra transversal de reconciliar efeitos desconhecidos é formalizada em [F09](../fontes/F09.md). Não se presume que todos os projetos históricos adotaram integralmente esta ficha. Próximo método: [M06](06-executar.md); se tudo já estiver verificado, [M10](10-encerrar.md).
