# Como o índice se saiu com perguntas de outros autores

ID: BPI-019 · 25/12/2026 · [Início](00-inicio.md) · [Série original](11-ensaio.md) · [Fichas](12-colecao.md) · [Reprodução base](14-reproduzir.md)

**A ordem entre os dois métodos mudou na cobertura dos três primeiros.** Trigramas e BM25 por ficha alcançaram respectivamente 23/24 e 22/24 na primeira série, depois 10/12 e 11/12 na segunda. Considerando só o primeiro lugar, houve empate em 21/24 na primeira série. O BM25 por ficha passou à frente na segunda, com 11/12 contra 9/12 dos trigramas. A observação sustenta manter uma referência textual simples e usar métodos auxiliares conforme a falha. Os resultados variam com o conjunto de perguntas.

## Como foi feita a verificação

Após o primeiro ensaio, três assistentes distintos receberam quatro referências públicas cada. Cada um formulou uma pergunta natural por artigo em português, sem citar título, autor, sigla do método ou ano na pergunta, e localizou o apoio na fonte pública. Eles não receberam o manuscrito das fichas, o gabarito anterior ou o código de busca. A associação com o artigo-alvo foi definida antes de consultar o índice. O código, os hiperparâmetros e as 30 fichas anteriores permaneceram inalterados.

O conjunto reduz o efeito de o mesmo redator formular as consultas e indexar o conteúdo. As perguntas foram motivadas pelos próprios artigos e não por uma amostra aleatória do uso real. São assistentes da mesma família, não três grupos humanos independentes. Só há uma origem-alvo por questão e nenhuma pergunta deliberadamente sem resposta. Outra ficha pode ser útil mesmo sem ser a fonte pedida. Não usar a segunda série como teste definitivo de generalização ou como avaliação de respostas geradas.

| Método | Primeiro | Entre três | MRR |
| --- | ---: | ---: | ---: |
| BM25 por ficha | 11/12 | 11/12 | 0,9333 |
| BM25 em janelas de 35 palavras | 9/12 | 11/12 | 0,8472 |
| Trigramas | 9/12 | 10/12 | 0,8153 |
| Fusão RRF das duas listas textuais | 10/12 | 11/12 | 0,8843 |

## Todas as posições

Menor é melhor. A coluna “Fonte” usa o identificador da [coleção de 30 fichas](12-colecao.md). T01–T04, T05–T08 e T09–T12 correspondem aos três blocos de verificação. Nenhuma pergunta foi substituída depois de conhecido o resultado.

| Caso | Pergunta | Fonte | Ficha | Janela | Trigrama | RRF |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| T01 | Sem retreinar o gerador, é possível atualizar respostas sobre líderes mundiais trocando apenas o índice consultado? | E01 | 1 | 1 | 1 | 1 |
| T02 | Quando os sistemas são avaliados em domínios diferentes dos usados no treinamento, uma busca lexical simples continua competitiva? | E03 | 5 | 6 | 12 | 9 |
| T03 | Ao comparar divisões de documentos por afinidade semântica com trechos de tamanho fixo, os ganhos justificam o custo adicional nas tarefas de recuperação e geração de respostas? | E05 | 1 | 1 | 1 | 1 |
| T04 | Mantendo a mesma pergunta e o mesmo conjunto de documentos, o desempenho muda quando o único trecho com a resposta é deslocado para o meio do contexto? | E07 | 1 | 2 | 1 | 1 |
| T05 | Como distinguir um contexto que apenas trata do assunto de outro que contém informação suficiente para responder à pergunta, mesmo sem conhecer a resposta correta? | E08 | 1 | 1 | 1 | 1 |
| T06 | Como avaliar separadamente se todas as afirmações de uma resposta estão sustentadas pelas citações e se alguma citação é irrelevante? | E09 | 1 | 1 | 1 | 1 |
| T07 | Como reduzir a repetição de erros de uma resposta inicial ao verificar seus fatos sem recorrer a ferramentas externas? | E11 | 1 | 1 | 1 | 1 |
| T08 | A revisão de uma resposta de raciocínio melhora a precisão quando o modelo não recebe nenhum sinal externo de que errou? | E12 | 1 | 2 | 1 | 1 |
| T09 | Como responder a perguntas sobre os temas de uma coleção inteira quando recuperar apenas trechos semelhantes à pergunta deixa de fora assuntos importantes? | E15 | 1 | 1 | 2 | 1 |
| T10 | Como buscar passagens com similaridade detalhada sem executar uma rede neural completa para cada par de pergunta e documento? | E16 | 1 | 1 | 5 | 2 |
| T11 | Como acelerar a busca aproximada de vetores semelhantes em coleções com grupos muito concentrados? | E17 | 1 | 1 | 1 | 1 |
| T12 | Como distinguir falhas de desenho, desencontro entre agentes e verificação insuficiente em sistemas com vários agentes? | E22 | 1 | 1 | 1 | 1 |

### Onde todos tropeçaram

