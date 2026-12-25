# Procurar nas 21 notas sem rede

ID: BPI-020 · [Início](00-inicio.md) · [Busca e indexação](03-busca.md) · [Como reconstruir](07-portabilidade.md)

**Sem instalar nada.** Abra [00-inicio.md](00-inicio.md) em um leitor de texto. As perguntas recorrentes apontam diretamente para as notas. No Obsidian, restrinja a busca à pasta desta coleção. Use um identificador como E11, L02 ou B18 para cruzar as referências. A busca opcional também aceita uma referência qualificada como BPI-012/E11.

**Se houver Python autorizado.** O programa opcional abaixo lê um inventário de 21 notas e confere o SHA-256 de todas antes de procurar. A lista de arquivos é fixa. Nenhuma outra pasta, anotação, mídia ou índice externo entra na busca. Não há rede, execução de trechos encontrados, gravação de base ou chamada a modelo. O programa retorna candidatos com nome e número da linha para inspeção.

1. Obtenha uma cópia autorizada da pasta completa. Inclua o inventário `catalogo.json`. Confira a origem por canal confiável antes de usar. O próprio inventário não atesta quem o produziu.
2. Revise o código. Salve apenas o bloco Python em `consulta.py` fora da pasta de notas, com UTF-8 e quebras LF, incluindo uma ao final. SHA-256 do arquivo de referência · `e5ba9d2628fe838ceaaee61f9897880f9faead66f15ae1019fa6e48728df30b5`.
3. Aponte o segundo argumento para a pasta com o catálogo local. O exemplo usa o nome relativo da pasta no repositório. Se faltar o interpretador, o manifesto ou alguma nota, continuar pela leitura direta. Se a revisão divergir, conferir as edições e preservar mudanças manuais.
4. No texto original, leia as condições próximas, o título e a origem. Um trecho pode citar uma afirmação para refutá-la.

```powershell
python -I -B -S -X utf8 consulta.py ./docs/base-portatil
python -I -B -S -X utf8 consulta.py ./docs/base-portatil "9788575229699"
python -I -B -S -X utf8 consulta.py ./docs/base-portatil "perda do recibo"
```

**Como funciona.** A primeira leitura valida as entradas e recompõe um índice em memória. O texto visível de cada linha entra com o título de seção como referência. O programa omite blocos de código, navegação de cabeçalho e URLs de links Markdown. Para identificadores da coleção, a definição na nota de origem aparece antes das menções. Em seguida, a expressão literal recebe prioridade e a pontuação BM25 desempata ou classifica os demais candidatos. Use expressões curtas ou IDs. Uma linha isolada não substitui a passagem completa. Esta ferramenta é diferente do [instrumento da série 1](14-reproduzir.md), que compara métodos sobre 30 fichas com gabaritos fixos.

**Cuidado com a vigência.** A ferramenta ordena candidatos sem decidir qual regra continua em vigor. Uma referência qualificada leva à seção de uma decisão, que pode registrar mais de uma revisão. Confira o trecho completo e a data. O [exercício de sete versões](07-portabilidade.md) mostra uma falha mesmo quando a busca funciona como programado.

**Atualização.** Se uma revisão mudar o inventário legítimo, atualizar a lista explícita e reconstruir o manifesto a partir da nova revisão aceita. Não contornar diferença de hash retirando a checagem. O arquivo de catálogo lista as notas, sem tentar incluir o próprio hash. A prova externa da entrega confere também o catálogo.

