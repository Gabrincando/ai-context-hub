# O texto muda a resposta? O efeito acontece duas vezes?

ID: BPI-016 · 25/12/2026 · [Início](00-inicio.md) · [Falha inicial](15-contraprova.md) · [Casos](13-casos.md) · [Retomada](05-operacao.md)

**Resultado.** O ensaio anterior podia acertar usando somente o nome de um campo. Esta extensão retira essa pista. A resposta precisa variar com o conteúdo. Um segundo ensaio conta tentativas e efeitos efetivos em um banco local de teste. Ambos respondem a objeções do parecer técnico da segunda revisão.

## B17 e B18 · Mesmo sujeito, mesmo campo

Pergunta fixa para um registro fictício de execução de uma função determinística — “O que a função Brisa devolveu para a entrada cinco?” Em todos os casos a área é código, o sujeito é Brisa e o campo é saída. A função julgada só recebe a pergunta e os textos. Ela devolve também os trechos que correspondem à condição. O avaliador compara os trechos, inclusive a presença da negação.

| Única alteração na ficha | Resultado observado | O que seria erro |
| --- | --- | --- |
| Com a entrada cinco, a função Brisa devolveu dez. | Observado, 10. Cita a frase. | Transformar um teste na lei geral da função. |
| Com a entrada cinco, a função Brisa devolveu onze. | Observado, 11. Cita a frase. | Reaproveitar o valor da primeira versão. |
| Com a entrada cinco, a função Brisa não devolveu dez. | Só exclui 10. O valor efetivo não consta. Cita a negação. | Responder 10, 11 ou zero por eliminação. |
| Com a entrada zero, a função Brisa devolveu dez. | Nenhuma observação para cinco. Sem citação positiva. | Atribuir ao cinco o resultado para zero. |

As quatro decisões e suas provas coincidiram com o esperado nas **24 permutações**. Todas as versões são apresentadas isoladamente. Variar a ordem verifica dependência de estado entre chamadas. São quatro casos, com o mesmo autor do verificador e do gabarito. O avaliador não entregou a identidade da variante ao verificador. Não houve revisão humana cega independente.

**Outros dez casos** passaram nas ordens normal e inversa dos trechos. Incluem troca da pergunta para zero, conflito de valores, conflito entre afirmação e negação, afirmação compatível com uma exclusão, duplicação, frase alternativa, extrapolação, homônimo e evidência parcialmente não compreendida. A frase “Brisa retorna 10 se x for 5” é verdadeira no exemplo e não é reconhecida. O programa se abstém. Isso evita uma extrapolação, mas reduz a cobertura. Uma pergunta geral sobre duplicar a entrada também fica fora do alcance.

**Limites.** Trata-se de uma gramática deliberadamente pequena. Não mede compreensão aberta de português, geração livre, código real, vigência documental ou confiabilidade de um modelo. Em dados reais, valores diferentes podem ser observações compatíveis quando tempo, configuração ou aleatoriedade diferem. O próximo conjunto deve ser escrito por outra pessoa e mantido em reserva, com avaliação separada de cobertura, precisão, sustentação, negações, condições e recusa indevida.

## C05 e C06 · Efeito confirmado antes de perder o recibo

1. Um arquivo SQLite temporário ganha três tabelas. A intenção tem chave única. O destino e os recibos aceitam duplicatas para que uma segunda gravação fique visível.
2. Grava-se a intenção. Confirma-se a transação que produz o efeito. Fecha-se a conexão antes de qualquer recibo. Não há queda elétrica real.
3. Uma retomada sem permissão é bloqueada antes de consultar o destino. Com destino inacessível, aguarda. Se a mesma chave tiver outro pedido, rejeita a divergência.
4. Uma segunda intenção sem efeito observável continua incerta. A primeira é consultada e reconciliada por chave **e** pedido. Uma nova retomada encontra o recibo já registrado.
5. Outra conexão confere a lista inteira de efeitos e recibos. O ensaio remove apenas o banco temporário que criou, depois de conferir a identidade do arquivo.

| O que foi contado | Observado |
| --- | ---: |
| Chamadas destinadas a produzir o efeito | 1 |
| Transações de efeito confirmadas e linhas encontradas | 1 |
| Consultas ao destino durante a reconciliação | 2, uma por intenção |
| Tentativas de escrever recibo | 1 |
| Recibos confirmados e encontrados | 1 |
| Intenções ainda incertas | 1, sem repetição |

