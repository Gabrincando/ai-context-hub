# Modelo de cobertura

ID: TPL-006 · Finalidade: tornar exame e lacunas verificáveis. Escopo: corpus, arquivos, comparações e validação. Estado: modelo aprovado. Origem: [F04](../fontes/F04.md), [F09](../fontes/F09.md).

```markdown
# Cobertura [conjunto/revisão]
ID: [COB-...]
Universo conhecido: [como a lista foi obtida e seus limites]
Data de corte: [...]
Critério de inclusão/deduplicação: [...]
| Item estável | Localizador | Exame realizado | Materiais não examinados | Conclusões permitidas |
|---|---|---|---|---|
| [ID] | [chat/host/turno/arquivo] | [seções e método] | [anexos/imagens/páginas] | [alcance] |
Contagens: [itens únicos, páginas, turnos; não misturar unidades]
Itens inacessíveis: [motivo e tentativa]
Cobertura suficiente para: [...]
Cobertura insuficiente para: [...]
Próxima ampliação útil: [lacuna e motivo; não pesquisar por volume]
```

Fim da paginação comprova somente que a ferramenta não expôs outra página naquela leitura. Não comprova revisão de anexos, saídas antigas de ferramentas ou documentos ligados. Use `parcial` para uma leitura seletiva e identifique quais conclusões dependem dela. A [cobertura deste hub](../fontes/README.md) é um exemplo real.
