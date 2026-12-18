# O que falta (prioridade decrescente)

## Lacunas do parecer ainda abertas
- **G2**: nenhum revisor humano, nenhuma segunda codificação independente. Fazer: codificador cego em todos os 107 (estrato e hipótese), humano em amostra estratificada (sugestão: os 6 diretos inteiros + 20 sorteados), então sim calcular concordância.
- **G1**: busca da rodada 1 não foi logada. Fazer: busca nova, com strings literais, data, base e contagem por string, em arXiv API, OpenAlex, Semantic Scholar, DBLP, ACL Anthology e, se houver acesso, Scopus e Web of Science. Deduplicar por DOI/arXiv id.

## Corpus
- 29 registros da rodada 1 nunca abertos (`assets/records_not_retrieved.csv`); 15 têm identidade provável inferida, não verificada. Abrir, ler e decidir.
- Registro 43 da busca complementar (OpenReview id EEc4Pn2GSa) não foi recuperado.
- 16 estudos da rodada 1 sem PDF no arXiv ficaram fora da auditoria numérica.
- 19 dos 26 estudos da rodada 2 foram lidos por resumo automático do texto completo. Reler no PDF.
- Surina et al. não traz tabela numérica no texto: extrair valores das figuras ou pedir aos autores.

## Medições que resolveriam mais (Seção 6 do paper)
Replicar o editor-swap com margem δ pré-declarada e informação igual nos braços; reproduzir as 20 rodadas do SpecRSI em tarefas de terceiros; testar aceleração em escala latente declarada; ligar D(k) aos parâmetros λ e β.

## Texto
- Declarar quem escreveu o parecer da v1; financiamento e conflitos do autor.
- Certeza da evidência não foi graduada formalmente (considerar GRADE adaptado).
- A escada nunca foi aplicada a um experimento novo: K, escala de L4 e δ não têm convenção.
- Regra do arXiv CS (31 out 2025): artigos de revisão e position papers pedem comprovação de aceite por pares.
