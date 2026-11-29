# Plano de Estudos — PreQ-BMC (LADC 2026 & SBESC SSV 2026)

Este documento estabelece dois roteiros pedagógicos estruturados para dominar a fundamentação formal, a metodologia de síntese/verificação, as métricas experimentais e a sustentação em bancas examinadoras dos artigos **LADC 2026** e **SBESC SSV 2026**.

---

## Roteiro 1: Preparação Rápida (3 Dias) — Foco em Apresentações e Q&A

Projetado para quem precisa apresentar os trabalhos, defender a dissertação ou responder a perguntas técnicas difíceis de revisores e banca examinadora em curto prazo.

### Dia 1: LADC 2026 — Síntese por Pré-Imagens, Contratos e Verificação por Blocos

* **Bloco Manhã (3h): Leitura Crítica do Manuscrito LADC e Slides**
  * Ler o artigo final: [`00_Meus_Artigos/LADC_2026_PreQ-BMC_CameraReady_v9.pdf`](00_Meus_Artigos/LADC_2026_PreQ-BMC_CameraReady_v9.pdf).
  * Focar nas Seções 3 (Methodology), 4 (Preimage-Guided Synthesis & Contracts) e 5 (Experimental Evaluation).
  * Examinar a apresentação: [`00_Meus_Artigos/Apresentacao_LADC2026_PreQ-BMC_UFAM_final.pdf`](00_Meus_Artigos/Apresentacao_LADC2026_PreQ-BMC_UFAM_final.pdf) (atenção aos slides 6, 8, 10 e 12).
* **Bloco Tarde (3h): Mecânica Formal dos Contratos e Verificação por Blocos**
  * Entender os contratos *assume-guarantee*: para cada camada $\ell$, o harness verifica que se a entrada está no contrato de entrada admissível $A_{in}^{[\ell]}$, a saída com aritmética de ponto fixo em C cairá dentro de $A_{out}^{[\ell]}$.
  * Entender a verificação por blocos de neurônios: a camada densa é decomposta em blocos independentes de neurônios de saída (e.g. tamanho $\beta = 1$ neurônio por consulta).
  * Fixar a métrica de escalabilidade: no MNIST 10, reduzir o bloco de 5 neurônios para 1 neurônio reduziu o tempo máximo de consulta da camada oculta de **68,5 s para 2,6 s** e o pico de memória RSS de **610 MiB para 190 MiB**.
* **Bloco Noite (2h): Domínio Codificado (26/26) vs Deployed Transfer (1/10)**
  * Fixar a distinção essencial: **26/26** representa contratos de camadas verificados no domínio codificado de inteiros ($A_{in} = q(B_\epsilon(x))$) em 26 regiões (10 Toy, 3 Fashion-MNIST, 13 MNIST).
  * Compreender a proveniência do resultado **1/10**: refere-se a uma campanha preliminar histórica (amostra 3 do MNIST, com raios variados) avaliada sob o critério estrito de transferência deployed com round-to-nearest float32 endpoints. **Não é um subconjunto dos 26 nem uma comparação pareada.**
  * Ler o artigo [`01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf`](01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf) para embasar a defesa de por que verificar C é indispensável.

---

### Dia 2: SBESC SSV 2026 — Rede Convolucional, CROWN e Deploy no Android Automotive

* **Bloco Manhã (3h): Leitura Crítica do Manuscrito SBESC e Slides**
  * Ler o artigo final: [`00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf`](00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf).
  * Focar no modelo: CNN restrita 8x8 RGB em GTSRB (Conv2D -> ReLU -> Flatten -> Dense).
  * Examinar a apresentação: [`00_Meus_Artigos/Apresentacao_SBESC2026_SSV_PreQ-BMC_v6.pdf`](00_Meus_Artigos/Apresentacao_SBESC2026_SSV_PreQ-BMC_v6.pdf) (atenção às figuras de pipeline e aos resultados da placa Khadas VIM3).
