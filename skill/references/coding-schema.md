# Esquema de codificação e formulário de extração

## Elegibilidade
Estudo primário (sistema implementado, medição, experimento, teorema, modelo calibrado ou análise conceitual de limites) que responde diretamente a um dos sete eixos, com texto completo lido. Excluídos: ensaios sem dados, notícias, cenários, propostas sem resultado, fontes secundárias, textos só com abstract acessível. Todo excluído é listado com motivo.

## Sete eixos
1 sistemas que se modificam; 2 capacidade de P&D em IA e aceleração observada; 3 loops por dados e pesos; 4 verificação e reward hacking; 5 limites conhecidos de LLMs; 6 limites formais; 7 economia do feedback.

## Formulário de extração (um por estudo)
- o que o loop modifica ou o que o estudo mede
- pesos do modelo base: congelados, atualizados (quantas rodadas), reiniciados
- desenho de avaliação: hold-out da seleção? avaliador independente?
- resultado quantitativo, com unidade e número de runs
- o improver foi comparado com o predecessor? como?
- limitações declaradas pelos autores
- modo de leitura (`read_mode`) e versão lida (arXiv vN)

## Campos de `studies.csv`
- `stratum`: D direto (compara improver anterior e posterior), I indireto (mecanismo ou produto sem a comparação), C contexto, T teoria, M meta-pesquisa
- `hypothesis`: H1, H2, H4, context (numeração v3: H1 ganho, H2 persistência, H3 aceleração, H4 regime supercrítico). Regra: D ou M -> H1; eixo 7 -> H4; eixos 1, 3, 4 -> H2; resto context. H3 não tem balde mecânico: nenhum estudo reporta a grandeza que a decide; a evidência sobre aceleração é lida das trajetórias multi-rodada do estrato direto. (Arquivos da v2 usavam H3 para o balde do eixo 7, hoje H4.)
- `direction`: S, M, A, N (legado da v1, só descritivo)
- `evidence_type`: E experimento, T teorema, M modelo calibrado, C conceitual, R relato não verificável por terceiros, X meta-pesquisa
- `peer_reviewed` e `venue`: confirmado só em registro (comentário do arXiv, Crossref, OpenAlex, página de anais). Workshop não conta
- `family` e `family_representative`: estudos que compartilham experimento, linhagem ou benchmark
- `stratum_coder2`, `base_coder2`: codificação do segundo auditor (ChatGPT, não cego)

## Risco de viés nos estudos diretos (seis domínios)
mesmo ponto de partida e orçamento; avaliação fora da seleção; número de runs independentes; incerteza reportada; informação igual nos dois braços; replicação por outro grupo.

## Nove métricas de relato
ganho do improver; melhoria cumulativa por geração; aceleração recursiva; gap de generalização (dev menos auditoria); ganho normalizado por compute; taxa de intervenção humana; transferência entre domínios; retenção de capacidade; taxa de replicação independente.

## Teste estatístico de L2
Diferenças pareadas por tarefa hold-out, média por run, runs como unidade de replicação, t com R-1 graus de liberdade, margem δ declarada antes. Não significância não é equivalência.