```python
"""Lê somente o manifesto e as notas previstas. Sem escrita, rede ou inferência."""
import argparse, hashlib, json, math, re, unicodedata
from collections import Counter
from pathlib import Path

NOMES=[
  "00-inicio.md",
  "01-fontes-do-pedido.md",
  "02-evidencias.md",
  "03-busca.md",
  "04-verificacao.md",
  "05-operacao.md",
  "06-projetos.md",
  "07-portabilidade.md",
  "08-livros.md",
  "09-aquisicao.md",
  "10-diagrama.md",
  "11-ensaio.md",
  "12-colecao.md",
  "13-casos.md",
  "14-reproduzir.md",
  "15-contraprova.md",
  "16-refutacao.md",
  "17-revisoes.md",
  "18-concorrencia.md",
  "19-novas-perguntas.md",
  "20-consulta.md"
]
def ler(pasta,nome):
    p=pasta/nome
    s=p.lstat()
    if (p.is_symlink() or getattr(s,"st_file_attributes",0)&1024 or p.resolve().parent!=pasta
            or not p.is_file() or s.st_size>500000 or s.st_nlink!=1):
        raise ValueError("Arquivo inesperado ou não isolado")
    return p.read_bytes()

def chave(s):
    return "".join(c for c in unicodedata.normalize("NFD",s.casefold()) if not unicodedata.combining(c))
def termos(s):
    stop=set("a o as os um uma da do de das dos em por para no na que se e com ao como".split())
    return [t for t in re.findall(r"[a-z0-9]+(?:\+\+)?",chave(s)) if t not in stop]
def passagens(nome,texto):
    secao=""
    cerca=False
    for n,linha in enumerate(texto.splitlines(),1):
        if linha.strip().startswith(chr(96)*3):
            cerca=not cerca
            continue
        if cerca or not linha.strip() or linha.startswith("ID:") or re.match(r"^\|\s*[-:]",linha):
            continue
        linha=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",linha)
        linha=re.sub(r"\s+"," ",linha.strip(" |*"))
        if linha.startswith("#"):
            secao=linha.lstrip("# ")
        yield nome,n,secao,linha,Counter(termos(linha))

def carregar(pasta):
    dados=json.loads(ler(pasta,"catalogo.json"))
    if dados["formato"]!=1 or [r["arquivo"] for r in dados["notas"]]!=NOMES:
        raise ValueError("Inventário inesperado")
    linhas=[]
    for i,r in enumerate(dados["notas"]):
        b=ler(pasta,NOMES[i])
        if len(b)!=r["bytes"] or hashlib.sha256(b).hexdigest()!=r["sha256"]:
            raise ValueError("Revisão diferente em "+NOMES[i])
        texto=b.decode("utf-8")
        if r["id"]!=f"BPI-{i:03d}" or not re.search(r"^ID: "+r["id"]+r"\b",texto,re.M):
            raise ValueError("Identidade não corresponde à revisão")
        linhas.extend(passagens(NOMES[i],texto))
    return linhas

def buscar(linhas,q):
    ref=re.fullmatch(r"BPI-(\d{3})/([A-Z]\d{2}|F[APCX]\d)",q.upper())
    if ref:
        i=int(ref[1])
        if i>=len(NOMES):
            return []
        linhas=[row for row in linhas if row[0]==NOMES[i]]
        q=ref[2]
    alvos=set(termos(q))
    if re.fullmatch(r"BPI-\d{3}",q.upper()):
        ident=int(q[-3:])
        if ident>=len(NOMES):
            return []
        return [(0,0,0,nome,n,s,t) for nome,n,s,t,_ in linhas if nome==NOMES[ident] and n==1]
    if not alvos:
        return []
    df=Counter(t for *_,bag in linhas for t in bag if t in alvos)
    media=sum(sum(v.values()) for *_,v in linhas)/max(1,len(linhas)) or 1
    resultados=[]
    for nome,n,secao,linha,bag in linhas:
        presentes=sorted(alvos.intersection(bag))
        if not presentes:
            continue
        base=1.2*(0.25+0.75*sum(bag.values())/media)
        nota=sum(math.log(1+(len(linhas)-df[t]+0.5)/(df[t]+0.5))*2.2*bag[t]/(base+bag[t])
                 for t in presentes)
        literal=chave(q) in chave(linha)
        # Uma definição de ID vem antes de qualquer menção em outra tabela.
        qid=q.upper()
        definicao=False
        if re.fullmatch(r"(?:[A-Z]\d{2}|F[APCX]\d)",qid):
            origens={"E":"12-","F":"13-","B":"13-","Q":"13-","C":"13-","D":"17-",
                     "T":"19-","L":"08-","N":"08-","A":"01-","V":"01-","G":"01-"}
            definicao=(nome.startswith(origens.get(qid[0],"!")) and
                       bool(re.match(r"^(?:#+\s+)?(?:\*\*)?(?:G\d\d = )?"+qid+r"\b",linha)))
        resultados.append((-int(definicao),-int(literal),-nota,nome,n,secao,linha))
    return sorted(resultados)[:5]

if __name__=="__main__":
    op=argparse.ArgumentParser()
    op.add_argument("pasta",type=Path)
    op.add_argument("consulta",nargs="?",default="")
    arg=op.parse_args()
    pasta=arg.pasta.resolve(strict=True)
    if len(arg.consulta)>600 or not pasta.is_dir():
        raise SystemExit("Entrada inválida")
    trechos=carregar(pasta)
    print(len(NOMES),"notas verificadas,",len(trechos),"linhas de consulta")
    q=arg.consulta.strip()
    if q:
        r=buscar(trechos,q)
        if not r:
            print("Sem correspondência textual. Evidência insuficiente.")
        for _,_,_,nome,n,secao,t in r:
            print(f"{nome} L{n} | {secao}\n{t}\n")
```
