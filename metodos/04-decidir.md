# M04 — Decidir e conservar a justificativa

**ID:** M04  
**Finalidade:** transformar informação suficiente em uma escolha explícita, com motivo, limites e condição de revisão.  
**Escopo:** decisões de conteúdo, organização, tecnologia, formato ou procedimento dentro da autoridade vigente. Este método não cria exigências de aprovação adicionais.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia o contrato atual, a pesquisa ou comparação relevante e a [ficha de decisão](../templates/decisao.md). Consulte decisões anteriores somente quando definirem uma restrição ainda válida. Uma escolha rotineira e reversível pode ser tomada pelo executor autorizado e explicada na entrega; não precisa parar o trabalho para obter confirmação de todos os detalhes.

Decidir não elimina a incerteza. O registro deve mostrar por que a opção é adequada ao objetivo com as informações disponíveis. Aprofundar pesquisa só é útil quando o resultado pode mudar a escolha ou evitar uma consequência material. Evite manter opções equivalentes indefinidamente apenas porque sempre existe mais uma informação possível.

## Procedimento em seis passos

### 1. Formular a decisão real

- **Pré-condições:** objetivo e opções conhecidas no nível necessário.
- **Ação:** escrever a escolha concreta, o que ela resolve e quando precisa ocorrer. Distinguir escolher um caminho de autorizar sua execução, quando essa distinção existir no pedido.
- **Saída:** pergunta de decisão com opções relevantes.
- **Aceite:** a escolha tem efeito identificável no trabalho seguinte.
- **Falha:** se a discussão envolver várias escolhas independentes, separar apenas as que têm critérios ou autoridades diferentes; não produzir um pacote impossível de revisar.

### 2. Conferir critérios e evidência suficientes

- **Pré-condições:** pergunta de decisão definida.
- **Ação:** verificar requisitos obrigatórios, prioridades atuais e qualidade da evidência. Identificar qual desconhecido poderia inverter a escolha; revalidar fatos voláteis decisivos.
- **Saída:** base resumida da decisão e lacunas relevantes.
- **Aceite:** a opção recomendada atende aos requisitos ou declara a concessão necessária.
- **Falha:** se faltar informação que realmente muda o resultado, realizar a menor investigação ou teste correspondente. Não repetir toda a pesquisa por uma lacuna localizada.

### 3. Delimitar autoridade e consequência

- **Pré-condições:** opções viáveis e seus efeitos conhecidos.
- **Ação:** usar a autorização atual para escolhas de implementação já abrangidas. Quando a decisão envolver preferência exclusiva do usuário ou ultrapassar o escopo, apresentar resultado concreto revisável antes de pedir a escolha necessária.
- **Saída:** responsável pela decisão e alcance autorizado.
- **Aceite:** permissões antigas não são importadas de fontes; permissões atuais não são solicitadas novamente sem mudança material.
- **Falha:** se a autoridade for incerta, suspender apenas a operação dependente e continuar o trabalho independente permitido.

### 4. Escolher com justificativa proporcional

- **Pré-condições:** base suficiente e autoridade identificada.
- **Ação:** selecionar a alternativa que melhor atende aos critérios e explicar a principal contrapartida. Em escolhas equivalentes, preferir a solução simples e compatível com o contexto, registrando a suposição relevante.
- **Saída:** escolha, motivo e alternativa principal descartada.
- **Aceite:** a justificativa responde ao objetivo do usuário e não depende de preferência inventada.
- **Falha:** se nenhuma opção satisfizer requisito obrigatório, declarar a incompatibilidade e oferecer ajustes de escopo concretos, sem fingir uma solução completa.

### 5. Definir revisão e efeito no plano

- **Pré-condições:** decisão tomada.
- **Ação:** indicar passos afetados e condição objetiva de reabertura, como mudança de critério, evidência contrária ou falha de teste. Para escolha reversível, definir como voltar quando isso for útil.
- **Saída:** plano atualizado e condição de revisão.
- **Aceite:** o executor sabe o que muda agora e o que justificaria reconsiderar depois.
- **Falha:** se a decisão contradisser uma anterior, marcar substituição e preservar a justificativa histórica; não deixar dois caminhos incompatíveis com estado vigente.

### 6. Registrar e comunicar o necessário

- **Pré-condições:** escolha e efeitos resolvidos.
- **Ação:** registrar no lugar canônico, vinculando evidência e versão do critério. Comunicar a escolha com seu impacto prático; em decisões pequenas, uma linha na entrega basta.
- **Saída:** decisão localizável e próxima ação determinada.
- **Aceite:** outro executor consegue continuar sem reabrir a mesma discussão nem confundir recomendação com aprovação.
- **Falha:** se o usuário corrigir a preferência, atualizar critério e decisão afetada; manter o restante válido em vez de reiniciar o projeto inteiro.

## Modelo reutilizável

```text
Decisão e objetivo:
Critérios vigentes:
Opções viáveis e evidências:
Escolha / principal contrapartida:
Autoridade ou autorização aplicável:
Estado: proposta / escolhida / substituída
Passos afetados:
Condição de revisão e recuperação, quando pertinente:
```

Não use “aprovado” apenas porque o assistente escreveu uma recomendação. Registre a origem da escolha: instrução do usuário, decisão delegada ao executor ou hipótese ainda pendente. A condição de revisão não precisa ser uma data arbitrária; pode ser o evento concreto que torna a evidência insuficiente.

## Exemplo fictício e variantes

No projeto fictício **Farol**, a entrega deve ser editável e funcionar offline. As alternativas são um documento Markdown e um painel remoto. O critério offline elimina o painel para a entrega principal; uma visualização remota pode continuar como complemento. O executor autorizado escolhe Markdown, registra o motivo e segue para decomposição. Não precisa pedir novamente permissão para usar o formato já exigido.

Se o usuário depois priorizar colaboração simultânea, reabrir a escolha e revisar os requisitos. Se houver somente preferência estética entre dois títulos equivalentes, escolher um título claro e prosseguir. Se a escolha implicar publicação externa ainda não autorizada, preparar o material e delimitar a operação que depende dessa decisão, sem bloquear revisão e organização locais já permitidas.

## Fontes, limites e continuidade

[F05](../fontes/F05.md) sustenta a relevância de critérios atualizados; [F11](../fontes/F11.md) ajuda a distinguir comparação de adoção. [F01](../fontes/F01.md) e [F02](../fontes/F02.md) informam continuidade executável. A política transversal, inclusive proporcionalidade e respeito à autorização atual, é formalizada por [F09](../fontes/F09.md). Próximo método: [M05](05-decompor.md) para trabalho composto ou [M06](06-executar.md) para uma operação delimitada.
