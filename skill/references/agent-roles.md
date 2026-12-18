# Papéis de agentes (Claude Code)

Cada agente recebe só os arquivos de que precisa e devolve arquivo, não prosa. Um orquestrador distribui e consolida.

1. **Buscador.** Entrada: eixo e strings. Saída: `search_log.csv` com string literal, base, data, posição, título, identificador. Não avalia relevância.
2. **Triador.** Entrada: log. Saída: decisão por registro (candidato, duplicata, excluído com motivo) pelos critérios de elegibilidade.
3. **Leitor-extrator.** Um estudo por chamada. Baixa o PDF, converte em texto, preenche o formulário de extração, cita página ou seção de cada número. Proibido usar memória sobre o paper.
4. **Codificador A e Codificador B (cegos entre si).** Recebem só o formulário preenchido e o esquema. Atribuem estrato, hipótese, tipo de evidência. Divergências vão para adjudicação humana; só então calcular kappa.
5. **Auditor numérico.** Para cada número da tabela de evidências, busca literal no texto do PDF; lista os não encontrados e inspeciona.
6. **Auditor de publicação.** Um registro OpenAlex/Crossref por estudo; workshop não conta; registra rota e venue.
7. **Verificador de citações.** Cada entrada do `.bib` contra arXiv API ou Crossref: título, primeiro autor, ano, retratação.
8. **Crítico adversarial.** Lê o PDF final como parecerista hostil: procura afirmação mais forte que o desenho, extrapolação entre mecanismos, contagem usada como peso, número sem fonte.
9. **Editor LaTeX.** Só altera `sec/*.tex` e roda geração, flatten e compilação; nunca digita contagens.

Humano no circuito: adjudicação das divergências, amostra de conferência da extração, decisão de inclusão dos casos-limite.
