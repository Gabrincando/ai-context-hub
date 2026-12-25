# Quando dois agentes veem o mesmo recibo ausente

ID: BPI-018 · [Início](00-inicio.md) · [Ensaio anterior](16-refutacao.md) · [Operação](05-operacao.md) · [Projeto e fila](06-projetos.md)

O terceiro parecer destacou dois riscos. Uma frase alheia ao caso fazia o verificador se recusar a responder. Dois responsáveis podiam decidir escrever simultaneamente após observar a falta de recibo. Esta extensão mede os dois casos em condições controladas.

## Concorrência real em um arquivo local de teste

**Cenário.** Um efeito já existe. Duas threads abrem conexões independentes com SQLite 3.50.4, conferem que ainda não há recibo e se encontram numa barreira. As duas tentam reconciliar a mesma intenção. Cada uma usa `BEGIN IMMEDIATE` e repete a conferência dentro da transação. A intenção identifica o pedido, o recibo possui chave única e a tabela de efeitos admite duplicação.

**Resultado observado em 25/12/2026.** Duas tentativas de reconciliação. Uma inserção de recibo concluída. A outra conexão reconheceu a confirmação. Na releitura, havia exatamente um recibo para A. A lista de efeitos ficou idêntica à inicial, incluindo dois efeitos propositalmente repetidos para B. Nenhum novo efeito externo foi simulado nessa etapa. A contagem de inserções vem dos retornos das transações bem-sucedidas, com conferência independente das linhas. Uma exceção inesperada quebraria o teste.

| Observação na retomada | Decisão testada | Conduta proposta para o sistema |
| --- | --- | --- |
| Dois efeitos para a mesma chave | Múltiplo | Preservar ambos, interromper e investigar. Sem compensação automática. |
| Um efeito com conteúdo diferente | Divergente | Separar a evidência e revisar a identidade do pedido. |
| Consulta válida sem linha | Não observado | Manter o estado incerto se houver atraso possível. Não liberar uma segunda tentativa pela ausência isolada. |
| Mesma chave para outro conteúdo pretendido | Intenção divergente | Bloquear o reaproveitamento da chave. |
| Permissão revogada | Bloqueado | Nenhuma consulta à tabela protegida. |
| Destino não consultável | Inacessível | Manter a reserva e aguardar condição de retomada. |
| Efeito único compatível e recibo ausente | Confirmado | Registrar uma vez e reler. |
| Efeito compatível e recibo existente | Já registrado | Retornar o comprovante existente. |

