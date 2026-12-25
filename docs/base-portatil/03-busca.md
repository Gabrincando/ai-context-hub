# Como encontrar a prova certa

ID: BPI-003 · [Início](00-inicio.md) · [Conferir a resposta](04-verificacao.md) · [Resultados medidos](11-ensaio.md) · [Referências E01–E30](12-colecao.md)

**Escolha inicial para este acervo.** Deixar uma entrada curta em Markdown. Procurar por identificadores exatos e termos do texto autorizado. Expandir a busca quando houver uma lacuna identificável. O teste local perdeu uma pergunta importante em todas as rotas lexicais. Isso torna a busca por significado uma candidata a ensaio. Ainda não há comparação local controlada que justifique instalá-la como padrão.

## 1 · Escolher a rota pela necessidade

| O que a pessoa precisa | Primeira operação | Fonte que resolve | Falha a evitar |
| --- | --- | --- | --- |
| “Já temos o ISBN 9788575229682?” | Normalizar e validar o ISBN. Buscar por edição e suporte, depois por arquivo. | Catálogo da editora para identificar. Inventário autorizado para provar posse. | Confundir edição impressa, e-book e PDF. |
| “Por que o teste foi alterado?” | Recuperar a decisão vigente, a anterior, o vínculo entre ambas e a objeção que disparou a revisão. | [D02 e histórico](17-revisoes.md), [contraprova](15-contraprova.md), [resposta ao parecer](16-refutacao.md). | Produzir uma explicação plausível a partir de um resultado isolado. |
| “Qual é a cota agora?” | Consultar a fonte operacional permitida e reconciliar reservas. | Contador datado e registro do acervo. | Usar uma ficha antiga, um número de exemplo ou uma lembrança do modelo. |
| “Esse trecho fala de projetos paralelos?” | Localizar vídeo, intervalo, idioma e modalidade consultada. | [V03, V04, V10](01-fontes-do-pedido.md). | Converter uma fala em prova de algo visto na tela. |
| “Que padrões aparecem em todo o conjunto?” | Inventariar e registrar cobertura antes de agregar. | Lista versionada, grupos com referências, casos minoritários e contagem de excluídos. | Generalizar os três primeiros resultados a todo o acervo. |
| “O que poderia derrubar esta hipótese?” | Formular uma pergunta contrária e buscar método, exceções e réplicas. | Trabalho original, avaliação independente, dados locais da aplicação. | Contar três republicações de um mesmo experimento como estudos independentes. |

Para uma dúvida sobre conteúdo, consultar o trecho. Para uma ação, revalidar a autoridade e o estado do destino. Uma fonte pode ter alta qualidade para explicar um conceito e nenhuma autoridade para confirmar a situação de uma conta.

### Se a pergunta contiver “agora”, “atual” ou “em vigor”

Identifique primeiro a autoridade e a revisão vigente da decisão. Depois procure a evidência dessa revisão e, se solicitado, o histórico da substituição. Uma passagem antiga pode ser a mais semelhante à pergunta. O [teste com sete revisões](07-portabilidade.md) reproduz esse caso. Na falta da fonte atual, limite a resposta à edição comprovada. Não descarte um registro antigo que explica uma mudança.

## 2 · Indexar sem perder identidade

