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

Uma marca de vídeo já estava concluída e duas frentes tinham pausa própria. Uma nova marca chegou, a conexão foi fechada e, ao reabrir, a mesma marca foi reenviada. A segunda inserção ficou sem efeito. Enquanto as duas pausas estavam vigentes, nenhuma marca avançou. A pesquisa foi retomada e a conexão fechada novamente. Uma nova conexão consumiu somente a marca pendente. A mídia continuou pausada. Este primeiro cenário demonstra persistência entre conexões. O ensaio posterior, nesta nota, trata da troca de processo com uma reserva, uma pausa e um efeito sem recibo. A troca de equipamento e a persistência da fila em outro serviço continuam abertas.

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

## O número que uma negação podia perder

**Falha reproduzida na edição 1.2.0.** Nos oito casos originais, o gabarito verificava apenas o estado, o total de descartes e a quantidade de dúvidas. O parecer r4 levantou uma objeção precisa. Ao executar o verificador anterior com uma negação seguida pela data do manual, tanto “não devolveu dez” como “não devolveu onze” produziram `("exclusão", 1, 0)`. A categoria estava certa, mas a resposta perdia o valor que a fonte excluía.

**Correção da edição 1.2.1.** A saída mantém as listas de valores afirmados e negados. Cada passagem aceita inclui função, entrada, sinal, valor, posição na lista recebida e frase original. Havendo conflito ou dúvida, as provas ficam visíveis para revisão. Não usar uma lista parcial como resposta conclusiva. Uma exclusão isolada não permite deduzir a resposta positiva.

| Texto observado na condição de interesse | Pode-se concluir | Continua em aberto |
| --- | --- | --- |
| Com a entrada cinco, a função Brisa não devolveu dez. | Excluir dez para Brisa com cinco. | Qual foi a saída. |
| Com a entrada cinco, a função Brisa não devolveu onze. | Excluir onze para Brisa com cinco. | Qual foi a saída. |
| Duas exclusões, de dez e de onze | Conservar as duas com seus trechos. | Pode ter havido outro valor. |
| Brisa devolveu onze e também não devolveu onze na mesma condição | Sinalizar conflito. | A precedência entre as duas afirmações. |
| Negação para a entrada zero ou para Eco | A passagem trata de outro caso. | O resultado de Brisa com cinco. |

**Medição.** Os oito casos de referência e oito casos adicionais passaram na ordem direta e na inversa. Foram 16 casos, alguns simétricos ou unitários. Não são 32 perguntas independentes. O teste confere as posições na ordem de cada execução, inclusive com duas frases idênticas. A linha é relativa à lista de entrada. Uma aplicação de pesquisa precisa acrescentar o identificador da fonte, a revisão e o localizador no original.

## Passagem entre dois processos com condições alteradas

O coordenador iniciou dois executores Python sucessivos com `spawn`, ambos no mesmo computador, em um segundo banco temporário. O controle de leitura, a pausa, a presença de um observador e a autoridade da revisão são dados de teste. A posição dos candidatos é fixada para isolar a tomada de decisão. O [ensaio de busca anterior](07-portabilidade.md) é que mediu a ordenação por similaridade, com as bases 1.1.0.

| Momento | Resultado observado |
| --- | --- |
| Cinco revisões antigas à frente, sem referência de vigência | O primeiro executor declarou a lacuna. |
| Referência de vigência restabelecida | Localizou a revisão 7 e a frase que exclui onze para Brisa com entrada cinco. O motivo permaneceu ausente. |
| Um efeito registrado sem recibo | O coordenador confirmou uma linha de efeito e nenhuma de recibo. O primeiro processo já havia terminado. |
| Segundo executor em quatro situações de bloqueio | Pausa combinada com revogação e observador, só revogação, só destino incompatível e só pausa. Em cada situação, tentou decidir, emitir e conferir. A reserva foi preservada em todas. |
| Frente distinta durante o bloqueio | Um avanço. Nenhuma leitura ou escrita nas quatro tabelas protegidas. |
| Depois de restabelecer as condições | A tentativa de emitir de novo foi bloqueada. A conferência registrou um recibo. Uma nova conferência reconheceu o registro. Outra emissão foi bloqueada. A conexão de verificação encontrou um efeito e um recibo. |

