# Modelo de estado e cartão de retomada

ID: TPL-002 · Finalidade: concentrar progresso e próxima ação. Escopo: trabalhos persistentes. Estado: modelo aprovado no plano atual. Origem: [F01](../fontes/F01.md), [F02](../fontes/F02.md), [F04](../fontes/F04.md).

Escolha um único arquivo como fonte oficial de estado. Outros índices devem apontar para ele. O cartão pode ocupar a primeira seção desse mesmo arquivo; não é obrigatório criar outro documento.

```markdown
# [Projeto] — estado oficial
ID: [PRJ-...]
Atualizado em: [data/hora com fuso]
Método: [versão do hub e revisão]
Objetivo: [resultado e razão]
Aceite final: [condições observáveis]
Escopo: [incluído, limites, autorizações aplicáveis]
Fonte oficial: [este arquivo; outros sistemas responsáveis por estados específicos]

## Cartão
Etapa ativa: [ID e link]
Última evidência: [resultado, data e localização]
Comprovado: [somente o que a evidência sustenta]
Pendente: [ação ainda não executada]
Resultado desconhecido: [efeito que exige reconciliação ou nenhum]
Impedimento: [causa concreta ou nenhum]
Próxima ação: [verbo, alvo e entrada]
Teste da próxima ação: [procedimento e aprovação]
Leitura mínima: [até o necessário; ampliação justificada]

## Decisões e recursos
[Links às decisões vigentes, alternativas descartadas com motivo, recursos disponíveis.]

## Histórico relevante
| Data | Etapa | Mudança | Evidência | Próxima ação |
|---|---|---|---|---|
| [data] | [ID] | [efeito confirmado] | [local] | [ID] |
```

Atualize depois de um marco, decisão, dificuldade ou interrupção. Não mantenha registro de cada clique quando isso não ajuda a reconstruir a atividade. Se a evidência estiver indisponível, registre a limitação em vez de promover o estado para concluído. Ver [M09](../metodos/09-retomar.md).
