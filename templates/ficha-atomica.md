# Modelo de ficha atômica

ID: TPL-001 · Finalidade: tornar uma operação executável sem o histórico integral. Escopo: qualquer domínio. Estado: modelo aprovado no plano F09, inspirado em [F01](../fontes/F01.md) e [F02](../fontes/F02.md).

Copie o bloco para o registro canônico do projeto, substitua todos os campos entre colchetes e remova instruções editoriais que não se aplicam. Um parâmetro desconhecido precisa de um passo de descoberta, nunca de um valor inventado. Use [M05](../metodos/05-decompor.md) para escolher a granularidade.

```markdown
## [PROJETO-ETAPA-001] — [verbo e objeto]
Estado: [planejada | pronta | em execução | resultado desconhecido | verificada | bloqueada | substituída]
Versão do método: [versão e revisão do hub]
Resultado delimitado: [uma saída observável]
Origem: [pedido/decisão; classificação e alcance]
Pré-requisitos: [dependências, recursos, estado e autorização vigente]
Leitura mínima: [cartão, seção específica e referência necessária]
Alvo: [ambiente e caminho/objeto exato; como verificar a identidade]
Entradas: [valores resolvidos, unidades, versões; como obter ausentes]
1. [Verificar uma condição antes da ação.]
2. [Executar uma ação com parâmetros definidos.]
3. [Inspecionar resultado sem repetir efeitos.]
Saída esperada: [arquivo/estado/observação com localização]
Teste de aceite: [procedimento e resultado que aprova ou reprova]
Evidência: [o que guardar, onde e vínculo com a revisão]
Se falhar: [sintoma → diagnóstico → correção autorizada → novo teste]
Parar quando: [limite objetivo; qual informação falta]
Se interromper: [o que reconciliar antes de repetir]
Recuperação: [cópia ou marco, pré-condição para restaurar, conferência]
Próxima ficha/decisão: [identificador e condição de entrada]
```

Uma ficha passa na revisão quando outra pessoa consegue apontar o alvo, executar a próxima ação e reconhecer seu resultado sem adivinhar. Se precisar ler vinte documentos para uma alteração delimitada, reduza o pacote à informação pertinente. Se a ação ainda reúne efeitos independentes, divida-a em fichas com verificações próprias. Ver [exemplo aplicado](../exemplos/04-documentos.md).

O estado `resultado desconhecido` é obrigatório quando houve interrupção depois do envio de uma operação e antes de sua confirmação. Primeiro consulte o objeto, arquivo ou processo. Uma chamada sem retorno não prova que o efeito não ocorreu.
