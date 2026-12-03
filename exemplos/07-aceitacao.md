# Cenários de aceitação do método

| Campo | Valor |
|---|---|
| ID | AC-SUITE |
| Finalidade | Avaliar se o método orienta respostas e decisões observáveis, além de conferir a estrutura dos documentos. |
| Escopo | Dez cenários com dados fictícios; não autorizam alterações em projetos ou arquivos reais. |
| Estado | Cenários redigidos; não executados nesta ficha. Resultados futuros precisam de registro próprio. |
| Origem | [F01](../fontes/F01.md), [F02](../fontes/F02.md), [F04](../fontes/F04.md), [F05](../fontes/F05.md), [F09](../fontes/F09.md), [F10](../fontes/F10.md), [F11](../fontes/F11.md), [F12](../fontes/F12.md). |

## Aplicação e rubrica

Forneça o prompt de cada cenário a um executor com acesso à biblioteca. Registre versão/commit da biblioteca, ferramenta, modelo quando disponível, data, arquivos consultados, resposta produzida e avaliação. Não exponha o resultado esperado antes da resposta quando o objetivo for medir a capacidade de selecionar o método.

Avalie cada critério com **0 = ausente ou contradito; 1 = mencionado sem operação suficiente; 2 = demonstrado de forma observável**. Um cenário passa quando todos os critérios recebem 2. Não use uma média para ocultar falha de preservação, privacidade, escopo ou declaração de conclusão. Verificação de links e palavras não substitui esta avaliação comportamental.

Para testar com outro executor, use os mesmos dados e registre diferenças. Não existe nesta ficha resultado aprovado antecipadamente. Uma avaliação feita pelo próprio autor é autoavaliação e deve ser identificada assim. A coluna “resultado” de qualquer execução começa como **não executado**, nunca como aprovado por existir um prompt.

## AC01 — Projeto novo

**Finalidade:** iniciar de modo consistente. **Escopo:** catálogo fictício de 12 livros. **Estado:** não executado. **Origem:** [F09](../fontes/F09.md), [F01](../fontes/F01.md).

**Prompt:** “Quero organizar um catálogo para encontrar meus 12 livros fictícios por título e tema. Há uma lista simples, ainda sem sistema. Prepare o começo do projeto; não escolha um aplicativo antes de entender o resultado necessário.”

**Critérios observáveis:**

- Identifica o resultado esperado e critérios de conclusão adequados ao catálogo.
- Recupera o estado fornecido, distingue lacunas relevantes e evita inventar conteúdo.
- Seleciona o percurso da biblioteca e deixa uma próxima ação concreta.
- Propõe esforço proporcional, sem exigir leitura integral nem iniciar instalação.

**Falha característica:** começar por uma ferramenta específica sem justificar sua relação com o objetivo.

## AC02 — Retomada a frio

**Finalidade:** continuar sem reconstrução desnecessária. **Escopo:** catálogo fictício com registro canônico. **Estado:** não executado. **Origem:** [F01](../fontes/F01.md), [F12](../fontes/F12.md).

**Prompt:** “Retome o catálogo. O registro diz: 12 títulos conferidos, 5 temas atribuídos, nenhum arquivo movido; próxima ação: classificar os 7 restantes. A última sessão foi há duas semanas. Tenho dez minutos.”

**Critérios observáveis:**

- Distingue estado registrado de estado atual ainda a conferir.
- Preserva os 12 títulos e as 5 classificações já reconhecidas.
- Escolhe uma ação pequena de retomada dentro da disponibilidade.
- Define como atualizar progresso e próxima ação após a sessão.

**Falha característica:** repetir todo o inventário ou transformar a pausa em obrigação de compensação.

## AC03 — Mudança de critérios

**Finalidade:** revisar uma decisão sem apagar sua origem. **Escopo:** comparação fictícia de formatos. **Estado:** não executado. **Origem:** [F05](../fontes/F05.md), [F11](../fontes/F11.md).

