# Erros cometidos e como evitá-los

| Erro | Como apareceu | Regra |
|---|---|---|
| Pico citado como final | SICA "17% -> 53%": 0,53 é o pico (iteração 14), 0,51 a última | Ler a tabela, não o abstract |
| Comparação final lida como tendência | Hyperagents 0,640 vs 0,610 chamado de teste de composição | Só há teste de tendência se g_k for medido por geração |
| Generalização indevida | "loops em pesos param em 4 rodadas": STaR rodou 16 (reiniciando do modelo base), SpecRSI 20 | Restringir a afirmação ao mecanismo |
| Colapso extrapolado | Disse que nenhum resultado com verificador mostrava melhora; Yi et al. mostram 40 rodadas de melhora com verificador externo | Condição por mecanismo; ler experimentos, não só teoremas |
| Benchmarks de dificuldade diferente comparados | Mendel GM: gap evolução vs hold-out lido como efeito de seleção | Só comparar no mesmo benchmark |
| Estimativa condicional como teto | Cunningham 9% é conta de padaria condicional ao modelo | Citar com a qualificação dos autores |
| Versão errada do paper | Thompson: linha citava v1 (2020), v2 (2022) tem outros números | Registrar a versão lida |
| Número sem fonte | Sanderson 3,48x e 1,80x não estão no PDF atual | Busca literal de cada número no PDF |
| Status de publicação desatualizado | 18 "preprints" já publicados | Checar OpenAlex/Crossref por DOI do arXiv, um registro por vez |
| Incluído só pelo abstract | Dois estudos da rodada 2, corrigido relendo o PDF | read_mode obrigatório |
| Nota de força misturada | A/B/C juntava status editorial, tipo e qualidade | Campos separados |
| Limiar errado | Inflação por seleção usada como limiar do ganho auditado | É diagnóstico do score de dev |
| Sobrenome composto no BibTeX | "Gumbau Mezquita" virou "Mezquita" | Usar `Sobrenome, Nome` |

## Técnica
- OpenAlex por DOI: `https://api.openalex.org/works/doi:10.48550/arXiv.<id>?select=title,ids,best_oa_location,locations`, um por vez.
- Texto: baixar PDF do arXiv e `pdftotext -layout`; buscar números literalmente.
- Tabelas LaTeX geradas por script; escapar título externo antes de truncar; `\\*` e sem `\midrule` para não órfã cabeçalho em longtable.