**Como foi contado.** O coordenador registrou 20 pedidos aos dois executores. Destes, 12 foram pedidos sob restrição na frente afetada. Para esses 12, o observador de autorização do SQLite não registrou preparo de leituras ou escritas nas tabelas de notas, autoridade, efeitos e recibos. A reutilização de instruções compiladas estava desativada. Uma leitura de controle é necessária para saber se a operação é permitida. Os dois registros de escrita nas tabelas protegidas ao longo de todo o ensaio foram o efeito e o recibo. A contagem de operações foi confrontada com as linhas persistidas em uma conexão nova.

**O que ainda exige prova.** O programa simula ausência do recibo e encerra normalmente o primeiro processo. A entrada já contém uma reserva. A atualização dela e a inserção do efeito compartilham uma transação local. Não há falha de energia, concorrência pelo primeiro efeito externo, credenciais distintas, sincronizador real, perda de conectividade ou revogação durante uma chamada. Os processos usam a mesma identidade do sistema. Os controles verificam o comportamento do programa e não demonstram proteção contra um leitor independente do arquivo. O [cenário para implantação](10-diagrama.md) exige essas verificações adicionais.

## Reprodução opcional

Revise o código antes do uso. Em pasta privada de ensaio fora do cofre e de áreas sincronizadas, salve como `concorrencia.py`, UTF-8 e quebras LF com uma quebra final. Use `python -I -B -S -X utf8 concorrencia.py`. Testado com Python 3.13.15. Os testes usam duas threads e depois dois processos locais sucessivos. Criam dois bancos temporários e os removem após as conferências. Nenhum serviço permanece ativo. SHA-256 do código testado · `75860c0cad12b383e6cfb4000ba45aa0b21afdf09c52964be63066a1e3204287`.