* **Bloco Tarde (3h): O Finder CROWN e os Resultados Formais (1/80 e 2/80)**
  * Ler os slides do Huan Zhang: [`05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf`](05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf) para entender a diferença entre IBP (caixas soltas) e CROWN (relações lineares simbólicas).
  * Entender por que o CROWN chain propõe, mas o ESBMC certifica: o CROWN opera no nível abstrato real/ponto flutuante; o ESBMC verifica a implementação em código ANSI C com aritmética inteira saturada/arredondada.
  * Dominar os números: **1/80** na campanha primária e **2/80** após a retomada; 54 regiões foram inconclusivas no finder CROWN e 16 falharam por limites de memória (memout).
* **Bloco Noite (2h): Desempenho no ARM Cortex-A73 e o que o `objdump` Mostra**
  * Por que o int64 foi mais lento que o float32 no Khadas VIM3?
    1. O código gerado em C utiliza aritmética escalar pura de 64 bits em laços aninhados.
    2. A inspeção com `objdump` confirma que o compilador Clang/GCC da NDK **não vetorizou** os laços (ausência de instruções SIMD Neon como `vld1`, `vadd`, `vmla`), operando em registradores escalares.
    3. Em contrapartida, as bibliotecas float32 utilizam núcleos BLAS altissimamente otimizados e vetorizados para a arquitetura ARM64.
  * O que o `objdump` NÃO prova: não prova tempos de pior caso (WCET) nem analisa stalls de pipeline microarquiteturais.

---

### Dia 3: Síntese Cruzada, Trusted Base e Simulação de Q&A de Banca

* **Bloco Manhã (3h): Estudo Detalhado do Documento de Perguntas Difíceis**
  * Ler integralmente o arquivo [`PERGUNTAS_DIFICEIS.md`](PERGUNTAS_DIFICEIS.md) (todas as 22 perguntas e respostas).
  * Memorizar a Trusted Computing Base (TCB) de cada artigo:
    - *LADC:* ESBMC, frontend Clang do ESBMC, solver SMT (Z3/Boolector), gerador de código C do PreQ-BMC, script de composição de contratos.
    - *SBESC:* ESBMC, backend C, compilador da NDK (para execução no alvo), adb e kernel Linux do AAOS.
* **Bloco Tarde (3h): Diferenças com Ferramentas da Literatura**
  * *Quadapter (FM 2024):* introduziu síntese por pré-imagem com DeepPoly e MILP, mas opera apenas no modelo abstrato sem verificar a semântica real de software compilado.
  * *CEG4N (IEEE TCAD 2024):* refina quantização via contraexemplos do ESBMC, mas foca em equivalência top-1/argmax entre redes, não em robustez local sob raio $\epsilon$.
  * *QNNVerifier (2021):* verifica QNNs monolíticas com ESBMC, mas sofre de explosão combinatória imediata por não particionar em blocos nem sintetizar formatos guiados por preimagens.
  * *QEBVerif (CAV 2023):* verifica limites de erro de aproximação (DRA), não código C nem robustez local.
* **Bloco Noite (2h): Simulação de Apresentação e Encerramento**
  * Praticar a apresentação oral cronometrada (15-20 minutos).
  * Ter na ponta da língua:
    1. "Robustez local verificada em C não equivale a segurança veicular ISO 26262/21448."
    2. "26/26 e 2/80 são experimentos distintos com redes, domínios e propriedades diferentes."
    3. "Inconclusivo não é contraexemplo."

---

## Roteiro 2: Aprofundamento (4 Semanas) — Domínio dos Fundamentos

Projetado para formação sólida em métodos formais aplicados a redes neurais, com um exercício prático por semana.

