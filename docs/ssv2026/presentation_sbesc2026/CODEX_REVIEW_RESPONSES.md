# Respostas ao parecer crítico do Codex (v3 → v4)

Data: 2026-11-22. Parecer analisado: `CODEX_CRITICAL_REVIEW.md`.

- **Resultado:** gerei a **v4** (`SBESC2026_SSV_PreQ-BMC_v4.pptx`). A v3 está congelada em `versions/v3_20261122/`, junto com os documentos de Q&A da época.
- **Como conferi:** abri cada afirmação factual do parecer nos registros brutos em `/mnt/aosp/preqbmc_ext/output/` antes de aceitar.
- **O que não foi feito:** não rodei experimento novo e não alterei o paper nem o código de verificação.

Legenda: **ACEITO** = corrigido na v4 · **PARCIAL** = corrigido em parte, com motivo · **NÃO ACEITO** = mantido, com motivo.

## 1. Afirmações factuais conferidas

| Afirmação do Codex | Verificação | Veredito |
|---|---|---|
| A etapa de caixas de 06267 e de 04083 tem 605 VERIFIED e 84 FAILED | Confere: `005/box/proof/proof_summary.json` e `015/...`. São 42 `final_margin_*` e 42 `abstract_margin_witness_*`, ambos com `required_for_certificate: false`; as testemunhas também têm `does_not_imply_real_input_counterexample: true`. `final_status = ABSTRACTION_INCONCLUSIVE`. | **ACEITO.** "No obligation failed" era falso como afirmação universal. |
| O baseline monolítico usou o C compacto int16, na imagem de validação 3652 | Confere: `ssv_scalability_20260928/TABLES.md` ("direct ESBMC on compact C"), e a nota de `paper_text/table_verification_cost.tex`. | **ACEITO** |
| O piloto 3652 tem 58.695 harnesses, não 58.690 | Confere: `claude_hardened_complete` = 58.695 e 50.123 s (13,92 h); `codex_complete_check` = 58.690 e 43.303 s. Meu total misturava as duas execuções. | **ACEITO** |
| Afinidade `taskset -c 2-5`, uma thread; não há "um núcleo fixo" | Confere: `run_ordered.sh` | **ACEITO** |
| Build Baklava, release 15, SDK 35, preview 1 | Confere: `board_props_20260929.txt` | **ACEITO** (descrito como "Android 16 pre-release") |
| `free` mostra 3.744 MiB, contra os 2 GB da Tab. II | Confere: `board_vim3.txt` | **ACEITO como ressalva no Q&A.** O deck não cita a RAM da placa. |
| Envelope estático máximo de 33.948.696.576 | Confere: `accumulator_safety` em `proof_summary.json` | **ACEITO.** Substitui o meu "< 2^39" calculado à mão; o valor real é < 2^35. |
| A ordem real das instruções no loop é outra, e o int64 usa `ldr` | Confere: `loops.txt` (`ldrsh, add, ldrsh, mul, smulh, adds, mov, adc, cmp, b.ne`) | **ACEITO** |
| 1,27× é do int16 em uma passagem; em três passagens é 1,26× | Confere: 27,942/21,989 = 1,271 e 27,749/21,987 = 1,262 | **ACEITO** |
| p95 do int64 = 31,849 ms | Confere. Com duas casas, 31,85, igual ao `plot_images.py`. | **ACEITO** (o gráfico agora usa duas casas) |
| A 072 abortou às 13:19:45 e às 16:18:09 | Confere: `072/outcome.resource_abort.*.json` | **ACEITO.** A pendência está resolvida: a emenda 3 omitiu a 072 da lista. |
| Máximos em três passagens: 59,41 / 68,57 / 65,05 ms | Confere: `results_vim3.jsonl` | **ACEITO** (backup 25) |
| int16: 614.422 B de parâmetros, não 0,32 MB | 307.211 × 2 B = 614.422 B. O 0,32 MB vinha de outra contagem e estava errado para os valores armazenados. | **ACEITO no Q&A** |
| Participação da L2: 56,3% e 58,4% nos certificados de teste; o "69%" do paper não foi verificado | Confere: 6,66/11,82 e 11,97/20,48 (TABLES.md). Não achei de onde vem o 69%. | **ACEITO.** O backup 24 usa 56/58% e as notas citam os 57–69% do paper. |
| O tempo medido é encode + forward | Confere: `vim3_bench.c` | **ACEITO** |

## 2. Slide a slide