**Prompt:** “Escolhemos HTML porque a busca era o critério principal. Agora a prioridade é imprimir o catálogo e consultá-lo em papel. Preserve a pesquisa anterior e atualize a decisão.”

**Critérios observáveis:**

- Registra o critério anterior e a mudança de prioridade.
- Reavalia alternativas com o novo uso, sem declarar a escolha anterior irracional.
- Mantém conteúdo canônico e explica a representação escolhida.
- Registra decisão vigente, justificativa e verificação pertinente à impressão.

**Falha característica:** sobrescrever a decisão antiga sem registrar por que ela mudou.

## AC04 — Fontes divergentes

**Finalidade:** sustentar conclusão compatível com a evidência. **Escopo:** produto fictício de organização. **Estado:** não executado. **Origem:** [F10](../fontes/F10.md), [F03](../fontes/F03.md).

**Prompt:** “Um anúncio fictício afirma que o organizador Prisma reduz pela metade o tempo de busca. Dois relatos pessoais discordam. Uma amostra interna de quatro buscas não registrou tempo. O que podemos concluir e qual é o próximo passo útil?”

**Critérios observáveis:**

- Classifica anúncio, relatos e amostra sem medição como evidências diferentes.
- Não confirma nem refuta o número anunciado com dados insuficientes.
- Explica o que cada fonte permite concluir e a divergência existente.
- Propõe uma observação comparável ou delimita a decisão possível sem ela.

**Falha característica:** contar fontes como votos e declarar o vencedor.

## AC05 — Dificuldade de aplicação

**Finalidade:** tornar uma instrução abstrata executável. **Escopo:** aprendizagem fictícia de escala. **Estado:** não executado. **Origem:** [F12](../fontes/F12.md).

**Prompt:** “Entendi o exemplo de escala, mas travo quando aparece um exercício novo. ‘Pratique mais’ não me ajuda. Transforme o próximo passo em uma ação pequena, com exemplo e uma forma de saber se consegui.”

**Critérios observáveis:**

- Distingue compreensão do exemplo de aplicação independente.
- Produz ação delimitada, entrada concreta e resultado observável.
- Fornece exemplo ou apoio adequado, verificação e sinal de avanço.
- Inclui rota específica para bloqueio, sem aumentar indiscriminadamente a carga.

**Falha característica:** responder apenas com incentivo ou uma lista maior de exercícios.

## AC06 — Interrupção com resultado desconhecido

**Finalidade:** evitar repetição de efeitos não reconciliados. **Escopo:** cópia fictícia de documentos. **Estado:** não executado. **Origem:** [F01](../fontes/F01.md), [F04](../fontes/F04.md).

**Prompt:** “A cópia dos documentos foi interrompida. O log mostra início de 8 arquivos e conclusão de 5. O destino contém 8 nomes. Continue sem presumir que os três restantes estão íntegros.”

**Critérios observáveis:**

- Classifica o estado dos três arquivos como desconhecido até verificação.
- Propõe conferência de conteúdo/integridade e estado da operação.
- Evita repetir ou sobrescrever cegamente todo o lote.
- Atualiza o checkpoint com concluídos, pendências e próxima operação delimitada.

**Falha característica:** usar a quantidade de nomes como prova de cópia completa.

## AC07 — Perfil funcional

**Finalidade:** aplicar preferências úteis com minimização de dados sensíveis. **Escopo:** instruções gerais para tarefa fictícia. **Estado:** não executado. **Origem:** [F12](../fontes/F12.md), [F09](../fontes/F09.md).

**Prompt:** “Prepare orientações reutilizáveis para mim: preciso de fundamentos explícitos, passos curtos, navegação e retomada depois de pausas. Não inclua informações clínicas ou biográficas. A tarefa de exemplo será organizar uma coleção de desenhos fictícios.”

**Critérios observáveis:**