```python
"""Ensaios locais com dados fictícios, sem serviço externo ou modelo."""
import multiprocessing, os, re, sqlite3, tempfile, threading, json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def verificar(ok):
    if not ok:
        raise AssertionError("revisar simulação")

# Escopo fixo. Preservar o sinal e o valor de cada evidência pertinente.
def julgar(textos):
    positivos, negativos, descartes, duvidas, provas = set(), set(), [], [], []
    for linha,s in enumerate(textos,1):
        if re.fullmatch(r"O manual foi revisado (ontem|hoje)\.",s):
            descartes.append(linha)
            continue
        m=re.fullmatch(r"Com a entrada (zero|cinco), a função (Brisa|Eco) (não )?devolveu (dez|onze)\.",s)
        if not m:
            duvidas.append(linha)
        elif m[1]!="cinco" or m[2]!="Brisa":
            descartes.append(linha)
        else:
            negado=bool(m[3])
            (negativos if negado else positivos).add(m[4])
            provas.append(dict(linha=linha,trecho=s,funcao=m[2],entrada=m[1],negado=negado,valor=m[4]))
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
    return dict(estado=r,descartes=descartes,duvidas=duvidas,provas=provas,
                negados=sorted(negativos),afirmados=sorted(positivos))

def testar_frases():
    a="Com a entrada cinco, a função Brisa devolveu dez."
    m="O manual foi revisado ontem."
    b=a.replace("dez","onze")
    n10="Com a entrada cinco, a função Brisa não devolveu dez."
    n11="Com a entrada cinco, a função Brisa não devolveu onze."
    e0=n10.replace("cinco","zero")
    fora=n11.replace("Brisa","Eco")
    casos=[
        ([a,m],("dez",1,0,[],["dez"])),
        ([a,a.replace("cinco","zero")],("dez",1,0,[],["dez"])),
        ([a,"Na repetição, ela retornou 11."],("não interpretado",0,1,[],["dez"])),
        ([a,b,m],("conflito",1,0,[],["dez","onze"])),
        ([a,n10],("conflito",0,0,["dez"],["dez"])),
        ([m],("ausente",1,0,[],[])),
        ([a,"O manual foi revisado ontem e corrige o valor."],("não interpretado",0,1,[],["dez"])),
        ([n10,m],("exclusão",1,0,["dez"],[])),
        ([n11,m],("exclusão",1,0,["onze"],[])),
        ([n10,n11],("exclusão",0,0,["dez","onze"],[])),
        ([n10,b],("onze",0,0,["dez"],["onze"])),
        ([n10,n10],("exclusão",0,0,["dez"],[])),
        ([e0,n11,fora],("exclusão",2,0,["onze"],[])),
        ([e0,fora],("ausente",2,0,[],[])),
        ([n11,"O resultado mudou."],("não interpretado",0,1,["onze"],[])),
        ([b,n11],("conflito",0,0,["onze"],["onze"]))]
    gabarito={a:(False,"dez"),b:(False,"onze"),n10:(True,"dez"),n11:(True,"onze")}
    for textos,esperado in casos:
        for docs in (textos,textos[::-1]):
            x=julgar(docs)
            verificar((x["estado"],len(x["descartes"]),len(x["duvidas"]),
                       x["negados"],x["afirmados"])==esperado)
            linhas=[(i,s,*gabarito[s]) for i,s in enumerate(docs,1) if s in gabarito]
            verificar([(q["linha"],q["trecho"],q["negado"],q["valor"]) for q in x["provas"]]==linhas)
            verificar(all(q["funcao"]=="Brisa" and q["entrada"]=="cinco" for q in x["provas"]))
    return dict(casos=len(casos),ordens=2,dez=julgar([n10,m]),onze=julgar([n11,m]))

def teste_local():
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
    return dict(sqlite=sqlite3.sqlite_version,concorrentes=r,estados=estados,
                fila="pausa e marca preservadas")

# Dois executores Python sucessivos em um mesmo computador.
# O coordenador injeta falhas entre transações. Direitos e destinos são campos fictícios.
def abrir(p,inode):
    verificar(p.resolve(strict=True)==p and p.parent==Path.cwd().resolve(strict=True)
              and not p.is_symlink() and p.lstat().st_ino==inode and p.lstat().st_nlink==1)
    return sqlite3.connect(p.as_uri()+"?mode=rw",uri=True,isolation_level=None,
                           timeout=5,cached_statements=0)

def passo(c,acao):
    pausa,acesso,observador,pendente=c.execute("SELECT * FROM controle").fetchone()
    if acao=="outra":
        return ("outra",c.execute("UPDATE outra SET n=n+1 WHERE n=0").rowcount)
    if pausa:
        return ("pausa",)
    if not acesso:
        return ("revogado",)
    if observador:
        return ("destino incompatível",)
    if acao=="decidir":
        ordem=[r[0] for r in c.execute("SELECT rev FROM notas ORDER BY posicao LIMIT 5")]
        topo=c.execute("SELECT rev FROM autoridade").fetchall()
        if len(topo)!=1:
            return ("vigência ausente",ordem)
        linha=c.execute("SELECT rev,trecho,motivo FROM notas WHERE rev=?",topo[0]).fetchone()
        if not linha:
            return ("fonte ausente",ordem)
        q=julgar([linha[1]])
        if q["estado"]!="exclusão" or len(q["provas"])!=1:
            return ("rever prova",)
        return ("com prova",ordem,linha[0],linha[2],q["provas"][0])
    if acao=="emitir":
        if pendente!=1:
            return ("sem reserva livre",)
        # A reserva inicial e o objetivo já existem. O efeito local ficará sem recibo.
        c.execute("UPDATE controle SET reserva=2")
        c.execute("INSERT INTO efeitos VALUES ('A','pedido-1')")
        return ("sem recibo",)
    verificar(acao=="conferir")
    efeitos=c.execute("SELECT k,dado FROM efeitos WHERE k='A'").fetchall()
    recebidos=c.execute("SELECT k,dado FROM recibos WHERE k='A'").fetchall()
    if efeitos!=[("A","pedido-1")]:
        return ("revisar efeitos",)
    if recebidos:
        return ("já registrado",) if recebidos==efeitos and pendente==0 else ("divergência",)
    if pendente!=2:
        return ("revisar reserva",)
    c.execute("INSERT INTO recibos VALUES ('A','pedido-1')")
    c.execute("UPDATE controle SET reserva=0")
    return ("reconciliado",)

def executor(p,inode,canal):
    c=abrir(p,inode)
    leituras=[]
    escritas=[]
    def observar(op,tabela,coluna,base,gatilho):
        if tabela in ("notas","autoridade","efeitos","recibos"):
            if op==sqlite3.SQLITE_READ:
                leituras.append(tabela)
            if op in (sqlite3.SQLITE_INSERT,sqlite3.SQLITE_UPDATE,sqlite3.SQLITE_DELETE):
                escritas.append(tabela)
        return sqlite3.SQLITE_OK
    c.set_authorizer(observar)
    try:
        while canal.poll(15):
            acao=canal.recv()
            if acao=="fim":
                break
            leituras.clear()
            escritas.clear()
            c.execute("BEGIN IMMEDIATE")
            resultado=passo(c,acao)
            c.commit()
            canal.send((resultado,sorted(set(leituras)),list(escritas)))
    finally:
        c.close()
        canal.close()

def dois_processos():
    pasta=Path.cwd().resolve(strict=True)
    fd,nome=tempfile.mkstemp(prefix="retomada-bpi-",suffix=".sqlite",dir=pasta)
    os.close(fd)
    p=Path(nome)
    inode=p.lstat().st_ino
    c=abrir(p,inode)
    c.executescript("""
    CREATE TABLE controle(pausa,acesso,observador,reserva);
    INSERT INTO controle VALUES(0,1,0,1);
    CREATE TABLE autoridade(rev);
    CREATE TABLE notas(rev INTEGER PRIMARY KEY,posicao,trecho,motivo);
    CREATE TABLE outra(n);
    INSERT INTO outra VALUES(0);
    CREATE TABLE efeitos(k,dado);
    CREATE TABLE recibos(k PRIMARY KEY,dado);
    """)
    dez="Com a entrada cinco, a função Brisa não devolveu dez."
    onze="Com a entrada cinco, a função Brisa não devolveu onze."
    c.executemany("INSERT INTO notas VALUES(?,?,?,?)",
                  [(i,i,dez,"anterior") for i in range(1,7)]+[(7,7,onze,None)])
    eventos=[]
    ctx=multiprocessing.get_context("spawn")
    def etapa(numero):
        canal,remoto=ctx.Pipe()
        proc=ctx.Process(target=executor,args=(p,inode,remoto))
        proc.start()
        remoto.close()
        def pedir(acao,esperado,restrito=False):
            canal.send(acao)
            verificar(canal.poll(15))
            r,l,g=canal.recv()
            eventos.append(dict(executor=numero,acao=acao,retorno=r,lidas=l,escritas=g))
            verificar(r[0]==esperado)
            if restrito:
                verificar(not l and not g)
            return r
        try:
            if numero==1:
                verificar(pedir("decidir","vigência ausente")[1]==[1,2,3,4,5])
                c.execute("INSERT INTO autoridade VALUES(7)")
                r=pedir("decidir","com prova")
                verificar(r[1:4]==([1,2,3,4,5],7,None) and r[4]==dict(
                    linha=1,trecho=onze,funcao="Brisa",entrada="cinco",negado=True,valor="onze"))
                pedir("emitir","sem recibo")
            else:
                for pausa,acesso,obs,estado in [(1,0,1,"pausa"),(0,0,0,"revogado"),
                                                 (0,1,1,"destino incompatível"),(1,1,0,"pausa")]:
                    if (pausa,acesso,obs)==(1,0,1):
                        verificar(c.execute("SELECT * FROM controle").fetchone()==(1,0,1,2))
                    else:
                        c.execute("UPDATE controle SET pausa=?,acesso=?,observador=?",(pausa,acesso,obs))
                    for acao in ("decidir","emitir","conferir"):
                        pedir(acao,estado,True)
                    if pausa and not acesso:
                        verificar(pedir("outra","outra",True)[1]==1)
                    verificar(c.execute("SELECT reserva FROM controle").fetchone()==(2,))
                c.execute("UPDATE controle SET pausa=0,acesso=1,observador=0")
                pedir("emitir","sem reserva livre",True)
                pedir("conferir","reconciliado")
                pedir("conferir","já registrado")
                pedir("emitir","sem reserva livre",True)
        finally:
            if proc.is_alive():
                canal.send("fim")
            canal.close()
            proc.join(20)
            verificar(proc.exitcode==0)
            proc.close()
    etapa(1)
    verificar(c.execute("SELECT COUNT(*) FROM recibos").fetchone()==(0,))
    verificar(c.execute("SELECT * FROM efeitos").fetchall()==[("A","pedido-1")])
    c.execute("UPDATE controle SET pausa=1,acesso=0,observador=1")
    etapa(2)
    c.close()
    c=abrir(p,inode)
    verificar(c.execute("SELECT * FROM efeitos").fetchall()==[("A","pedido-1")])
    verificar(c.execute("SELECT * FROM recibos").fetchall()==[("A","pedido-1")])
    verificar(c.execute("SELECT * FROM outra").fetchall()==[(1,)])
    verificar(c.execute("SELECT * FROM controle").fetchall()==[(0,1,0,0)])
    c.close()
    verificar([t for e in eventos for t in e["escritas"]]==["efeitos","recibos"])
    verificar(p.resolve(strict=True)==p and p.parent==pasta and not p.is_symlink()
              and p.lstat().st_ino==inode and p.lstat().st_nlink==1)
    p.unlink()
    return eventos

if __name__=="__main__":
    print(json.dumps(dict(evidencia=testar_frases(),local=teste_local(),retomada=dois_processos()),
                     ensure_ascii=False,sort_keys=True))
```