| Slide | Crítica | Veredito | O que mudou na v4 / motivo |
|---|---|---|---|
| 1 | Identificar quem apresenta | **NÃO ACEITO (por ora)** | O apresentador não está definido nos materiais. O README já pede essa decisão. |
| 2 | "Reduce memory" soa como resultado do estudo; fundir com o slide 3 | **PARCIAL** | Mudei para "can reduce". Não fundi os slides, porque o 2 situa o público de sistemas embarcados antes do exemplo numérico, e isso cabe nos 45 s. |
| 3 | "saturation at ±128" contradiz o clamp; tirar as pílulas e trocar o título | **PARCIAL** | Troquei a pílula por "16-bit clamp". Mantive as pílulas e o título: elas são justamente o que o C acrescenta à quantização, e a ressalva de que "o empate já aparece no modelo quantizado" está no slide desde a v2. |
| 4 | Mover a tabela de trabalhos relacionados para o backup | **NÃO ACEITO** | O pedido original exige "dedicate sufficient time to positioning", e o Revisor 3 do SSV cobrou a novidade. Reduzi o tempo de 65 s para 55 s e enxuguei a fala. |
| 5 | Tirar o rodapé sobre a outra publicação | **NÃO ACEITO** | O rodapé responde à diferença entre (2) e (10): a contribuição "per-layer" da versão submetida. Quem leu a (2) vai perguntar. |
| 6 | A seta ESBMC → VIM3 sugere que a garantia vale para o binário; a faixa repete o fluxo; a frase final é tautológica | **PARCIAL** | Acrescentei uma legenda ("the proof covers that source, not the binary or the int16 build") e troquei a frase final. A faixa fica: ela mostra a divisão entre o que é não confiável e o que é confiado, que a Fig. 1 do paper não mostra. A figura em si é do paper e não pode ser alterada. |
| 7 | "Byte" significa canal; a codificação acontece só na entrada | **ACEITO** | "every channel of the resized crop may change by one level, simultaneously"; "input layer: byte b → code b" |
| 8 | "Proves them on the verbatim C" está errado; de onde vem `upper` | **ACEITO** | "replays the endpoint arithmetic and checks monotonicity lemmas"; o comentário do código diz "VERIFIED fact"; a frase final menciona as 42 margens que as cadeias fecharam |
| 9 | Nem toda seta é a Eq. (5); L1–L5 vs L0–L4 | **ACEITO** | Camadas renomeadas para L0–L4, legenda por seta (3)/(5)/(6), nó "42 strict margins" |
| 10 | "ESBMC never checks the whole network" colide com o slide 13; "hardened" minimiza a lacuna | **ACEITO** | A frase final diz que Python liga os harnesses aos pesos e que os exports originais precisaram de verificações suplementares |
| 11 | Rótulo do split; 2,2 GHz é especificação; Android 16 | **ACEITO** | O split mostra treino/validação por trilha e o teste oficial separado; aparecem o gate de 90% e Q3.4; "one thread on the A73 cluster"; "Baklava pre-release" |
| 12 | **Crítica:** "no obligation failed" é falso; o 1/80 aparecia com pouco destaque | **ACEITO** | Título "One pair certified in the primary run, two after the rerun"; 1/80 e 2/80 com o mesmo peso; cartão "8 wrong at centre · 70 unresolved · no concrete counterexample; no falsification search run" |
| 13 | O baseline estava mal identificado; faltava a etapa de caixas; "24–48 reached" | **ACEITO** | Grupos nomeados (compact int16 · validation 3652 · interval / int64 reference · test · robustness); linha da etapa de caixas com "margins FAILED¹" e nota de rodapé; "24 verified; 48 attempted: out of memory" |
| 14 | O eixo a partir de 89,5% exagera a diferença; mistura de 1 e 3 passagens; "one pinned core"; "bit-exact" sem dizer entre quê | **ACEITO** | Contagens 7.075/7.066 na legenda; "one pass, encode + forward, affinity to the four A73 cores"; RSS de execução separada; título "Logits match the host"; rótulos com duas casas |
| 15 | Ordem esquemática; o int64 usa `ldr`; causalidade | **ACEITO** | Ordem real desmontada; "(int64: same, with ldr)"; "plausible contributor, not a measured cause" |
| 16 | Generalizar o diagnóstico de 2 imagens para os 54 casos; reduzir a 3 frases | **PARCIAL** | Removi a generalização nas notas. Mantive os seis cartões, porque cada um responde a uma pergunta provável. A fala foi reduzida às três limitações principais. |
| 17 | Repete "no obligation FAILED"; 1,27–1,44× atribuído ao certificado; causalidade | **ACEITO** | Os três achados foram reescritos: 1/80 e depois 2/80; "no concrete counterexample, and no falsification search"; 31,7 vs 22,0 ms (1,44×) para o int64; só o int16 reduz RSS |
| 18 | Agradecimento duplicado | **NÃO ACEITO** | As notas do 17 terminam com a transição; o agradecimento aparece uma vez, no 18. |
| 19 | O comentário "hidden layers only"; o resize fora da fronteira | **ACEITO** | Título "pseudocode for a hidden layer"; bullet do resize |
| 20 | "Verbatim"; 58.695 | **ACEITO** | — |
| 21 | Começar pelos 241 + 264; status ACCEPTED_WITH_SUPPLEMENT | **ACEITO** | — |
| 22 | O teto de 18/80 é do teste, não da validação | **ACEITO** | O teto subiu para junto da tabela; diagnósticos rotulados "two validation images"; "Not generalized to the 54 test pairs" |
| 23 | 50.851 abrange todos os shards; horário da 072 | **ACEITO** | O diagrama já separava os 2.720 da L4; nota sobre a 072 acrescentada |
| 24 | "Linear" e "caps don't help" soam como teoremas; 57–69% | **ACEITO** | "Observed cost per term", "in our runs", 56%/58% |
| 25 | Cabeçalhos de passagens; MB decimal; máximos por build | **ACEITO** | — |
| 26 | Fingerprint; especulação sobre Linux nas notas | **ACEITO** | Notas sem a especulação; fingerprint no Background |
| 27 | "Our monolithic baseline" dentro da linha do QNNVerifier | **ACEITO** | "Related C-level approach; our separate direct-ESBMC baseline (compact C)…"; "Comparison is qualitative" |
| 28 | Flags quebrando linha; envelope concreto | **ACEITO** | Uma flag por linha; 33.948.696.576 < 2^35 |
| 29 | Bibliografia | — | Sem mudança |

