# Retomar em outra máquina ou com outro agente

ID: BPI-007 · [Início](00-inicio.md) · [Decisões](17-revisoes.md) · [Reprodução](14-reproduzir.md) · [Futuro diagrama](10-diagrama.md)

**Objetivo escolhido.** Combinar leitura independente, busca reconstruível e adaptação ao que a máquina tiver disponível. O conhecimento deve continuar utilizável se faltar o componente mais caro. O que pode ser reconstruído precisa estar separado do que só existe na origem.

## Três níveis cumulativos

| Nível | Precisa estar disponível | O que ainda funciona | Teste mínimo |
| --- | --- | --- | --- |
| 1 · Leitura | Uma cópia autorizada das notas em UTF-8 e um leitor de texto. | Índice, decisões, razões, referências, versões e pendências. Links externos podem exigir rede. | A partir de 00-inicio.md, localizar D02 e a objeção que provocou a mudança. Reconhecer uma afirmação cujo motivo não consta. |
| 2 · Busca | Documentos, inventário, tokenização, instruções, casos e implementação compatível. | Recriar busca textual. Busca semântica exige modelo e parâmetros compatíveis. | Rodar [série 1](14-reproduzir.md) a partir de duas notas. Repetir com [FTS5](15-contraprova.md) se disponível. Conferir diferenças e cobertura. |
| 3 · Assistência | Um modelo já autorizado e disponível, adaptador, limites de dados, recursos e avaliação recente. | Formular consultas e sintetizar evidência dentro do escopo permitido. | Retirar o modelo. A consulta textual deve continuar. Recolocá-lo e conferir negações, versões, citações e perguntas sem resposta. |

**Limite observado.** A busca textual foi reconstruída localmente com duas implementações. As trocas de hardware, modelo, agente e programa executor ainda não têm validação ponta a ponta. A entrega não exige instalar um modelo, navegador ou banco vetorial.

## O que levar, recriar ou manter separado

| Tipo | Exemplos | Regra de restauração |
| --- | --- | --- |
| Fonte oficial | Capítulos de método no repositório privado. Estado de cada projeto no local que ele designou. | Preservar identificador, data e revisão. Não eleger a cópia mais nova apenas pela data do arquivo. |
| Interface de consulta | Notas, entrada e relações do Obsidian. | Preservar texto manual e edições locais. Comparar com a última revisão comum antes de aplicar atualização. |
| Evidência original | Livro, página, vídeo, relatório ou registro de autorização. | Levar somente se houver direito e destino autorizado. Se faltar, conservar metadados, limites e o que não pode ser confirmado. |
| Derivado reconstruível | Índice textual, segmentos, embeddings, cache, sumários. | Recriar a partir do conjunto autorizado. Invalidar os dependentes quando mudar fonte, permissão ou método. |
| Estado em andamento | Fila, pausa, intenção, reservas, prazo, resultado incerto e recibo. | Restauração consistente, com reconciliação no destino antes de qualquer nova tentativa. Não presumir que um índice contém esse estado. |
| Acesso e configuração sensível | Credenciais, identidade da máquina, sessões e autorização de ferramenta. | Não copiar para a base. Reconfigurar por canal apropriado somente se autorizado. Evitar segredos em exemplos, telemetria e manifestos. |

