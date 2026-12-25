# M07 — Verificar a afirmação que será feita na entrega

**ID:** M07  
**Finalidade:** demonstrar que o resultado atende ao pedido, no nível realmente observado, e impedir que evidência parcial seja apresentada como conclusão completa.  
**Escopo:** documentos, dados, arquivos, comportamento de aplicações, publicações e testes. A profundidade acompanha o impacto e os critérios existentes.  
**Estado:** formalização aprovada no plano de 03/12/2026; procedimento v1.

## Entrada e leitura mínima

Leia os critérios de conclusão, o passo executado, seus resultados e a [ficha de cobertura](../templates/cobertura.md) quando houver vários itens. Não repita toda a pesquisa para conferir uma edição. Use testes significativos já existentes quando adequados; para alteração pequena e reversível, inspeção direta pode ser suficiente.

Antes de verificar, formule a afirmação que pretende fazer: “o arquivo abre”, “o conteúdo está correto”, “a importação funciona” e “a informação está disponível no destino remoto” exigem evidências diferentes. Uma verificação estrutural não prova uso real. Um teste local não prova sincronização remota. Um processo encerrado com sucesso não demonstra, sozinho, que a entrega satisfaz o usuário.

## Procedimento em seis passos

### 1. Associar critérios a evidências

- **Pré-condições:** resultado produzido e critérios conhecidos.
- **Ação:** listar as afirmações essenciais da entrega e a evidência mínima capaz de sustentá-las. Priorizar comportamento solicitado, integridade de conteúdo e pontos de maior consequência.
- **Saída:** mapa curto de critério, verificação e nível de comprovação.
- **Aceite:** cada afirmação importante tem uma forma de teste ou uma limitação declarada.
- **Falha:** se o critério for subjetivo ou indefinido, operacionalizá-lo com o contexto disponível; pedir avaliação do usuário somente quando a preferência pessoal for indispensável.

### 2. Preparar condições representativas

- **Pré-condições:** verificações selecionadas.
- **Ação:** usar a versão, ambiente, formato e amostra relevantes. Controlar variáveis que mudam o resultado; registrar condições quando forem necessárias à interpretação.
- **Saída:** cenário de verificação reproduzível no nível adequado.
- **Aceite:** o teste representa o uso pretendido ou declara o desvio.
- **Falha:** se o ambiente real não estiver disponível, realizar a verificação possível e nomear a etapa pendente. Não substituir silenciosamente teste de uso por validação de sintaxe.

### 3. Executar verificações proporcionais

- **Pré-condições:** cenário preparado e ferramentas permitidas.
- **Ação:** verificar critérios com leitura, inspeção, teste funcional ou comparação. Incluir cenários de falha somente quando prevenirem um erro relevante; evitar testes que apenas reproduzam a implementação sem verificar finalidade.
- **Saída:** resultados observados e evidências concisas.
- **Aceite:** os resultados distinguem aprovado, reprovado e não verificado.
- **Falha:** um teste inconclusivo permanece inconclusivo; investigar a causa antes de repetir. Não classificar ausência de erro como prova de uma condição não observada.

### 4. Conferir conteúdo e alcance

- **Pré-condições:** resultados das verificações disponíveis.
- **Ação:** comparar a entrega com o pedido e verificar consistência entre formatos, versões e registros. Conferir links e referências quando fizerem parte do uso; identificar anexos, páginas ou itens não cobertos.
- **Saída:** mapa de cobertura e lacunas materiais.
- **Aceite:** contagem de itens corresponde ao corpus efetivamente examinado e suas limitações.
- **Falha:** se a amostra não permitir concluir sobre o conjunto, declarar amostragem. “Não há mais páginas de turnos” não significa “todos os anexos e arquivos foram lidos”.

### 5. Corrigir e verificar somente o necessário

- **Pré-condições:** falha identificada ou critério incompleto.
- **Ação:** corrigir a causa dentro do escopo autorizado e repetir a verificação afetada. Ampliar a checagem quando houver dependência, regressão possível ou evidência de um problema mais amplo.
- **Saída:** resultado corrigido e evidência atualizada.
- **Aceite:** a correção resolve o defeito observado sem invalidar resultados relacionados.
- **Falha:** se o problema depender de decisão, acesso ou ambiente ausente, registrar o bloqueio e sua consequência. Não repetir testes já suficientes sem nova razão.

### 6. Redigir a conclusão exata

- **Pré-condições:** estado das verificações consolidado.
- **Ação:** declarar o que passou, como foi observado e quais limites permanecem. Diferenciar preparado, estruturalmente válido, testado em uso e confirmado no destino.
- **Saída:** conclusão verificável para o registro e a entrega.
- **Aceite:** a linguagem não afirma mais do que a evidência sustenta; um resultado parcial não recebe rótulo de conclusão integral.
- **Falha:** se a conclusão desejada exigir evidência ausente, reduzir a afirmação ou realizar a etapa necessária. Nunca corrigir a lacuna apenas com linguagem confiante.

## Modelo reutilizável

```text
Afirmação / critério:
Objeto e versão verificados:
Cenário e condição relevante:
Procedimento usado:
Resultado observado e evidência:
Cobertura / itens não verificados:
Conclusão permitida:
Correção ou próxima verificação:
```

Na [ficha de entrega](../templates/entrega.md), transcreva somente o resultado que o usuário precisa compreender. Logs completos podem apoiar auditoria sem sobrecarregar a resposta principal. Mantenha uma ligação entre a síntese e a evidência quando isso for necessário para retomada.

## Exemplo fictício e armadilhas

No projeto fictício **Farol**, um pacote contém manual Markdown, PDF e tabela de configuração. A leitura confirma que os dois documentos têm as mesmas instruções e que o PDF não corta tabelas. A tabela contém campos válidos, mas não foi importada no aplicativo de destino. A conclusão correta é: documentos conferidos e parâmetros preparados; importação ainda não verificada.

Se o aplicativo aceitar o arquivo e mostrar os valores esperados, a conclusão pode avançar para importação testada naquela versão. Ainda não prova que todas as versões aceitam o formato. Do mesmo modo, um arquivo presente na pasta sincronizada localmente não demonstra que o serviço remoto recebeu a versão. Verifique o destino se essa afirmação fizer parte da entrega.

## Conferência de respostas e de efeitos

Para uma alegação, confira escopo, condição, versão, negação e o que a prova não cobre. Para uma ação, distinga tentativas, resultado no destino e comprovante. Uma consulta que não encontra o efeito pode ser inconclusiva. Ver [exemplos de contraprova](../docs/base-portatil/16-refutacao.md) e [concorrência](../docs/base-portatil/18-concorrencia.md). São ensaios da revisão técnica de 25/12/2026 e preservam os limites da simulação.

## Fontes, limites e continuidade

[F04](../fontes/F04.md) informa cobertura, hierarquia e limites de backup; [F06](../fontes/F06.md) contém distinções entre cálculo e funcionamento real, formuladas pelo assistente no contexto de áudio. [F03](../fontes/F03.md) informa adequação e confiabilidade. O procedimento transversal é aprovado em [F09](../fontes/F09.md). Próximos métodos: [M08](08-documentar.md) para registrar o resultado e [M10](10-encerrar.md) quando a entrega estiver pronta.