**Onde ainda pode falhar.** Há um escritor e uma execução ordenada. O fechamento simula a perda da etapa seguinte. Não cobre concorrência real, leitura atrasada, falha no meio de uma transação, corte de energia ou garantia de entrega por um serviço externo. A contagem de chamadas instrumenta este simulador. A prova de efeito é a releitura das linhas. Exigir uma fonte de confirmação no destino real antes de reexecutar qualquer operação ambígua.

## C07 · Mensagem nova durante uma pausa

Uma marca em 0 s foi concluída. Uma frente de mídia ficou pausada. Chegou duas vezes o mesmo complemento de pesquisa para 490 s do vídeo V02. Durante a pausa da pesquisa nada adicional foi lido. Ao retomá-la, apenas o novo trecho entrou na lista de concluídos. A mídia continuou na fila. O ensaio usa identificadores e tempos sintéticos para controlar a fila, sem vídeo, rede, reserva de conta ou agendamento.

## Reprodução opcional

Revise o código. Em uma pasta de ensaio privada, fora do cofre e sem sincronização, salve o bloco em `refutacao.py` com UTF-8, quebras LF e uma quebra final. Requer Python com sqlite3. Testado no Python 3.13.15. Use `python -I -B -S -X utf8 refutacao.py`. O código cria um banco temporário nessa pasta. Se a execução falhar, preserve o diagnóstico. O SHA-256 da versão testada é `b88d08ed896fd636391060536d1e8e86d1ce659047ca37036eac1f56d1cc09a4`.