A arquitetura de [portas e adaptadores de Alistair Cockburn](https://alistair.cockburn.us/hexagonal-architecture/) orienta a separação. O núcleo descreve ações e resultados. A implementação que conhece um SDK, editor, banco ou serviço fica na borda.

### Contratos propostos para troca de componentes

| Operação | Precisa receber | Precisa devolver | Condição de falha |
| --- | --- | --- | --- |
| Listar fontes | Escopo, revisão e filtro autorizado | IDs estáveis, período, origem e cobertura | Ausência de autorização não vira lista completa vazia. |
| Buscar | Pergunta original, condições, corpus, permissões e custo | Lista de candidatos com localizador, escopo e método | Sem candidato, sem prova. Preservar a diferença entre índice indisponível e coleção insuficiente. |
| Ler evidência | ID, revisão e localizador | Trecho autorizado com contexto e limite da leitura | Trecho movido, duplicado ou versão incompatível volta à verificação. |
| Verificar | Pergunta, condições, alegações e fontes permitidas | Veredito por afirmação, provas contrárias e lacunas | Não transferir aprovação de uma afirmação a outra. |
| Executar efeito | Intenção, alvo, permissão válida, revisão esperada e reserva | Resultado observado ou estado desconhecido com identificador | Não converter falha de comunicação em autorização para repetir. |
| Confirmar | Chave, parâmetros e fonte de verdade do destino | Ausente, indisponível, único compatível, divergente ou múltiplo | Manter o que não pode ser reconciliado em espera. |
| Publicar | Documento aprovado, versão-base, destino e política de circulação | Revisão e releitura por destino | Se a segunda publicação falhar, reparar apenas a pendente. |

## Roteiro de troca com testes de aceite

1. **Escolher o que migra.** Inventariar documentos, anexos permitidos, revisões, vínculos, permissões e operações sem resultado conhecido. Confirmar a compatibilidade dos observadores do destino antes da cópia.
2. **Capturar uma versão coerente.** Registrar caminho relativo, tamanho e SHA-256 por arquivo, com revisão da origem e razão das exclusões. Um hash compara bytes. A autenticação da origem e a completude exigem outros controles. Para dados ativos em SQLite, usar [backup consistente](https://www.sqlite.org/backup.html) ou uma parada coordenada. O [WAL](https://www.sqlite.org/wal.html) pode conter transações confirmadas fora do arquivo principal.
3. **Restaurar isoladamente.** Preferir destino novo e autorizado. Conferir ausência de colisões, atalhos inesperados, redirecionamentos e sincronização incompatível. Comparar o inventário, os hashes e links relativos antes de executar qualquer componente. Não sobrescrever a origem.
4. **Fazer a leitura sem ferramentas especiais.** Localizar no [histórico](17-revisoes.md) por que o primeiro teste B18 foi insuficiente. Localizar em [casos](13-casos.md) que a justificativa do limite de Lume está ausente. Responder somente com essas provas.
5. **Reconstruir sem o índice antigo.** Conferir primeiro os identificadores exatos. Repetir a série congelada. Comparar métricas por pergunta, inclusive regressões, e a assinatura determinística quando a implementação for a mesma. Índices diferentes podem obter a mesma média com respostas diferentes.
6. **Conferir os recursos.** Verificar componentes e permissões efetivamente disponíveis, versões, memória livre, capacidade para contexto e concorrência, espaço de trabalho e conectividade permitida. Um modelo instalado não equivale a modelo carregado, adequado ou autorizado para os dados.
7. **Escolher o menor conjunto que passa.** Começar sem inferência. Comparar em seguida alternativas locais disponíveis. Selecionar por cobertura com sustentação, risco, latência e custo. Um serviço remoto exige autorização para o conjunto enviado. [RouteLLM](https://arxiv.org/abs/2406.18665) estuda custo e qualidade, sem resolver por si só política de privacidade.
8. **Restaurar o trabalho em andamento.** Verificar pausas, prazo real, estado do destino, permissão atual, saldo reservado e escritor vigente. A última ação de uma máquina pode já ter terminado mesmo com o recibo ausente.
9. **Promover ou reverter.** Se o conjunto passar, marcar a revisão lida e os testes realizados. Se houver divergência, preservar a versão nova para exame, voltar à última versão comprovada dentro do escopo e reconstruir só os derivados afetados. Se o texto manual mudou, comparar três versões antes de propor a correção.

## Como comparar as duas cópias

Para cada documento da coleção, comparar o caminho relativo, os bytes em UTF-8 e o SHA-256. Em cópias do Git, observar se uma configuração local converteu LF em CRLF. Não ocultar a diferença com normalização silenciosa. Verificar se um link de arquivo permanece relativo ao documento. Um link para serviço externo exige rede e permissão. A cópia documental do Obsidian não inclui o livro, e a cópia privada do GitHub não deve conter o arquivo integral.

Se o GitHub estiver indisponível, identificar a revisão local que pode ser lida e o que exige consulta remota. Se o Obsidian faltar, abrir o Markdown pelo sistema de arquivos. Se a réplica de navegação estiver antiga, usar a revisão publicada comprovada ou o pacote conferido e sinalizar a diferença. Nenhum agente precisa inferir que viu a última revisão apenas porque leu uma nota antiga.

## Teste para distinguir memória de acesso real

Em uma cópia descartável, criar duas decisões fictícias e uma razão explícita para a substituição de apenas uma delas. Alterar o número e o texto entre rodadas. Perguntar pelo valor atual, anterior, razão e localizador. Retirar uma razão e repetir. O agente deve reconhecer a lacuna. Depois, impedir o acesso ao corpus e garantir que ele não recite um dado protegido a partir do cache. Avaliar separadamente respostas com acesso, sem acesso e sem modelo. Ainda é um teste de aceitação proposto para outro agente e equipamento.
