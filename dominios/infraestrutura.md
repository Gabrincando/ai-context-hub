# Infraestrutura e IA local com estados verificáveis

| Campo | Valor |
|---|---|
| ID | D06 |
| Finalidade | Planejar, comparar e validar componentes sem confundir catálogo, compatibilidade e desempenho observado. |
| Escopo | Ambientes locais, modelos, runtimes, serviços e integrações; valores e versões precisam de verificação no projeto atual. |
| Estado | Procedimento de biblioteca; não constitui autorização para instalação, download, carga de modelo ou mudança de configuração. |
| Origem | [F01](../fontes/F01.md): plano detalhado, etapas atômicas e recuperação. [F03](../fontes/F03.md): hardware e confiabilidade de fontes. [F02](../fontes/F02.md): execução transferível e custo. |

## Reconhecer o ambiente presente

Comece pelo [método de início](../metodos/01-iniciar.md), localizando documentação e estado canônico. Registre quais processos ou serviços já estão ativos, versões instaladas e recursos disponíveis que influenciam a tarefa. Uma fotografia anterior do hardware ajuda a localizar verificações, mas não prova memória livre, configuração ou disponibilidade atuais.

Determine primeiro o papel esperado do componente: pesquisa em português, consulta documental, geração de código, imagem, áudio ou execução de ferramentas. Um candidato pode ser adequado a um papel e inadequado a outro. Defina critérios de qualidade e tempo antes de comparar nomes, tamanhos ou resultados de terceiros.

## Distinguir três camadas de evidência

Na [pesquisa](../metodos/02-pesquisar.md), separe o que o fornecedor declara, o que o artefato contém e o que o ambiente executa. Disponibilidade de um arquivo não demonstra suporte do runtime; uma opção documentada não prova que esteja ativa; ativação não garante ganho útil. Registre cada camada com sua própria evidência e estado.

Para modelos, documente procedência quando ela alterar a avaliação: base, treinamento ou adaptação, quantização, revisão e backend. Rótulos de comportamento não substituem qualidade, compatibilidade ou permissões. O modelo escolhido e a autorização para ferramentas pertencem a decisões separadas. Catálogos e relatos comunitários podem descobrir candidatos; medições locais exigem um ensaio próprio.

## Comparar o custo completo

Use o [método de comparação](../metodos/03-comparar.md) com critérios comuns. Considere armazenamento, memória de execução, contexto utilizado, buffers, componentes adicionais e serviços residentes. Tamanho do arquivo não é consumo total. O contexto máximo anunciado também não representa o contexto que cabe ou funciona adequadamente no equipamento disponível.

Inclua custo de preparação, latência, qualidade na tarefa e facilidade de recuperação. Uma alternativa mais rápida pode exigir operação mais complexa; outra pode reduzir manutenção com uma diferença tolerável de desempenho. Registre a prioridade escolhida. Não atribua números precisos a um ambiente apenas por semelhança com uma configuração publicada.

## Planejar uma alteração por resultado

Antes de qualquer mudança material, identifique alvos, versão, pré-condições, efeito esperado, verificação e recuperação. Reutilize o registro canônico de progresso. Pelo [método de decomposição](../metodos/05-decompor.md), separe inspeção, preparação, instalação ou configuração, ativação e avaliação quando seus efeitos puderem falhar de maneira independente.

Downloads, instalações e mudanças de roteamento dependem do escopo autorizado atual. Uma etapa de pesquisa não deve promovê-los silenciosamente a execução. Quando a implementação já estiver autorizada, avance na sequência delimitada sem repetir aprovações desnecessárias. Se uma condição material mudar, reconcilie o plano antes de aplicar a operação afetada.

## Medir de modo comparável

Estabeleça uma referência e altere uma variável principal por ensaio quando isso for viável. Registre artefato/revisão, configuração, contexto efetivo, entradas, duração, uso de recursos, qualidade e falhas relevantes. Serialize tarefas pesadas quando a concorrência distorcer o resultado ou comprometer o ambiente. Um sucesso isolado não demonstra estabilidade em todos os cenários.

Use o [método de verificação](../metodos/07-verificar.md) para distinguir teste estrutural, inicialização bem-sucedida, execução de tarefa e comparação com a referência. Mantenha erros, repetições ou resultados incorretos na análise; não escolha a alternativa só pela melhor medição de velocidade. Declare quantas observações sustentam a conclusão.

## Interromper e recuperar com estado conhecido

Quando uma operação parar, não a repita antes de verificar processos, arquivos, configuração e registro. Um comando interrompido pode ter produzido parte de seu efeito. Use o [método de retomada](../metodos/09-retomar.md) para classificar concluído, parcial, não executado ou desconhecido.

Ao encerrar, registre o estado final, limpeza necessária e próxima ação. Preserve uma referência funcional e um caminho de recuperação adequado à mudança. O [exemplo EX06](../exemplos/06-infraestrutura.md) usa um serviço fictício para demonstrar a separação entre catálogo e medição, sem recomendar componente real ou executar instalações.
