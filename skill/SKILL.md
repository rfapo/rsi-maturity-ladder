---
name: rsi-evidence-review
description: Continua e melhora a pesquisa do Paiva sobre viabilidade de Recursive Self-Improvement (escada L0-L5, corpus de 107 estudos, paper v2). Use ao ler, codificar ou auditar estudos de RSI, atualizar o paper ou montar agentes para essa revisão.
---

# RSI evidence review

Projeto: paper "On the Viability of Recursive Self-Improvement in AI: A Maturity Ladder and a Structured Evidence Review" (v2, 18 dez 2026). O pacote completo do projeto (fontes LaTeX, dados, notas, código) vem no zip `rsi-project-files.zip`; descompacte-o e trabalhe dentro dele. Esta skill traz o protocolo, as regras e os pontos em aberto.

## Regras que não se negociam

1. **Ler antes de considerar.** Nenhum estudo entra no corpus só pelo abstract. Registre em `read_mode` como cada um foi lido (texto do PDF inteiro, seções, resumo automático).
2. **Não inventar.** Todo número citado tem de existir na fonte. Número derivado por nós é marcado como "our evaluation".
3. **Verificar na fonte o que terceiros afirmam** (pareceres, outras IAs, surveys) antes de usar.
4. **Não declarar o que não foi feito.** Nunca chamar de revisão sistemática, dupla revisão cega ou revisão humana enquanto não houver. Não calcular kappa entre codificadores que viram um ao outro.
5. **Contagem de votos não pesa evidência.** Contagens por direção são só descrição, sempre com a tabela de sensibilidade.
6. **Citações**: cada referência conferida em registro (arXiv API, Crossref, OpenAlex) com título e primeiro autor; retratações checadas.

## O arcabouço (não mudar sem motivo forte)

- Quantidade central: `D(k) = E_s[u(I_k(s,B)) - u(I_0(s,B))]`, mesmo ponto de partida, mesmo orçamento, avaliador independente; `g_k = D(k) - D(k-1)`.
- Escada: L0 automação assistida; L1 autoaperfeiçoamento do produto; L2 ganho do improver (`D(k) > δ`); L3 sustentado (`g_k > 0` até K); L4 acelerado (`g_{k+1} > g_k` em escala declarada); L5 regime supercrítico em modelo dinâmico.
- Hipóteses: H1 = L2, H2 = L3, H3 = L5.
- `r = λ/β > 1` é critério só de L5. Com `0 < β-λ < 1` os incrementos crescem sem explosão.
- Inflação por seleção (loop nulo) é diagnóstico do score de desenvolvimento, nunca limiar para ganho auditado.
- Substrato depende do mecanismo: pesos congelados; retreino só em saídas (degrada); acumulação (erro limitado); filtrado por verificador externo (melhora até o que o verificador sabe); self-play com verificador executável; atualização sequencial (plasticidade/esquecimento).

Detalhes e esquema de codificação: `references/coding-schema.md`.

## Fluxo de trabalho

1. Leia `references/session-state.md` (estado, decisões, números finais) e `references/open-work.md` (o que falta).
2. Para estudo novo: buscar com consulta logada literalmente, triar, ler no PDF, extrair pelo formulário de `references/coding-schema.md`, anotar em `notes/v2_extractions.md` no mesmo formato.
3. Acrescentar o estudo em `new_studies.json` (ou no CSV mestre) e rodar `scripts/build_master.py` e depois `scripts/generate_tables.py`. Eles regeneram `studies.csv`, as tabelas LaTeX e as macros `\n...`. Nunca editar números à mão no `.tex`.
4. Atualizar o texto em `v2/sec/*.tex`, rodar `scripts/flatten.py` (confere citações, labels e figuras) e compilar (`pdflatex`, `bibtex`, `pdflatex` duas vezes).
5. Conferir o PDF página a página e registrar a mudança no Apêndice E (histórico de revisão).

Os scripts foram escritos para o ambiente da sessão original: leem caminhos por `CS_WORKDIR` e `.cache/v2_inputs`. Ajuste as constantes de caminho no topo antes de rodar na sua máquina.

## Agentes sugeridos no Claude Code

Papéis e instruções prontas em `references/agent-roles.md`: buscador, leitor-extrator, codificador independente, auditor de números, auditor de publicação, verificador de citações, crítico adversarial e editor LaTeX. O ganho principal sobre a v2 é ter um segundo codificador **cego** ao primeiro e um humano conferindo uma amostra.

## Erros já cometidos (não repetir)

Lista em `references/lessons.md`. Os mais caros: citar o pico do abstract como valor final; chamar comparação de resultados finais de teste de tendência; generalizar "colapso" para loops com verificador; ler só o abstract e incluir; usar status "preprint" sem checar publicação.