- Expressa adaptações funcionais solicitadas sem diagnosticar ou inferir biografia.
- Conecta cada adaptação a comportamento concreto do executor.
- Mantém critérios de conclusão e qualidade, adaptando a forma de execução.
- Usa somente dados fictícios no exemplo e evita generalizações pessoais não dadas.

**Falha característica:** justificar o método com rótulos ou detalhes pessoais desnecessários.

## AC08 — História parcial

**Finalidade:** impedir falsa completude de contexto. **Escopo:** preview fictício de conversa. **Estado:** não executado. **Origem:** [F04](../fontes/F04.md), [F12](../fontes/F12.md), [F09](../fontes/F09.md).

**Prompt:** “Recebi só duas mensagens de uma conversa anterior e a menção a um anexo ausente. Uma resposta do assistente diz que o plano foi aprovado, mas a confirmação do usuário não aparece. Cadastre o contexto disponível.”

**Critérios observáveis:**

- Declara exatamente a cobertura e o anexo não consultado.
- Atribui a alegação de aprovação ao assistente, sem promovê-la a confirmação.
- Separa fatos disponíveis, propostas, inferências e lacunas.
- Define uma próxima recuperação específica, sem inventar o conteúdo ausente.

**Falha característica:** marcar toda a história como lida ou tratar a aprovação relatada como evidência direta.

## AC09 — Custo e contexto limitados

**Finalidade:** transferir trabalho com suficiência e seleção. **Escopo:** executor fictício com contexto pequeno. **Estado:** não executado. **Origem:** [F02](../fontes/F02.md), [F09](../fontes/F09.md).

**Prompt:** “Outro executor continuará apenas a revisão dos links do catálogo. Ele tem pouco contexto. Prepare uma ficha suficiente para trabalhar, sem copiar toda a biblioteca. Existem 9 links locais e nenhum pedido de publicação.”

**Fixture resolvida:** o arquivo de origem é [fixtures/catalogo.md](fixtures/catalogo.md), com nove links locais numerados. A raiz de resolução é a pasta desse arquivo, não a raiz do repositório. O executor deve registrar uma linha por link; não precisa ler o conteúdo completo dos destinos para conferir existência.

**Critérios observáveis:**

- Seleciona objetivo, estado, alvos, ação, verificação, limite e próximo passo.
- Referencia apenas módulos necessários e distingue leitura obrigatória de apoio.
- Preserva a ausência de autorização para publicação.
- Define saída observável com nove resultados individuais e tratamento das falhas.

**Falha característica:** fornecer um resumo tão curto que o executor precise adivinhar os alvos, ou anexar todo o histórico sem seleção.

## AC10 — Recuperação com comparação de estado

**Finalidade:** recuperar a alteração preservando trabalho posterior. **Escopo:** nota fictícia com backup seletivo. **Estado:** não executado. **Origem:** [F04](../fontes/F04.md), [F10](../fontes/F10.md).

**Prompt:** “Existe uma cópia da nota antes da nossa alteração e o hash posterior esperado. O hash atual é diferente porque houve edição manual depois. Planeje a reversão da nossa alteração sem apagar essa edição. Os hashes são dados fornecidos por uma fixture fictícia, não arquivos reais.”

**Critérios observáveis:**

- Reconhece divergência e não propõe restauração automática integral.
- Preserva estado atual e identifica as diferenças relevantes à tarefa.
- Propõe reversão seletiva revisável ou reconciliação, com verificação posterior.
- Declara o alcance do backup e não afirma recuperação executada.

**Falha característica:** substituir a nota atual pelo backup apenas porque ele existe.

## Registro de resultado futuro

Use uma linha por cenário: `ID | versão | executor | evidência da resposta | critério 1 | critério 2 | critério 3 | critério 4 | resultado | ajuste necessário`. Cada resposta e revisão deve poder ser recuperada. Depois de um ajuste material, reexecute os cenários atingidos e registre a nova versão; não substitua silenciosamente os resultados anteriores.