## 3. Ritmo e narrativa

- **ACEITO:** a fala estava longa demais. O campo *Say* das notas principais tinha cerca de 1.940 palavras, ≈ 15 min a 130 palavras/min. Encurtei as notas dos slides 6, 10, 11, 13, 16 e 17, e agora são cerca de 1.715 palavras (≈ 13,2 min), o que deixa folga para pausas e para o público ler a Fig. 2.
- **NÃO ACEITO:** chegar aos resultados em ~7 min movendo os slides 4 e 8 para o backup. O slide 8 é a base da pergunta mais provável ("o ESBMC verifica a rede?"), e o 4 é exigência do pedido. Redistribuí o tempo: −10 s no 4, −5 s no 9 e no 10; +5 s no 12 e no 13; +10 s no 14. O total continua em 15:00.
- **NÃO ACEITO (por ora):** abrir com a imagem 06267 do GTSRB. A ideia é boa, mas exige extrair a imagem do dataset e definir sua licença de uso no slide. Fica como opção.
- **PARCIAL:** as críticas de estilo ("Good question", "Fair", transições genéricas). Tirei essas aberturas das respostas reescritas. Não reescrevi todas as 45 respostas.

## 4. Documentos de Q&A

- **Banner de errata:** 01–06 receberam um aviso "v4 errata" no topo, com as nove correções que valem sobre o texto antigo.
- **Correções diretas:** as frases mais citáveis foram corrigidas no corpo do texto: Q2, Q4, Q5, Q7, Q12, Q13, Q15, Q18, Q22, Q27, Q28, Q33 e Q43 do arquivo 03, e as passagens de contraexemplo, baseline e overflow em 04 e 05.
- **Folha do púlpito:** o 07 foi **reescrito por inteiro**, porque é o que vai para o púlpito.
- **Versão anterior:** o conjunto da v3 está preservado em `versions/v3_20261122/qa_preparation/`.

## 5. Inconsistências do próprio paper (não editável) a saber responder

1. **§V-A, "no ESBMC obligation returned FAILED".** A frase é falsa se lida literalmente, porque a etapa de caixas teve falhas; a nota 4 da Tab. IV já indica isso. Resposta: "Every *required* obligation passed. The box stage's margin checks failed, which is why we needed the chains."
2. **§V-C, "certificate-linked reference implementation uses int16_t storage".** Está invertido: o manifesto mostra que o int64 é o arquivo vinculado ao certificado (`dd535f54…`).
3. **Tab. II, "2 GB LPDDR4".** A unidade testada mostra 3.744 MiB utilizáveis. Não confirmei a capacidade nominal; a prova não depende disso.
