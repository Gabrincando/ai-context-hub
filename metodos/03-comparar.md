# M03 — Comparar alternativas nas mesmas condições

**ID:** M03  
**Finalidade:** tornar alternativas compreensíveis e comparáveis pelos critérios que mudam a escolha do usuário.  
**Escopo:** produtos, ferramentas, procedimentos, formatos e propostas. Comparação não significa adoção, compra ou autorização de implementação.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia o objetivo, as alternativas solicitadas, as restrições atuais e a [ficha de comparação](../templates/comparacao.md). Use a pesquisa existente para preencher informações; volte a [M02](02-pesquisar.md) somente nas lacunas que afetam a escolha. Não releia a biblioteca inteira para comparar dois formatos já conhecidos.

Uma comparação útil explica diferenças relevantes, condições e contrapartidas. A quantidade de linhas da tabela não indica qualidade. Se apenas três critérios distinguem as opções, concentre-se neles. Separe critérios eliminatórios de preferências graduais; não transforme uma preferência leve em exclusão automática nem um requisito obrigatório em mais um ponto na soma.

## Procedimento em seis passos

### 1. Fixar a situação de uso

- **Pré-condições:** pedido de comparação e alternativas identificáveis.
- **Ação:** registrar tarefa, destinatário, condições reais e restrições. Confirmar o objeto exato de cada alternativa, incluindo versão ou configuração quando relevante.
- **Saída:** cenário comum de comparação e lista identificada de opções.
- **Aceite:** ambas as alternativas respondem à mesma necessidade; diferenças de categoria aparecem explicitamente.
- **Falha:** se um nome ou link não identificar o item, resolver a identidade antes de atribuir especificações. Não substituir silenciosamente por modelo semelhante.

### 2. Definir critérios antes da conclusão

- **Pré-condições:** cenário de uso claro.
- **Ação:** listar requisitos mínimos, preferências e custos de adoção. Usar pesos numéricos somente se ajudarem uma escolha real e tiverem significado acordado; frequentemente a ordem de prioridade basta.
- **Saída:** critérios estáveis, com significado e condição de avaliação.
- **Aceite:** a conclusão poderia ser explicada usando esses critérios, sem inventar uma vantagem depois de escolher a opção favorita.
- **Falha:** se o usuário alterar prioridades, versionar a comparação e recalcular a conclusão afetada; não apresentar o resultado antigo como atual.

### 3. Preencher a evidência comparável

- **Pré-condições:** critérios definidos e fontes acessíveis.
- **Ação:** coletar somente informação necessária, registrando origem, data e condição. Separar anúncio, documentação, teste independente, experiência pessoal e observação local.
- **Saída:** matriz de alternativas por critério com referências.
- **Aceite:** cada célula tem valor sustentado ou indicação de desconhecido; ausência não vira zero nem defeito comprovado.
- **Falha:** se não existir teste em condições comuns, preservar a limitação e evitar afirmar superioridade medida. Uma alegação de catálogo não substitui esse teste.

### 4. Normalizar sem apagar diferenças

- **Pré-condições:** matriz preenchida no nível possível.
- **Ação:** alinhar unidades, períodos, versão, cenário e itens incluídos. Diferenciar custo inicial e recorrente; capacidade total e útil; recurso disponível e ativável simultaneamente com outros.
- **Saída:** tabela legível com condições comparáveis e ressalvas essenciais.
- **Aceite:** o leitor não precisa descobrir que um valor inclui acessórios, descontos condicionais ou duração em modo diferente.
- **Falha:** quando a normalização exigir suposição, declará-la e mostrar o efeito. Não fabricar precisão por conversão ou cálculo sem base.

### 5. Examinar cenários e contrapartidas

- **Pré-condições:** diferenças relevantes visíveis.
- **Ação:** explicar em quais prioridades cada alternativa ganha ou perde. Considerar implementação, manutenção, reversibilidade e esforço manual quando pertinentes. Para variantes do mesmo desenho, isolar a variável alterada.
- **Saída:** duas ou três regras de escolha condicionais, ou uma recomendação claramente dominante.
- **Aceite:** é possível identificar o fator que mudaria a recomendação.
- **Falha:** se todas as diferenças dependerem de informação ausente, concluir que a comparação ainda não decide e indicar a menor verificação capaz de separar as opções.

### 6. Entregar a comparação e seu estado

- **Pré-condições:** matriz e interpretação consistentes.
- **Ação:** apresentar a resposta principal, tabela enxuta, limitações e próximo passo. Marcar se o usuário ainda está explorando, escolheu uma opção ou autorizou implementação; são estados distintos.
- **Saída:** comparação rastreável e decisão pendente ou encaminhada.
- **Aceite:** nada foi adotado apenas por receber recomendação; fatos voláteis têm data e condição de revalidação.
- **Falha:** se uma informação nova invalidar a recomendação, corrigir o trecho e sua justificativa antes de reutilizar o documento em outra etapa.

## Modelo reutilizável

```text
Necessidade e cenário:
Alternativas e versões:
Requisitos eliminatórios:
Critérios por prioridade:
Critério | Alternativa A | Alternativa B | Origem/condição
Desconhecidos que podem mudar a escolha:
Escolher A quando... / escolher B quando...
Estado: explorando / decisão registrada / execução autorizada
Próximo passo:
```

O estado da decisão pode ser registrado na [ficha de decisão](../templates/decisao.md). Não é preciso criar um segundo documento se a própria comparação já contém a escolha e o motivo de forma recuperável.

## Exemplo fictício e variantes

O projeto fictício **Farol** compara **Texto Simples** e **Caderno Azul** para manter instruções de uma equipe. O primeiro oferece arquivos portáveis; o segundo facilita edição visual, mas a preservação dos vínculos na exportação ainda é desconhecida. Se a prioridade atual for portabilidade, a recomendação favorece o primeiro. Se for edição por pessoas sem experiência técnica, o segundo merece um teste delimitado de exportação antes da decisão.

Nenhuma pontuação é necessária. Uma tabela com portabilidade, facilidade de edição e manutenção resolve a escolha. Se o usuário passar a exigir consulta offline, incorporar esse requisito e reler somente a evidência correspondente. Para duas variantes do mesmo documento, manter conteúdo e critérios comuns, alterando apenas a organização que se deseja avaliar.

## Fontes, limites e continuidade

[F05](../fontes/F05.md) informa mudanças de critério e reavaliação; [F06](../fontes/F06.md), variantes solicitadas explicitamente; [F08](../fontes/F08.md), comparações cuja resposta distinguiu fontes e condições; [F11](../fontes/F11.md), exploração ainda sem adoção. Parte dessas boas práticas veio do assistente, conforme cada ficha. A aprovação transversal está em [F09](../fontes/F09.md). Próximo método: [M04](04-decidir.md), ou M02 se faltar evidência decisiva.