1. **Delimitar.** Fixar projeto, finalidade, tipo de dado, permissões atuais, data de referência e idioma. A fonte deve ser permitida antes de ingresso no índice, no cache, nos candidatos e em qualquer consulta externa. Evitar que nomes, contagens ou sugestões revelem outros projetos. Revisar permissão novamente antes de exibir ou usar um trecho.
2. **Identificar.** Distinguir a obra intelectual, a edição ou revisão, o arquivo ou URL observado e a passagem citada. Exemplos de chaves úteis são DOI, arXiv com versão, ISBN por suporte, vídeo com intervalo, commit com caminho. Conservar a URL original e a normalizada. Remover somente rastreadores identificáveis. Não retirar parâmetros que mudam idioma, versão ou tempo.
3. **Decidir o que guardar.** Uma referência descoberta entra como metadado. Um texto só entra quando há direito e permissão para esse uso. Um livro recebido e retido permanece fora do índice de conteúdo. Credenciais, registros de conta e anexos alheios ficam fora da base compartilhada.
4. **Localizar.** Guardar título e hierarquia, página impressa e página do PDF quando diferentes, número da tabela e cabeçalho, ou vídeo e intervalo. Para HTML mutável, incluir revisão ou data de observação, fragmento curto permitido e entorno mínimo. Aplicar a ideia de [seletores de citação do W3C](https://www.w3.org/TR/annotation-model/#text-quote-selector) e [estado temporal](https://www.w3.org/TR/annotation-model/#time-state). Se o localizador apontar para vários trechos, marcar ambiguidade.
5. **Preservar a expressão original.** Criar chaves auxiliares sem acento e com variantes de caixa. Manter um campo literal para C++, siglas, versões, funções, números com unidade e negações. Não apagar “não”, “exceto”, “antes”, “apenas”, “até” ou “sem” na checagem do sentido. A normalização da busca experimental não autoriza descartar essas palavras na decisão.
6. **Tratar o formato.** Dividir prosa longa por seção e parágrafo. Manter fichas curtas inteiras, exemplos com as condições e exceções, blocos de código completos e tabelas com unidades e notas. Se houver OCR autorizado, preservar a imagem ou referência local, o resultado e a incerteza. Conferir manualmente números decisivos. Nunca inventar um intervalo quando a transcrição não fornece tempo.
7. **Ligar origem e derivações.** Marcar o que veio do autor, o que foi traduzido e o que foi resumido por um agente. Usar relações simples como “substitui”, “deriva de”, “contesta” e “usa evidência”. A referência conceitual é [W3C PROV-DM](https://www.w3.org/TR/prov-dm/). Uma relação que aponta para uma prova não prova sozinha a afirmação.
8. **Atualizar por diferença.** Se a revisão mudar, reindexar apenas as partes afetadas e invalidar resumos, citações e respostas dependentes. Se o acesso for revogado, retirar a visibilidade antes de reconstruir e impedir consulta por caches antigos. Conservar histórico somente no alcance de retenção autorizado. Comparar o inventário esperado com o processado e explicar exclusões.

### Registro mínimo ilustrativo

```json
{
  "id": "E11",
  "projeto": "base-tecnica",
  "origem": "https://aclanthology.org/2024.findings-acl.212/",
  "versao": "Findings ACL 2024",
  "localizador": "variante fatorada, método e resultados",
  "idioma_original": "en",
  "texto_indexado": "sintese_propria_pt",
  "cobertura": "trechos",
  "vigencia": "referencia_historica",
  "afirmacao": "Separar as verificacoes do rascunho e uma intervencao testavel.",
  "revisar_se": "mudarem o modelo, o conjunto de perguntas ou a politica de contexto"
}
```

O exemplo representa uma referência de pesquisa. Um inventário operacional também precisa indicar o responsável, a classe de acesso, o método de extração, a revisão do índice e o hash local quando existir um arquivo autorizado. Não usar o hash do resumo como assinatura do artigo.

## 3 · Recuperar, combinar e interromper

| Rota | Onde tende a ajudar | Limite e teste decisivo |
| --- | --- | --- |
| Identificador e alias | IDs, anos, trechos literais, números de versão, relações de substituição. | Tratar homônimos por autoridade e área. Só um título não identifica o exemplar. |
| Busca textual BM25 | Consultas com vocabulário compartilhado. É a referência simples reconstruível. | Comparar por ficha e por seção. O peso de frequência não verifica sentido. [FTS5](https://www.sqlite.org/fts5.html#the_bm25_function) usa sinal invertido para ordenar. |
| Trigramas e variantes | Flexões, pequenos erros de escrita, parte de nomes técnicos. | Medir falsos amigos e acrônimos curtos. Na [série 1](11-ensaio.md), cobriram 23/24 no trio com maior tempo por consulta. |
| Reformular ou decompor | Uma pergunta longa, sinônimos, transferência entre português e inglês. | Preservar a pergunta e todos os seus limites. Uma reescrita pode alterar “não consta” para “é falso”. [Ma e colaboradores](https://aclanthology.org/2023.emnlp-main.322/) estudaram a reescrita. Em [HyDE](https://aclanthology.org/2023.acl-long.99/) o texto hipotético serve à busca. Nunca o citar como evidência. |
| Vetores e busca híbrida | Paráfrases e léxicos diferentes. Medir modelos com português nativo e consulta cruzada. | Mesmo índice exige modelo, dimensões, instrução e normalização compatíveis. Trocar o espaço exige reconstrução. [DPR](https://arxiv.org/abs/2004.04906), [BEIR](https://arxiv.org/abs/2104.08663), [MTEB-BR](https://arxiv.org/abs/2607.04581v2). |
| RRF e reordenação | Fundir listas por posição e avaliar pares pergunta–trecho quando a passagem já foi recuperada. | RRF soma 1/(k + posição) por lista em que o item aparece. Posição começa em 1. Testar k e tamanho de lista fora do conjunto de aceite. O resultado não é probabilidade de verdade. [Cormack e colaboradores](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf). |
| Grafo de relações e grafo vetorial | Um grafo de decisões explica dependências. [GraphRAG](https://arxiv.org/abs/2404.16130) trata síntese global. [HNSW](https://arxiv.org/abs/1603.09320) acelera vizinhos em vetores. | São três funções diferentes. Para poucas fichas, medir primeiro busca exata e um conjunto de vínculos explícitos. Comparar perda do índice aproximado com o exato no mesmo espaço. |

**Série de testes proposta.** Fixar perguntas inéditas e gabaritos por finalidade. Comparar o texto puro, a melhor rota lexical, consulta vetorial isolada, fusão e reordenação. Manter a mesma revisão, permissões, candidatos avaliáveis e orçamento. Separar busca inicial de leitura dos trechos. Versionar o tamanho das janelas e o contexto incluído. A primeira tentativa pode usar 20 candidatos por lista e devolver 3 a 5 para leitura. Esses números são parâmetros experimentais. Com poucas fontes, uma varredura completa pode custar menos que inferência adicional.

**Critério de parada.** Havendo prova direta suficiente, atual e sem conflito material, parar. Se faltar uma condição, buscar essa condição em outra formulação. Se as novas listas só repetirem a mesma origem, trocar o método ou reconhecer a lacuna. Se a pergunta depender de um dado privado fora do escopo, não emitir uma busca pública com esse dado.

## 4 · Fazer o resultado caber no contexto

Entregar ao modelo a pergunta original, as restrições, as passagens decisivas com identificadores e as divergências. Evitar documentos repetidos. Se a citação perde a condição, trazer a frase anterior ou o cabeçalho da tabela. Repetir o teste mudando a posição da prova dentro do contexto. [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) mostra por que um contexto maior pode não resolver a seleção da evidência. O [guia de avaliação da Microsoft](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide) separa a avaliação da recuperação da avaliação da resposta completa.

**Saída mínima útil.** Resposta curta, condição de validade, passagem recuperável, o que mudou e o que permanece aberto. Se a verificação reprovar, indicar qual condição não pôde ser demonstrada. [Prossiga para o método de verificação](04-verificacao.md).
