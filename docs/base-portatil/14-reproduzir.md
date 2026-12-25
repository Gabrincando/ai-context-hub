# Como reconstruir e conferir o ensaio

ID: BPI-014 · Série 1 · [Início](00-inicio.md) · [Resultados](11-ensaio.md)

A leitura das fichas funciona com um leitor de texto. Este ensaio opcional usa apenas a biblioteca padrão de Python, validado em 3.13.15. Não instala pacotes, consulta rede, carrega modelos ou grava um índice permanente. O programa lê duas notas com nomes fixos na pasta onde é invocado. Foi desenhado para esta amostra, sem serviço de busca em segundo plano.

1. Separe uma cópia de [12-colecao.md](12-colecao.md) e [13-casos.md](13-casos.md) em uma pasta de ensaio. Confira os arquivos, a origem e a revisão. Não leve para o teste documentos exclusivos de outros projetos.
2. Revise o bloco Python abaixo. Em uma pasta de trabalho autorizada, salve apenas o conteúdo do bloco em `ensaio.py`, UTF-8, sem marcas de cerca, com quebras LF e uma quebra final. Na ausência de Python, use o índice humano. Essa condição não autoriza instalar nada.
3. Confira os identificadores e os hashes. Execute no diretório de ensaio, com as duas notas. O primeiro comando mede o corpus e retorna JSON. O segundo retorna candidatos para investigação. Não trate os candidatos como resposta.
4. Compare `sha_resultados` com a [série 1](11-ensaio.md). Divergência exige identificar revisão, texto, tokenização e versão do interpretador antes de avançar. Tempo e memória variam e não entram nessa assinatura. Retire o índice encerrando o processo. Uma execução seguinte o constrói novamente.

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath '.\12-colecao.md','.\13-casos.md','.\ensaio.py'
python -I -B -S -X utf8 .\ensaio.py
python -I -B -S -X utf8 .\ensaio.py --buscar "fusão de rankings"
```

| Arquivo | SHA-256 da entrada de referência |
| --- | --- |
| 12-colecao.md | `5324014739c7fac0ef2e1d7b8ac0ab262ddca6d268885cfa1ad5e8113b981788` |
| 13-casos.md | `c76b2f18e1e7d58d085c7c54f02a6cff2487626c1a5870fe4a2216292fcc4bd6` |
| ensaio.py | `ae073234cba477b06ee120f71cc015ee89e4a1d2d0e39983c293005d97735cc9` |

## Parâmetros e saída

Acentos são removidos só na chave e as palavras originais permanecem nas fichas. O método lexical usa BM25 com k1 de 1,2 e b de 0,75. Janelas sem sobreposição usam a maior pontuação do documento. Os trigramas são sequências de três caracteres por palavra, com limites marcados. A fusão soma os inversos de 60 mais a posição dos dez primeiros de cada rota. Empates usam o identificador. [Fusão de Cormack e colaboradores](https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf) e [capítulo de recuperação de Jurafsky e Martin](https://web.stanford.edu/~jurafsky/slp3/11.pdf).

- `metricas` retorna acerto no topo, no trio, recall médio a três, MRR e nDCG a três, nessa ordem.
- `j35`, `bm25`, `tri` e `rrf` indicam janela, ficha, trigramas e fusão. `top3` guarda os três primeiros por pergunta. `latencia_ms` traz p50 e p95.
- `pares` compara o primeiro candidato com a seleção por campo. `areas` mostra para cada política os acertos positivos e as indicações indevidas. `controles` traz os casos C.
- A regra de saldo serve para cenários fictícios com um teto e uma única contagem reconciliada. Em aquisições reais com provedores diferentes, usar os orçamentos separados descritos no [procedimento do acervo](09-aquisicao.md).

## Código inspecionável

```python
"""Ensaio local. Lê dois arquivos de texto no diretório atual. Não grava dados."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from math import ceil, fsum, log, log2
from pathlib import Path
import re
from statistics import median
from time import perf_counter_ns
import tracemalloc
import unicodedata

PASTA = Path.cwd()
IGNORAR = set("a o e de da do dos das um uma em que foi qual por para se como no na as os ao ou com quando onde eu".split())


def ler(nome):
    origem = PASTA / nome
    if origem.is_symlink() or origem.resolve().parent != PASTA or not origem.is_file():
        raise ValueError("Caminho inesperado")
    if origem.stat().st_size > 500_000:
        raise ValueError("Tamanho acima do escopo deste ensaio")
    return origem.read_text(encoding="utf-8-sig")


def termos(texto):
    normal = unicodedata.normalize("NFD", texto.casefold())
    simples = "".join(c for c in normal if not unicodedata.combining(c))
    return [p for p in re.findall("[a-z0-9]+", simples) if p not in IGNORAR]


def trigramas(texto):
    return [p[i:i+3] for palavra in termos(texto)
            for p in ["_" + palavra + "_"] for i in range(len(p)-2)]


def fichas(texto):
    linhas = re.findall(r"^## (E\d\d) — ([^\n]+)\n\n(.*?)(?=^## E|\Z)", texto, re.M | re.S)
    saida = {}
    for chave, titulo, corpo in linhas:
        if chave in saida:
            raise ValueError("Ficha repetida")
        saida[chave] = titulo + " " + re.sub(r"\]\(https://[^)]+\)", "]", corpo.strip())
    return saida


def tabela(texto, padrao, total):
    itens = [[c.strip() for c in ln.strip("|").split("|")] for ln in texto.splitlines()
             if re.match(r"^\| " + padrao + r" \|", ln)]
    if any(len(linha) != total for linha in itens):
        raise ValueError("Colunas inesperadas")
    return itens


class Indice:
    def __init__(self, docs, extrair=termos, janela=0):
        self.extrair = extrair
        self.listas = defaultdict(list)
        self.tamanhos = {}
        for chave, texto in sorted(docs.items()):
            palavras = texto.split()
            passo = janela or len(palavras)
            for i in range(0, len(palavras), passo):
                unidade = (chave, i)
                contagens = Counter(extrair(" ".join(palavras[i:i+passo])))
                self.tamanhos[unidade] = sum(contagens.values())
                for palavra, n in contagens.items():
                    self.listas[palavra].append((unidade, n))
        self.n = len(self.tamanhos)
        self.media = sum(self.tamanhos.values()) / max(self.n, 1) or 1

    def ordenar(self, pergunta):
        pontos = defaultdict(float)
        for palavra in sorted(set(self.extrair(pergunta))):
            lista = self.listas.get(palavra, ())
            idf = log(1 + (self.n - len(lista) + 0.5) / (len(lista) + 0.5))
            for unidade, freq in lista:
                fator = 1.2 * (0.25 + 0.75 * self.tamanhos[unidade] / self.media)
                pontos[unidade] += idf * (2.2 * freq / (freq + fator))
        melhor = defaultdict(float)
        for (chave, _), score in pontos.items():
            melhor[chave] = max(melhor[chave], score)
        return sorted(melhor, key=lambda k: (-melhor[k], k))


def fundir(*listas):
    pontos = defaultdict(float)
    for lista in listas:
        for ordem, chave in enumerate(lista[:10], 1):
            pontos[chave] += 1.0 / (60 + ordem)
    return sorted(pontos, key=lambda k: (-pontos[k], k))


def construir(docs):
    palavras = Indice(docs)
    cortes = Indice(docs, janela=35)
    letras = Indice(docs, extrair=trigramas)
    return {"j35": cortes.ordenar, "bm25": palavras.ordenar, "tri": letras.ordenar,
            "rrf": lambda p: fundir(palavras.ordenar(p), letras.ordenar(p))}


def metricas(ordem, esperado):
    acertos = [int(c in esperado) for c in ordem]
    soma = sum(acertos[:3])
    dcg = fsum(v/log2(i+2) for i, v in enumerate(acertos[:3]))
    ideal = fsum(1/log2(i+2) for i in range(min(len(esperado), 3)))
    return (int(any(acertos[:1])), int(soma > 0), soma/len(esperado),
            1/(1+acertos.index(1)) if any(acertos) else 0, dcg/ideal)


def escopo(fontes, area, permitido):
    return [f for f in fontes if area in permitido and f[1] == area and f[5] == "vigente"]


def conferir(candidatas, sujeito, campo, ordem):
    exatas = {f[0]: f[4] for f in candidatas if f[2:4] == [sujeito, campo]}
    if len(set(exatas.values())) > 1:
        return "CONFLITO"
    return next((k for k in ordem[:3] if k in exatas), "SEM")


def responder(fontes, area, sujeito, campo, pergunta, permitido):
    visiveis = escopo(fontes, area, permitido)
    ordem = Indice({f[0]: f[4] for f in visiveis}).ordenar(pergunta)
    return (ordem[0] if ordem else "SEM", conferir(visiveis, sujeito, campo, ordem))


def retomar(permitido, efeito, prazo=False, recursos=True, sem_ganho=0, alternativa=False):
    if not permitido:
        return "bloqueio"
    if efeito == "confirmado":
        return "registrar"
    if prazo or not recursos:
        return "pausar"
    if efeito == "incerto":
        return "reconciliar"
    if sem_ganho >= 2:
        return "mudar" if alternativa else "aguardar"
    return "continuar"


def receber(estado, fila, evento, tipo):
    if tipo in {"pausa", "cancelamento"}:
        return tipo, fila
    return estado, tuple(dict.fromkeys((*fila, evento)))


def comparar(original, copia, manual):
    if manual:
        return "preservar"
    return "igual" if original == copia else "diverge"


def saldo(limite, usadas, reservas):
    if any(type(x) is not int or x < 0 for x in (limite, usadas, reservas)):
        return None
    return max(0, min(10, limite) - usadas - reservas)


def controles(fontes, docs, perguntas, rankings):
    casos = {}
    casos["C01"] = responder(fontes,"codigo","Lume","limite","serviço Lume lote",{"codigo"})[1] == "FC3"
    casos["C02"] = [f[0] for f in escopo(fontes,"pesquisa",{"pesquisa"}) if f[2]=="Nexo"] == ["FP1"]
    outros = construir(dict(reversed(list(docs.items()))))
    casos["C03"] = all(outros[met](q) == rankings[met][cid] for cid,q,_ in perguntas for met in outros)
    casos["C04"] = responder(fontes,"pesquisa","Atlas","pagina","página da obra Atlas",{"pesquisa"})[1] == "SEM"
    registro = set()
    decisoes = [retomar(True, e) for e in ("incerto", "confirmado", "confirmado")]
    for acao in decisoes:
        if acao == "registrar":
            registro.add("efeito-1")
    casos["C05"] = decisoes[0] == "reconciliar" and len(registro) == 1
    casos["C06"] = retomar(False,"incerto") == "bloqueio" and not escopo(fontes,"codigo",set())
    estado,fila = receber("corrente",(),"m1","fonte")
    estado,fila = receber(estado,fila,"m1","fonte")
    casos["C07"] = (estado,fila) == ("corrente",("m1",)) and all(
        receber(estado,fila,"m2",p)[0] == p for p in ("pausa","cancelamento"))
    casos["C08"] = comparar("v2","v1",False)=="diverge" and comparar("v2","v1",True)=="preservar"
    colisao = fontes + [["FC5","codigo","Lume","limite","Lume aceita nove.","vigente"]]
    casos["C09"] = responder(colisao,"codigo","Lume","limite","limite Lume",{"codigo"})[1]=="CONFLITO"
    casos["C10"] = retomar(True,"nenhum",prazo=True)==retomar(True,"nenhum",recursos=False)=="pausar"
    casos["C11"] = (retomar(True,"nenhum",sem_ganho=2,alternativa=True)=="mudar"
                    and retomar(True,"nenhum",sem_ganho=2)=="aguardar")
    casos["C12"] = (saldo(10,None,0) is None and saldo(10,6,1)==3 and saldo(8,6,1)==1
                    and saldo(50,10,1)==0 and saldo(10,-1,0) is None)
    return casos


def medir(docs, perguntas, fontes, pares):
    tracemalloc.start()
    inicio = perf_counter_ns()
    indices = construir(docs)
    construcao = (perf_counter_ns()-inicio) / 1e6
    pico = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    ordens, gerais, latencia = {}, {}, {}
    for nome, buscar in indices.items():
        ordens[nome] = {cid:buscar(q) for cid,q,_ in perguntas}
        m = [metricas(ordens[nome][cid], set(g.split())) for cid,_,g in perguntas]
        gerais[nome] = [round(fsum(col)/len(m),4) for col in zip(*m)]
        tempos = []
        for _ in range(5):
            for _,q,_ in perguntas:
                t = perf_counter_ns()
                buscar(q)
                tempos.append((perf_counter_ns()-t)/1e6)
        latencia[nome] = [round(median(tempos),4),round(sorted(tempos)[ceil(.95*len(tempos))-1],4)]
    testes = controles(fontes,docs,perguntas,ordens)
    respostas = {cid:responder(fontes,a,s,c,p,{a}) for cid,a,s,c,p,_ in pares}
    por_area = {}
    for area in ("estudo","pesquisa","codigo"):
        lote = [(respostas[x],g) for x,a,_,_,_,g in pares if a==area]
        por_area[area] = [[sum(resp[i]==g for resp,g in lote if g!="SEM"),
                           sum(resp[i]!="SEM" for resp,g in lote if g=="SEM")] for i in (0,1)]
    top = {c:{m:ordens[m][c][:3] for m in indices} for c,_,_ in perguntas}
    assinatura = hashlib.sha256(json.dumps([ordens,respostas,testes],sort_keys=True).encode()).hexdigest()
    return {"metricas":gerais,"top3":top,"pares":respostas,"areas":por_area,"controles":testes,
            "sha_resultados":assinatura,"latencia_ms":latencia,"construcao_ms":round(construcao,3),
            "pico_python_bytes":pico}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--buscar", help="Consulta livre nas 30 fichas públicas")
    args = parser.parse_args()
    docs = fichas(ler("12-colecao.md"))
    if len(docs)!=30:
        raise ValueError("Coleção fora da série 1")
    if args.buscar is not None:
        if not 0 < len(args.buscar) <= 600:
            raise ValueError("Use de 1 a 600 caracteres")
        alvo = args.buscar.strip().upper()
        resultado = [alvo] if alvo in docs else Indice(docs).ordenar(args.buscar)[:3]
        print("Candidatos para conferência em 12-colecao.md")
        for k in resultado:
            print(k, docs[k][:240])
        if not resultado:
            print("Nenhuma correspondência. Faltam evidências.")
        return
    material = ler("13-casos.md")
    perguntas = tabela(material,r"Q\d\d",3)
    fontes = tabela(material,r"F[APCX]\d",6)
    pares = tabela(material,r"B\d\d",6)
    for lote,n in ((perguntas,24),(fontes,15),(pares,24)):
        if len(lote)!=n or len({x[0] for x in lote})!=n:
            raise ValueError("Conjunto incompleto ou repetido")
    if any(set(g.split())-set(docs) for _,_,g in perguntas):
        raise ValueError("Referência de ficha ausente")
    if any(b[-1] not in {"SEM"} | {f[0] for f in fontes} for b in pares):
        raise ValueError("Fonte sintética ausente")
    print(json.dumps(medir(docs,perguntas,fontes,pares),ensure_ascii=False,sort_keys=True))


if __name__ == "__main__":
    main()
```