Em **T02**, a consulta descreve uma busca por palavras em domínio diferente do treinamento. A [fonte-alvo é BEIR, tabela 2](https://arxiv.org/pdf/2104.08663#page=7). O BM25 por ficha devolveu E17, E23 e E29 no trio. A ficha E03 ficou em quinto. As janelas a colocaram em sexto, os trigramas em décimo segundo e RRF em nono. A fonte trata da questão, mas a formulação da consulta tem pouco vocabulário compartilhado com a síntese. Essa é uma hipótese para o erro. Para investigá-la, medir expansão de “busca lexical” para “BM25” e “fora do domínio” para “generalização” em outra série, mantendo as consultas originais.

Em **T10**, sobre comparar partes da pergunta e da passagem sem executar a rede inteira para cada par, os trigramas deixaram [ColBERT](https://arxiv.org/abs/2004.12832) em quinto. A busca por palavras o colocou em primeiro. O caso é uma regressão concreta que uma comparação apenas por médias esconderia.

**Conclusão operacional.** Aumentar o número de candidatos de 3 para 5 na busca por ficha alcançaria a fonte-alvo de T02 nesta rodada. Esse ajuste foi percebido depois da medição. Precisa ser avaliado em conjunto novo, incluindo distrações, custo de leitura e condições ausentes. Não mudar a série 1 nem promover um resultado por similaridade sem ler a prova.

## Reproduzir

Use a versão exata de `ensaio.py` em [14-reproduzir.md](14-reproduzir.md) e o arquivo [12-colecao.md](12-colecao.md). Revise o código abaixo. Salve-o em `transferencia.py` na mesma pasta do script original. Execute com `python -I -B -S -X utf8 transferencia.py` na pasta que contém as três entradas. O programa verifica os hashes do código e da coleção antes de importar o módulo local. SHA-256 deste segundo script em UTF-8, com LF e uma quebra final · `40b7af97c27b778f67da3bc5b2ef328e22b69398a0d07d7a6994f3443bf46edf`.

```python
"""Conjunto 2. Importação limitada ao ensaio de referência revisado."""
from pathlib import Path
import hashlib, sys, json
from math import fsum
p=Path(__file__).resolve().parent
for arquivo,esperado in [
    (p/"ensaio.py","ae073234cba477b06ee120f71cc015ee89e4a1d2d0e39983c293005d97735cc9"),
    (Path.cwd()/"12-colecao.md","5324014739c7fac0ef2e1d7b8ac0ab262ddca6d268885cfa1ad5e8113b981788")]:
    if arquivo.is_symlink() or not arquivo.is_file() or hashlib.sha256(arquivo.read_bytes()).hexdigest()!=esperado:
        raise ValueError("Fonte ou implementação mudou")
sys.path.insert(0,str(p))
from ensaio import fichas, ler, construir, metricas

consultas=[
  [
    "T01",
    "Sem retreinar o gerador, é possível atualizar respostas sobre líderes mundiais trocando apenas o índice consultado?",
    "E01"
  ],
  [
    "T02",
    "Quando os sistemas são avaliados em domínios diferentes dos usados no treinamento, uma busca lexical simples continua competitiva?",
    "E03"
  ],
  [
    "T03",
    "Ao comparar divisões de documentos por afinidade semântica com trechos de tamanho fixo, os ganhos justificam o custo adicional nas tarefas de recuperação e geração de respostas?",
    "E05"
  ],
  [
    "T04",
    "Mantendo a mesma pergunta e o mesmo conjunto de documentos, o desempenho muda quando o único trecho com a resposta é deslocado para o meio do contexto?",
    "E07"
  ],
  [
    "T05",
    "Como distinguir um contexto que apenas trata do assunto de outro que contém informação suficiente para responder à pergunta, mesmo sem conhecer a resposta correta?",
    "E08"
  ],
  [
    "T06",
    "Como avaliar separadamente se todas as afirmações de uma resposta estão sustentadas pelas citações e se alguma citação é irrelevante?",
    "E09"
  ],
  [
    "T07",
    "Como reduzir a repetição de erros de uma resposta inicial ao verificar seus fatos sem recorrer a ferramentas externas?",
    "E11"
  ],
  [
    "T08",
    "A revisão de uma resposta de raciocínio melhora a precisão quando o modelo não recebe nenhum sinal externo de que errou?",
    "E12"
  ],
  [
    "T09",
    "Como responder a perguntas sobre os temas de uma coleção inteira quando recuperar apenas trechos semelhantes à pergunta deixa de fora assuntos importantes?",
    "E15"
  ],
  [
    "T10",
    "Como buscar passagens com similaridade detalhada sem executar uma rede neural completa para cada par de pergunta e documento?",
    "E16"
  ],
  [
    "T11",
    "Como acelerar a busca aproximada de vetores semelhantes em coleções com grupos muito concentrados?",
    "E17"
  ],
  [
    "T12",
    "Como distinguir falhas de desenho, desencontro entre agentes e verificação insuficiente em sistemas com vários agentes?",
    "E22"
  ]
]
rotas=construir(fichas(ler("12-colecao.md")))
resultado={}
for nome,buscar in rotas.items():
    posicoes={}
    medidas=[]
    trios={}
    for indice,pergunta,alvo in consultas:
        ranking=buscar(pergunta)
        posicoes[indice]=ranking.index(alvo)+1 if alvo in ranking else None
        trios[indice]=ranking[:3]
        medidas.append(metricas(ranking,{alvo}))
    resultado[nome]={"top1":sum(r[0] for r in medidas),"top3":sum(r[1] for r in medidas),
                     "mrr":round(fsum(r[3] for r in medidas)/len(consultas),4),
                     "posicoes":posicoes,"trios":trios}
print(json.dumps(resultado,ensure_ascii=False,sort_keys=True))
```