A [documentação de transações](https://www.sqlite.org/lang_transaction.html) e a de [isolamento do SQLite](https://www.sqlite.org/isolation.html) explicam a serialização dos escritores. O bloqueio local não envolve uma API remota. Não manter uma transação aberta durante rede, interação humana ou inferência. Em produção, um serviço externo precisa oferecer confirmação consultável ou idempotência compatível. Sem isso, manter o efeito como desconhecido. A amostra não mede contenção sob carga, compartilhamento em rede, falha entre máquinas, concorrência entre provedores, perda de energia ou mudança de permissão durante a escrita.

## Pausas e fila após reabrir o banco

Uma marca de vídeo já estava concluída e duas frentes tinham pausa própria. Uma nova marca chegou, a conexão foi fechada e, ao reabrir, a mesma marca foi reenviada. A segunda inserção ficou sem efeito. Enquanto as duas pausas estavam vigentes, nenhuma marca avançou. A pesquisa foi retomada e a conexão fechada novamente. Uma nova conexão consumiu somente a marca pendente. A mídia continuou pausada. Este cenário demonstra persistência de linhas entre conexões. Ainda falta verificar a recuperação por outro processo ou equipamento com permissões próprias.

## Informação irrelevante pode provocar uma recusa indevida

O verificador anterior tratava todo trecho fora da gramática como incerteza. Para a pergunta sobre Brisa com entrada cinco, acrescentar “O manual foi revisado ontem” ao resultado correto fazia a resposta desaparecer. Esta versão só descarta um trecho se reconhecer explicitamente um caso fora do escopo. Uma correção menos clara permanece em revisão.

| Ensaio | Resultado |
| --- | --- |
| Valor 10 e data irrelevante de revisão | Mantém 10. |
| Valor 10 e observação para outra entrada | Mantém 10. |
| Valor 10 e uma frase não reconhecida sobre uma repetição | Sinaliza que não compreendeu. |
| Valores 10 e 11 para a mesma condição, mais a data | Sinaliza conflito. |
| Afirmação e negação do 10 | Sinaliza conflito. |
| Apenas a data | Sem evidência. |
| Data seguida por uma correção na mesma frase | Sinaliza que não compreendeu. |
| Negação do 10 e a data | Mantém apenas a exclusão. |

Os oito casos coincidiram com o gabarito em ambas as ordens. A lista de exclusões foi construída para esta gramática. Ela não resolve correferências, como “ela”, nem afirma que uma data seja irrelevante para qualquer pergunta. Em um corpus real, se a versão ou a vigência estiver em causa, a data poderá mudar a conclusão. A próxima avaliação deve ser inédita e independente.

## Reprodução opcional

Revise o código antes do uso. Em pasta privada de ensaio fora do cofre, salve como `concorrencia.py`, UTF-8 e quebras LF com uma quebra final. Use `python -I -B -S -X utf8 concorrencia.py`. Testado com Python 3.13.15. Cria e retira somente o banco temporário identificado por este teste. Nenhum serviço permanece ativo. SHA-256 do código testado · `3ff11922d54766d33146c3cb771266b53af3dcef6b90695f1017ba491410f6fe`.

```python
"""Dois concorrentes locais, evidência restrita e fila após reabrir. Sem rede ou modelo."""
import os, re, sqlite3, tempfile, threading, json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def verificar(ok):
    if not ok:
        raise AssertionError("revisar simulação")

# Escopo fixo da microgramática. Nunca eliminar por mera falta de sobreposição lexical.
def julgar(textos):
    positivos, negativos, descartes, duvidas = set(), set(), [], []
    for s in textos:
        if re.fullmatch(r"O manual foi revisado (ontem|hoje)\.",s):
            descartes.append(s)
            continue
        m=re.fullmatch(r"Com a entrada (zero|cinco), a função (Brisa|Eco) (não )?devolveu (dez|onze)\.",s)
        if not m:
            duvidas.append(s)
        elif m[1]!="cinco" or m[2]!="Brisa":
            descartes.append(s)
        else:
            (negativos if m[3] else positivos).add(m[4])
    if len(positivos)>1 or positivos & negativos:
        r="conflito"
    elif duvidas:
        r="não interpretado"
    elif positivos:
        r=min(positivos)
    elif negativos:
        r="exclusão"
    else:
        r="ausente"
    return (r,len(descartes),len(duvidas))

a="Com a entrada cinco, a função Brisa devolveu dez."
m="O manual foi revisado ontem."
b=a.replace("dez","onze")
evidencias=[
    ([a,m],("dez",1,0)),([a,a.replace("cinco","zero")],("dez",1,0)),
    ([a,"Na repetição, ela retornou 11."],("não interpretado",0,1)),
    ([a,b,m],("conflito",1,0)),([a,a.replace("devolveu","não devolveu")],("conflito",0,0)),
    ([m],("ausente",1,0)),([a,"O manual foi revisado ontem e corrige o valor."],("não interpretado",0,1)),
    ([a.replace("devolveu","não devolveu"),m],("exclusão",1,0))]
for docs,esperado in evidencias:
    verificar(julgar(docs)==julgar(docs[::-1])==esperado)

# A intenção e o destino fictício estão em tabelas distintas no mesmo arquivo local.
pasta=Path.cwd().resolve(strict=True)
fd,nome=tempfile.mkstemp(prefix="teste-bpi-",suffix=".sqlite",dir=pasta)
os.close(fd)
p=Path(nome)
inode=p.lstat().st_ino
def conferir():
    verificar(p.resolve(strict=True).parent==pasta and not p.is_symlink()
              and p.lstat().st_ino==inode and p.lstat().st_nlink==1)
def conectar():
    conferir()
    return sqlite3.connect(p,timeout=5,isolation_level=None)
c=conectar()
c.executescript("""
CREATE TABLE objetivo(k TEXT PRIMARY KEY, dado TEXT NOT NULL);
CREATE TABLE efeito(k TEXT, dado TEXT);
CREATE TABLE recibo(k TEXT PRIMARY KEY, dado TEXT NOT NULL);
CREATE TABLE fila(area TEXT, fonte TEXT, marca INTEGER, lida INTEGER DEFAULT 0,
PRIMARY KEY(area,fonte,marca));
CREATE TABLE pausas(area TEXT PRIMARY KEY);
INSERT INTO objetivo VALUES ('a','A'), ('b','B'), ('c','C'), ('d','D');
INSERT INTO efeito VALUES ('a','A'), ('b','B'), ('b','B'), ('c','X');
INSERT INTO fila VALUES('pesquisa','V02',0,1), ('midia','obra',1,0);
INSERT INTO pausas VALUES ('midia'), ('pesquisa');
""")
def adicionar(c):
    return c.execute("INSERT INTO fila(area,fonte,marca) VALUES('pesquisa','V02',490) "
                     "ON CONFLICT(area,fonte,marca) DO NOTHING").rowcount
verificar(adicionar(c)==1)
c.close()
def avancar(c):
    return c.execute("UPDATE fila SET lida=1 WHERE lida=0 AND area NOT IN "
                     "(SELECT area FROM pausas)").rowcount
c=conectar()
verificar(adicionar(c)==0 and avancar(c)==0)
c.execute("DELETE FROM pausas WHERE area='pesquisa'")
c.close()
c=conectar()
verificar(avancar(c)==1 and avancar(c)==0)
verificar(c.execute("SELECT area,marca,lida FROM fila ORDER BY area,marca").fetchall()
          ==[("midia",1,0),("pesquisa",0,1),("pesquisa",490,1)])
c.close()

def reconciliar(k,dado,barreira=None,permitido=True,visivel=True):
    if not permitido:
        return ("bloqueado",0)
    if not visivel:
        return ("inacessível",0)
    x=conectar()
    try:
        if barreira:
            # Ambos viram a ausência de recibo antes da disputa. Revalidar sob o bloqueio.
            verificar(not x.execute("SELECT 1 FROM recibo WHERE k=?",(k,)).fetchone())
            barreira.wait(timeout=8)
        x.execute("BEGIN IMMEDIATE")
        if x.execute("SELECT dado FROM objetivo WHERE k=?",(k,)).fetchone()!=(dado,):
            return ("intenção divergente",0)
        linhas=x.execute("SELECT dado FROM efeito WHERE k=?",(k,)).fetchall()
        anterior=x.execute("SELECT dado FROM recibo WHERE k=?",(k,)).fetchone()
        if len(linhas)>1:
            return ("múltiplo",0)
        if not linhas:
            return ("não observado",0)
        if linhas[0]!=(dado,) or (anterior and anterior!=(dado,)):
            return ("divergente",0)
        if anterior:
            return ("já registrado",0)
        x.execute("INSERT INTO recibo VALUES(?,?)",(k,dado))
        x.commit()
        return ("confirmado",1)
    finally:
        if x.in_transaction:
            x.rollback()
        x.close()

barreira=threading.Barrier(2)
with ThreadPoolExecutor(max_workers=2) as equipe:
    futuros=[equipe.submit(reconciliar,"a","A",barreira) for _ in range(2)]
    r=sorted(f.result(timeout=20) for f in futuros)
verificar(r==[("confirmado",1),("já registrado",0)])
estados=[reconciliar(k,v)[0] for k,v in [("b","B"),("c","C"),("d","D"),("a","X")]]
estados.extend([reconciliar("a","A",permitido=False)[0],reconciliar("a","A",visivel=False)[0]])
verificar(estados==["múltiplo","divergente","não observado","intenção divergente","bloqueado","inacessível"])
c=conectar()
verificar(c.execute("SELECT * FROM recibo").fetchall()==[("a","A")])
verificar(c.execute("SELECT k,dado FROM efeito ORDER BY k").fetchall()
          ==[("a","A"),("b","B"),("b","B"),("c","X")])
c.close()
conferir()
p.unlink()
print(json.dumps(dict(sqlite=sqlite3.sqlite_version,concorrentes=r,estados=estados,
                      evidencia=len(evidencias),fila="pausa e duplicata persistiram, uma marca nova consumida"),
                 ensure_ascii=False,sort_keys=True))
```