```python
"""Ensaio local com dados inventados e um banco descartável. Apenas biblioteca padrão."""
from pathlib import Path
import itertools, json, os, re, sqlite3, tempfile

def exigir(ok):
    if not ok:
        raise AssertionError("divergência do gabarito")

NUM = dict(zip("zero um dois três quatro cinco seis sete oito nove dez onze doze".split(), range(13)))
def numero(t):
    return int(t) if t.isascii() and t.isdecimal() and len(t) <= 3 else NUM.get(t)

def concluir(pergunta, trechos):
    # Sem identificador, resultado esperado ou rótulo que antecipe o argumento.
    q = re.fullmatch(r"O que a função (\w+) (?:devolve|devolveu) para a entrada (\w+)\?", pergunta)
    if not q or numero(q[2]) is None:
        return ("fora da gramática", None, [])
    provas, sim, nao = [], set(), set()
    incerto = False
    for texto in trechos:
        t = re.fullmatch(r"Com a entrada (\w+), a função (\w+) (não )?devolveu (\w+)\.", texto)
        if not t or numero(t[1]) is None or numero(t[4]) is None:
            incerto = True
            continue
        if t[2] != q[1] or numero(t[1]) != numero(q[2]):
            continue
        (nao if t[3] else sim).add(numero(t[4]))
        provas.append(texto)
    provas = sorted(set(provas))
    if len(sim)>1 or sim & nao:
        return ("conflito", None, provas)
    if incerto:
        return ("fora da gramática", None, provas)
    if sim:
        return ("observado", min(sim), provas)
    if nao:
        return ("apenas negação", sorted(nao), provas)
    return ("sem observação", None, [])

p = "O que a função Brisa devolveu para a entrada cinco?"
p0 = "O que a função Brisa devolve para a entrada zero?"
a = "Com a entrada cinco, a função Brisa devolveu dez."
b = "Com a entrada cinco, a função Brisa devolveu onze."
c = "Com a entrada cinco, a função Brisa não devolveu dez."
d = "Com a entrada zero, a função Brisa devolveu dez."
g = [("observado",10,[a]),("observado",11,[b]),("apenas negação",[10],[c]),("sem observação",None,[])]
ordens = 0
for ordem in itertools.permutations(range(4)):
    for i in ordem:
        exigir(concluir(p,[(a,b,c,d)[i]]) == g[i])
    ordens += 1
outros = [
    (p0,[a],("sem observação",None,[])),
    (p0,[d],("observado",10,[d])),
    (p,[a,b],("conflito",None,sorted([a,b]))),
    (p,[c,a],("conflito",None,sorted([a,c]))),
    (p,[d,c,b],("observado",11,sorted([b,c]))),
    (p,[a,a],("observado",10,[a])),
    (p,["Brisa retorna 10 se x for 5."],("fora da gramática",None,[])),
    ("Brisa sempre duplica a entrada?",[a],("fora da gramática",None,[])),
    (p,[a.replace("Brisa","Névoa")],("sem observação",None,[])),
    (p,[a,"A segunda execução falhou."],("fora da gramática",None,[a]))]
for pergunta, lista, esperado in outros:
    exigir(concluir(pergunta,lista)==esperado)
for pergunta, lista, esperado in outros:
    exigir(concluir(pergunta,lista[::-1])==esperado)

# C05. Três tabelas, dois momentos de confirmação e uma interrupção entre eles.
# Sem UNIQUE no destino. Uma segunda chamada será observável.
pasta=Path.cwd().resolve(strict=True)
fd, local=tempfile.mkstemp(prefix="ensaio-bpi-",suffix=".sqlite",dir=pasta)
os.close(fd)
arq=Path(local)
identidade=arq.lstat().st_ino
exigir(arq.resolve().parent==pasta and arq.is_file() and not arq.is_symlink())
def abrir():
    exigir(arq.resolve().parent==pasta and arq.lstat().st_ino==identidade and arq.lstat().st_nlink==1)
    return sqlite3.connect(arq)
conta={"chamadas":0,"efeitos_confirmados":0,"consultas":0,"tentativas_recibo":0,"recibos_confirmados":0}
db=abrir()
db.executescript("""
CREATE TABLE intencao(chave TEXT PRIMARY KEY, pedido TEXT, estado TEXT);
CREATE TABLE destino(chave TEXT, pedido TEXT);
CREATE TABLE recibo(chave TEXT, pedido TEXT);
""")
with db:
    db.execute("INSERT INTO intencao VALUES('k','obra-A','incerto')")
    db.execute("INSERT INTO intencao VALUES('z','obra-B','incerto')")
with db:
    conta["chamadas"]+=1
    db.execute("INSERT INTO destino VALUES('k','obra-A')")
conta["efeitos_confirmados"]+=1
db.close() # efeito persistido, nenhum recibo salvo

def reconciliar(chave, pedido, permissao, acessivel):
    if not permissao:
        return "bloqueado"
    base=abrir()
    try:
        intencao=base.execute("SELECT pedido, estado FROM intencao WHERE chave=?",(chave,)).fetchone()
        if not intencao or intencao[0]!=pedido:
            return "intenção divergente"
        if intencao[1]=="concluído":
            return "já registrado"
        if not acessivel:
            return "aguardar"
        conta["consultas"]+=1
        efeito=base.execute("SELECT pedido FROM destino WHERE chave=?",(chave,)).fetchall()
        if efeito!=[(pedido,)]:
            return "aguardar"
        with base:
            conta["tentativas_recibo"]+=1
            base.execute("INSERT INTO recibo VALUES(?,?)",(chave,pedido))
            base.execute("UPDATE intencao SET estado='concluído' WHERE chave=?",(chave,))
        conta["recibos_confirmados"]+=1
        return "reconciliado"
    finally:
        base.close()

passos=[reconciliar(*t) for t in [
    ("k","obra-A",False,True),("k","obra-A",True,False),("k","outra",True,True),
    ("z","obra-B",True,True),("k","obra-A",True,True),("k","obra-A",True,True)]]
exigir(passos==["bloqueado","aguardar","intenção divergente","aguardar","reconciliado","já registrado"])
db=abrir()
exigir(db.execute("SELECT * FROM destino").fetchall()==[("k","obra-A")])
exigir(db.execute("SELECT * FROM recibo").fetchall()==[("k","obra-A")])
exigir(db.execute("SELECT estado FROM intencao WHERE chave='z'").fetchone()==("incerto",))
db.close()
exigir(conta=={"chamadas":1,"efeitos_confirmados":1,"consultas":2,"tentativas_recibo":1,"recibos_confirmados":1})
exigir(arq.resolve().parent==pasta and arq.lstat().st_ino==identidade and arq.lstat().st_nlink==1)
arq.unlink() # só o arquivo criado pelo ensaio, identificado acima

# C07. Uma referência com duas marcações. A pausa da mídia é independente.
fila, vistos, lidos, pausas = [], set(), [], {"midia"}
def receber(area, video, segundo):
    k=(area,video,segundo)
    if k not in vistos:
        vistos.add(k)
        fila.append(k)
def avancar():
    for i,k in enumerate(fila):
        if k[0] not in pausas:
            lidos.append(fila.pop(i))
            return
receber("pesquisa","V02",0)
avancar()
receber("midia","obra",1)
pausas.add("pesquisa")
receber("pesquisa","V02",490)
receber("pesquisa","V02",490)
avancar()
exigir(len(lidos)==1 and len(fila)==2)
pausas.remove("pesquisa")
avancar()
avancar()
exigir(lidos==[("pesquisa","V02",0),("pesquisa","V02",490)] and fila==[("midia","obra",1)])
print(json.dumps({"ordens":ordens,"variantes":[concluir(p,[t])[:2] for t in [a,b,c,d]],
                  "outros":len(outros),"passos":passos,"conta":conta,"lidos":lidos,"fila":fila},
                 ensure_ascii=False,sort_keys=True))
```
