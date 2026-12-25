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

## Experimento de vigência com dados fictícios

**O que deu errado.** Em sete revisões fictícias, as seis antigas repetiam “janela estável”. A vigente usava “ajuste final”. A pergunta incluía o termo antigo. A [busca textual](20-consulta.md) retornou as linhas 1 a 5. Todas falavam do assunto e nenhuma continha a revisão em vigor. Ampliar o número de trechos ajuda em certas coleções, mas não certifica atualidade.

**Como resolver este caso.** Uma segunda entrada, que representa a fonte de estado autorizada, indicava a revisão 7. O exercício conferiu a sequência inteira e o vínculo entre revisões. Um segundo exemplo reduziu uma janela numérica por um motivo explícito. Na variação sem motivo, o sistema deixou o campo vazio. Na inversão de ordem, o localizador mudou e a decisão se manteve.

| Cópia usada em 25/12/2026 | Exemplo de alteração | Sem justificativa | Busca do termo antigo | Revisão confirmada |
| --- | --- | --- | --- | --- |
| Notas locais do Obsidian, edição 1.1.0 | 317 → 314 | Campo ausente | Linhas 1 a 5 | 7 |
| Edição 1.1.0 restaurada do marco conferido com o GitHub | 782 → 779 | Campo ausente | Linhas 1 a 5 | 7 |

Cada rodada verificou dez critérios programados. Incluem falta da versão esperada, linha repetida, versões de mesmo número com valores diferentes, relação circular e recusa de consulta sem permissão. Os mesmos dez critérios foram repetidos com valores diferentes. A simulação usa uma sequência linear e considera até a duplicata idêntica ambígua. Num projeto real, distinguir a repetição comprovada do mesmo evento de uma disputa entre escritores.

**O que falta.** Os valores fictícios existiram em memória. O programa não lê chats nem o estado externo de um projeto. A fonte que informa o número esperado foi simulada. O teste de revogação confere uma condição local antes da leitura, sem validar um serviço de identidade. Não há modelo nessa etapa. A troca de equipamento, a execução em processos com autorizações físicas distintas e o julgamento de outro agente continuam pendentes.

### Como reproduzir

1. Use uma cópia verificada desta coleção como diretório de trabalho. Obtenha o programa da [consulta](20-consulta.md) e confira o hash indicado ali.
2. Revise o bloco abaixo e salve-o em `troca.py` ao lado de `consulta.py`, fora da coleção. Use UTF-8, quebras LF e uma no final. O SHA-256 do bloco é `5c54e5e0df8db451f765cd94d7011ed36035a2670e5b1a8c197b320f7312c4d7`.
3. No diretório das notas, execute o comando abaixo com o caminho real do programa. Escolha um número com três algarismos para cada rodada. O programa verifica as 21 notas e cria os casos apenas em memória. Confira o valor anterior, o novo, a razão, a linha, a ausência de motivo no controle e a sétima versão. Uma divergência interrompe o ensaio.

```powershell
python -I -B -S -X utf8 ../ensaio/troca.py 317
```

```python
"""Decisões fictícias em memória. Leitura limitada ao catálogo, às notas e ao programa verificado."""
import hashlib, importlib.util, json, re, sys
from pathlib import Path

arq=Path(__file__).resolve().with_name("consulta.py")
h="e5ba9d2628fe838ceaaee61f9897880f9faead66f15ae1019fa6e48728df30b5"
if arq.is_symlink() or arq.resolve()!=arq or hashlib.sha256(arq.read_bytes()).hexdigest()!=h:
    raise SystemExit("Verificar o programa da consulta")
spec=importlib.util.spec_from_file_location("consulta",arq)
busca=importlib.util.module_from_spec(spec)
spec.loader.exec_module(busca)
corpus=busca.carregar(Path.cwd().resolve())
nome="exemplo-ficticio.md"
rota=re.compile(r"VentoAzul R(\d+) / anterior R(\d+) / janela (\d+) / motivo (.+)")
def linha(r,ant,valor,motivo):
    return f"VentoAzul R{r} / anterior R{ant} / janela {valor} / motivo {motivo}"

def resolver(permissao,registros,ponta):
    if not permissao:
        return "sem acesso"
    # Para uma decisão, exigir a trilha integral prevista por uma fonte de estado.
    # Não aceitar um fragmento entre os cinco mais parecidos como prova de atualidade.
    historico={}
    for arquivo,n,_,t,_ in registros:
        if arquivo!=nome or not t.startswith("VentoAzul "):
            continue
        m=rota.fullmatch(t)
        if not m:
            return "formato incerto"
        r,ant,v=map(int,m.groups()[:3])
        if r in historico:
            return "conflito"
        historico[r]=(ant,v,None if m[4]=="?" else m[4],n)
    if not historico:
        return "sem prova"
    if set(historico)!=set(range(1,ponta+1)) or any(k-1!=v[0] for k,v in historico.items()):
        return "reconciliar"
    ant,v,porque,n=historico[ponta]
    return {"vigente":v,"anterior":historico[ant][1] if ant else None,"motivo":porque,
            "evidencia":[nome,ponta,n],"linha_anterior":historico[ant][3] if ant else None}

def simular(valor):
    # O mesmo identificador com números diferentes simula duas cópias descartáveis.
    def dados(textos):
        return list(busca.passagens(nome,"\n".join(textos)))
    motivo="cabem menos itens na memória"
    velha=linha(1,0,valor,"levantamento inicial")
    nova=linha(2,1,valor-3,motivo)
    lote=dados([velha,nova])
    r=resolver(True,lote,2)
    inv=resolver(True,dados([nova,velha]),2)
    sem=resolver(True,dados([velha,linha(2,1,valor-3,"?")]),2)
    sete=dados([linha(i,i-1,valor+i,"janela estável" if i<7 else "ajuste final")
                for i in range(1,8)])
    topo=busca.buscar(corpus+sete,"VentoAzul janela estável")
    antigas=[v[4] for v in topo if v[3]==nome]
    atual=resolver(True,sete,7)
    provas={
        "vigente_e_justificativa":r=={"vigente":valor-3,"anterior":valor,"motivo":motivo,
            "evidencia":[nome,2,2],"linha_anterior":1},
        "ordem_invertida":inv==dict(r,evidencia=[nome,2,1],linha_anterior=2),
        "sem_motivo":sem==dict(r,motivo=None),
        "ausencia":resolver(True,[],2)=="sem prova",
        "versao_faltante":resolver(True,lote[:1],2)=="reconciliar",
        "duas_versoes_iguais":resolver(True,lote+lote[1:],2)=="conflito",
        "mesma_versao_outro_valor":resolver(True,lote+dados([linha(2,1,valor+4,"outro")]),2)=="conflito",
        "referencia_circular":resolver(True,dados([velha,linha(2,2,valor,"?")]),2)=="reconciliar",
        "revogacao":resolver(False,None,2)=="sem acesso",
        "sem_confiar_no_topo":len(antigas)==5 and 7 not in antigas and atual["vigente"]==valor+7
    }
    if not all(provas.values()):
        raise AssertionError([k for k,v in provas.items() if not v])
    return {"criterios":len(provas),"decisao":r,"sem_motivo":sem["motivo"],"linhas_top5":antigas,
            "revisao_confirmada":atual["evidencia"]}

if __name__=="__main__":
    if len(sys.argv)!=2 or not re.fullmatch(r"[1-9]\d{2}",sys.argv[1]):
        raise SystemExit("Forneça um inteiro de três algarismos")
    print(json.dumps(simular(int(sys.argv[1])),ensure_ascii=False))
```
