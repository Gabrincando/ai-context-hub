# EX06 — Comparar serviços fictícios sem confundir anúncio e medição

| Campo | Valor |
|---|---|
| ID | EX06 |
| Finalidade | Demonstrar referência local, comparação com critério de qualidade e estado de execução. |
| Escopo | Dois serviços inteiramente fictícios de busca documental; métricas e arquivos são inventados. |
| Estado | Exemplo preenchido; nenhum serviço foi instalado, iniciado ou medido. |
| Origem | [F01](../fontes/F01.md), [F03](../fontes/F03.md), [F02](../fontes/F02.md); aplicação de [D06](../dominios/infraestrutura.md). |

## Objetivo e limites

A equipe fictícia deseja buscar títulos em um acervo de 20 documentos sintéticos. Critérios: dez consultas conhecidas devem recuperar o título esperado; resposta em até dois segundos na amostra; consumo abaixo do limite previamente definido para a bancada. O serviço A já representa a referência funcional. O catálogo do serviço B anuncia maior velocidade.

Estado inicial do cenário: artefatos identificados por revisão, configuração registrada e dados fictícios idênticos para os dois candidatos. A comparação deve executar um candidato por vez. O anúncio é evidência de uma alegação do fornecedor fictício, não de desempenho local.

## Resultados inventados para discussão

| Candidato | Acertos na amostra | Maior tempo observado | Observação |
|---|---:|---:|---|
| A | 10 de 10 | 1,4 s | Atende aos critérios definidos |
| B | 8 de 10 | 0,7 s | Mais rápido; dois resultados incorretos |

Evidência X06-E1: conjunto sintético de entradas e respostas esperadas. X06-E2: tabela de resultados por consulta. X06-E3: configuração e revisão de cada execução. Decisão ilustrativa: manter A; investigar os dois erros de B antes de promover o candidato. A velocidade isolada não compensa o critério de qualidade não atendido.

## Ficha atômica preenchida

- **Ação X06-A1:** executar as dez consultas sintéticas em B com configuração registrada.
- **Pré-condição:** escopo do ensaio autorizado, referência preservada e apenas um candidato ativo.
- **Resultado observável:** dez linhas com entrada, saída, acerto e duração.
- **Verificação:** comparar cada saída à resposta esperada, mantendo as falhas no relatório.
- **Falha/limite:** se a execução parar após a sexta consulta, classificar o resultado como parcial; não reportar a média como ensaio completo.
- **Recuperação:** conferir processo e estado dos arquivos antes de repetir; preservar o registro parcial com identificação própria.
- **Próximo passo:** examinar os dois casos incorretos e decidir se existe ajuste justificado para novo ensaio.

O exemplo demonstra o contrato de medição, sem recomendar qualquer componente real. Um projeto real deve obter seus próprios recursos disponíveis, versões e resultados.

Percurso: [pesquisar](../metodos/02-pesquisar.md) → [comparar](../metodos/03-comparar.md) → [verificar](../metodos/07-verificar.md) → [retomar](../metodos/09-retomar.md).