### Semana 1: SMT, Bounded Model Checking e Aritmética de Ponto Fixo
* **Objetivo:** Compreender a formulação de programas C em lógica de primeira ordem, bit-vectors e model checking limitado.
* **Leituras Obrigatórias:**
  1. [`01_Fundamentos_Formais/C01_SMT-Based_Bounded_Model_Checking_for_Embedded_ANSI-C_Software_Cordeiro_et_al._ASE_2009.pdf`](01_Fundamentos_Formais/C01_SMT-Based_Bounded_Model_Checking_for_Embedded_ANSI-C_Software_Cordeiro_et_al._ASE_2009.pdf).
  2. [`01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf`](01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf).
  3. [`01_Fundamentos_Formais/C03_An_SMT_Theory_of_Fixed-Point_Arithmetic_Baranowski_et_al._IJCAR_2020.pdf`](01_Fundamentos_Formais/C03_An_SMT_Theory_of_Fixed-Point_Arithmetic_Baranowski_et_al._IJCAR_2020.pdf).
  4. Capítulos 3 e 6 de *Decision Procedures* (B01) ou tutorial *The Z3 Guide* (C07).
* **Conceitos-Chave:** SSA, unwinding assertions, overapproximation de loops, representação `_BitInt` / bit-vector, overflow assinado (two's complement), rounding half-away-from-zero.
* **Exercício Prático 1:**
  * Implementar em ANSI C um neurônio simples de produto escalar $y = \text{ReLU}\left(\sum_{i=1}^4 w_i x_i + b\right)$ em ponto fixo Q7.8 (inteiros de 16 bits com acumulador de 32 bits).
  * Escrever um harness para o ESBMC contendo asserções de ausência de overflow no acumulador e verificação de monotone clamp. Executar o ESBMC e analisar a prova gerada.

---

### Semana 2: Domínios Abstratos e Propagação de Limites (DeepPoly e CROWN)
* **Objetivo:** Entender a sobreaproximação geométrica de ativações ReLU e por que caixas simples perdem correlação.
* **Leituras Obrigatórias:**
  1. [`02_LADC_Preimagens_e_Sintese/L02_An_Abstract_Domain_for_Certifying_Neural_Networks_DeepPoly_POPL_2019.pdf`](02_LADC_Preimagens_e_Sintese/L02_An_Abstract_Domain_for_Certifying_Neural_Networks_DeepPoly_POPL_2019.pdf).
  2. [`03_SBESC_CROWN_Embedded/S01_Efficient_Neural_Network_Robustness_Certification_with_General_Activation_Functions_CROWN_.pdf`](03_SBESC_CROWN_Embedded/S01_Efficient_Neural_Network_Robustness_Certification_with_General_Activation_Functions_CROWN_.pdf).
  3. [`03_SBESC_CROWN_Embedded/S02_Beta-CROWN_Efficient_Bound_Propagation_with_Per-neuron_Split_Constraints_NeurIPS_2021.pdf`](03_SBESC_CROWN_Embedded/S02_Beta-CROWN_Efficient_Bound_Propagation_with_Per-neuron_Split_Constraints_NeurIPS_2021.pdf).
  4. Slides [`05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf`](05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf).
  5. Assistir ao vídeo [`V01: AAAI 2022 Tutorial`](https://www.youtube.com/watch?v=-EKQhkMHWVU) (Partes I e II).
* **Conceitos-Chave:** Interval Bound Propagation (IBP), relaxação linear convexa de triângulo para ReLU, substituição reversa (backsubstitution), domínio abstrato de poliedros DeepPoly.
* **Exercício Prático 2:**
  * Calcular manualmente (no papel ou em script Python simples) os limites de saída de uma rede de 2 camadas com 2 entradas e 2 neurônios ocultos sob IBP (caixas de intervalo) versus relaxação CROWN.
  * Demonstrar algebricamente que o IBP produz limites estritamente mais frouxos que o CROWN devido à perda da dependência linear cruzada entre neurônios.

---

### Semana 3: Síntese de Quantização por Pré-Imagens e Refinamento
* **Objetivo:** Dominar a mecânica de cálculo de pré-imagens via MILP e a formulação de contratos assume-guarantee entre camadas.
* **Leituras Obrigatórias:**
  1. Artigo Quadapter (FM 2024 - L01; ver [`FALTANTES.md`](FALTANTES.md)).
  2. [`02_LADC_Preimagens_e_Sintese/L04_Counterexample_Guided_Neural_Network_Quantization_Refinement_CEG4N_TCAD_2024_preprint.pdf`](02_LADC_Preimagens_e_Sintese/L04_Counterexample_Guided_Neural_Network_Quantization_Refinement_CEG4N_TCAD_2024_preprint.pdf).
  3. [`02_LADC_Preimagens_e_Sintese/L06_QEBVerif_Quantization_Error_Bound_Verification_of_Neural_Networks_CAV_2023.pdf`](02_LADC_Preimagens_e_Sintese/L06_QEBVerif_Quantization_Error_Bound_Verification_of_Neural_Networks_CAV_2023.pdf).
  4. Dissertação de Mestrado: [`00_Meus_Artigos/Dissertacao_Mestrado_UFAM_Joao_Victor_PreQ-BMC.pdf`](00_Meus_Artigos/Dissertacao_Mestrado_UFAM_Joao_Victor_PreQ-BMC.pdf) (Capítulos 3 e 4).
* **Conceitos-Chave:** Pré-imagem exata versus sob-aproximação MILP, restrição de admissibilidade backward, cortes de margem, refinamento CEGAR, decomposição de contratos por camada.
* **Exercício Prático 3:**
  * Inspecionar o código de síntese do PreQ-BMC em `src/synthesis/preqbmc.py` e `src/synthesis/solver_backend.py`.
  * Identificar exatamente onde o solver CBC é instanciado, como a formulação MILP define a região pré-imagem sob a restrição de manter a classe correta, e como o formato $Q/I/F$ é selecionado.

---

### Semana 4: Deploy em Hardware Edge, Otimizações ARM e Limitações de Segurança
* **Objetivo:** Compreender a física do deploy embarcado: microarquitetura ARM, instruções Neon SIMD, medições de energia/latência e limites regulatórios.
* **Leituras Obrigatórias:**
  1. [`03_SBESC_CROWN_Embedded/S03_Quantization_and_Training_of_Neural_Networks_for_Efficient_Integer-Arithmetic-Only_Inferen.pdf`](03_SBESC_CROWN_Embedded/S03_Quantization_and_Training_of_Neural_Networks_for_Efficient_Integer-Arithmetic-Only_Inferen.pdf).
  2. [`03_SBESC_CROWN_Embedded/S04_A_Survey_of_Quantization_Methods_for_Efficient_Neural_Network_Inference_Gholami_et_al._aut.pdf`](03_SBESC_CROWN_Embedded/S04_A_Survey_of_Quantization_Methods_for_Efficient_Neural_Network_Inference_Gholami_et_al._aut.pdf).
  3. Guias oficiais ARM Neon: links em S05 e S06.
  4. Padrões ISO 21448 (SOTIF) e ISO 26262: seções metodológicas em [`00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf`](00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf).
* **Conceitos-Chave:** Registradores SIMD de 128 bits ARM Neon, auto-vetorização, trade-offs de largura de palavra (int8 vs int16 vs int64), diferenças entre tempo de CPU e tempo de parede em multithread, insuficiência de percepção (SOTIF) vs falhas de software.
* **Exercício Prático 4:**
  * Inspecionar o script de replay e benchmarking em dispositivo Android: `src/scripts/run_ssv_android_device.py`.
  * Analisar como o bundle de replay é empacotado, como a integridade por SHA-256 é garantida antes de enviar para o dispositivo via ADB, e como o relatório final distingue o tempo de inferência bruto das medições de energia por integração trapezoidal.
