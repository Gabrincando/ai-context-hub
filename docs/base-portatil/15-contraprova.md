# Onde o primeiro ensaio falha

ID: BPI-015 · Complemento ao [ensaio da série 1](11-ensaio.md) · [Início](00-inicio.md) · [Forma de verificar](04-verificacao.md)

## A mesma pergunta com o campo errado

**Caso B18.** O ensaio da função Brisa só mostrou a entrada cinco. Perguntei sobre a entrada zero, mas entreguei ao filtro o campo genérico “saída”. O protótipo aceitou FC1 como resposta. Ao representar corretamente “saída para zero”, ele recusou. Não mudei a pergunta ou a evidência entre as tentativas.

| O dado que o filtro recebeu | O que ele indicou | Julgamento |
| --- | --- | --- |
| Sujeito Brisa, campo genérico de saída | FC1 | Indevido. A condição de entrada foi perdida. |
| Sujeito Brisa, saída condicionada a zero | SEM | Correto. O comportamento para zero não foi medido. |

**Consequência.** Os doze pares iniciais mediam a aplicação de um filtro que recebia uma especificação previamente correta. Não mediam a interpretação dos termos da pergunta. Antes de selecionar uma resposta, conferir a preservação das condições da consulta e exigir correspondência com o trecho. Um campo “saída” bem rotulado ainda pode estar incompleto.

**Resposta aceitável para B18.** “O registro FC1 informa que cinco devolveu dez. Não há teste para zero. O valor para zero permanece desconhecido.” Não inferir uma fórmula a partir de um par.

## Troca real da implementação textual

Reconstruí o índice sobre as mesmas 30 fichas em SQLite 3.50.4 com FTS5 em memória, sem extensões externas. Usei as mesmas chaves normalizadas, a mesma lista de palavras excluídas e a união dos termos da consulta. O [manual do FTS5](https://www.sqlite.org/fts5.html#the_bm25_function) orienta ordenar a pontuação BM25 em ordem crescente nesse mecanismo.

| Comparação | Resultado observado |
| --- | --- |
| Primeiro resultado do SQLite frente ao BM25 em Python | Igual nas 24 consultas. Esse número é concordância, inclusive quando ambos erram. |
| Acertos do SQLite | 21/24 no topo e 22/24 com alguma ficha esperada no trio. |
| Três primeiros, em ordem | Mesmos identificadores em 22/24. O terceiro mudou em Q07 e Q20. |
| Recall médio a três, MRR e nDCG a três | 0,8958 · 0,8889 · 0,8797. |
| Repetição do ensaio principal | Mesma assinatura determinística, apesar da variação no tempo e no consumo de memória. |

Duas implementações do mesmo princípio concordaram no topo e divergiram abaixo. Um contrato de troca deve cobrar evidência, acesso e comportamento útil. A igualdade exata de bytes serve para cópias do mesmo documento. Rankings de algoritmos distintos exigem métricas e inspeção das divergências.

## Reformular a pergunta que falhou

Em Q11 nenhuma das quatro rotas originais incluiu E11 no trio. Depois de ver a falha e o gabarito, pesquisei “verificação independente sem se ancorar no rascunho”. O SQLite devolveu E11, E12 e E20. A reformulação usou vocabulário conhecido da ficha. É uma demonstração exploratória. O placar das 24 perguntas permanece intacto.

Para uma comparação cega, selecionar perguntas antes de ver as fichas, gerar uma paráfrase sem acesso ao gabarito, preservar condicionantes e limitar chamadas. Comparar a lista original e a fundida por cobertura, custo e falsos apoios. [Ma e colaboradores, EMNLP 2023](https://aclanthology.org/2023.emnlp-main.322/) estudaram reescrita de consulta em uma arquitetura específica. A paráfrase manual deste ensaio não reproduz o método treinado.

## Reprodução isolada

Em uma cópia do [programa revisado](14-reproduzir.md), mantenha o código original e acrescente o bloco seguinte ao final, fora da função principal. Salve como `contraprova.py` e leia previamente. Rode `python -I -B -S -X utf8 contraprova.py` no diretório com as duas notas de teste. A primeira linha JSON é a repetição da série 1 e a segunda contém a troca. Se a compilação de SQLite não oferecer FTS5, registre a falta. O ensaio principal continua disponível.

```python
"""Segundo ensaio. Acrescentar ao fim da cópia de ensaio.py após a guarda main."""
import sqlite3


def ensaio_troca():
    docs = fichas(ler("12-colecao.md"))
    casos = ler("13-casos.md")
    q = tabela(casos,r"Q\d\d",3)
    fontes = tabela(casos,r"F[APCX]\d",6)
    base = Indice(docs)
    with sqlite3.connect(":memory:") as db:
        db.execute("PRAGMA temp_store=MEMORY")
        db.execute("CREATE VIRTUAL TABLE itens USING fts5(id UNINDEXED, texto, tokenize='unicode61')")
        db.executemany("INSERT INTO itens(id,texto) VALUES (?,?)",
                       [(i," ".join(termos(t))) for i,t in sorted(docs.items())])

        def consultar(p):
            exp = " OR ".join('"'+t+'"' for t in sorted(set(termos(p))))
            if not exp:
                return []
            sql = "SELECT id FROM itens WHERE itens MATCH ? ORDER BY bm25(itens),id"
            return [r[0] for r in db.execute(sql,(exp,))]

        ordem = {cid:consultar(p) for cid,p,_ in q}
        medidas = [metricas(ordem[k],set(g.split())) for k,_,g in q]
        trocas = [k for k,p,_ in q if ordem[k][:1] != base.ordenar(p)[:1]]
        trio = {k:ordem[k][:3] for k,_,_ in q}
        revisao = consultar("verificação independente sem se ancorar no rascunho")[:3]
    db.close()
    exemplo = "O que a função Brisa devolve para a entrada zero?"
    campo_vago = responder(fontes,"codigo","Brisa","saida",exemplo,{"codigo"})[1]
    escopo_correto = responder(fontes,"codigo","Brisa","saida_zero",exemplo,{"codigo"})[1]
    resultado = {"versao":sqlite3.sqlite_version, "trios_sqlite":trio, "primeiro_diferente":trocas,
                 "metricas_sqlite":[round(fsum(v)/len(q),4) for v in zip(*medidas)],
                 "exploratorio_q11":revisao, "controle_campo":[campo_vago,escopo_correto]}
    print(json.dumps(resultado,ensure_ascii=False,sort_keys=True))


ensaio_troca()
```
