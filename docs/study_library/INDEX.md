# Índice Geral da Biblioteca de Estudos — PreQ-BMC (LADC 2026 & SBESC 2026)

Esta biblioteca foi organizada especificamente para apoiar o estudo aprofundado, a preparação de apresentações e a sustentação técnica em bancas e defesas dos dois artigos do framework **PreQ-BMC**:
1. **LADC 2026:** *Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks*.
2. **SBESC SSV 2026:** *Verified Edge AI for Android Automotive: Deployment-Aware Verification of Fixed-Point Neural Networks*.

> [!IMPORTANT]
> **Distinção Fundamental entre os Dois Trabalhos:**
> Não misture os escopos, domínios, denominadores ou garantias formais dos dois artigos.
> - **LADC 2026:** Redes densas (MLP/Fully Connected em MNIST e Toy), verificação por blocos de neurônios via ESBMC, composição por contratos assume-guarantee entre camadas, 26/26 contratos verificados no domínio codificado de inteiros ($A_{in}$), e resultado histórico separado de 1/10 de transferência no domínio real.
> - **SBESC SSV 2026:** Rede convolucional restrita (CNN 8x8 RGB em GTSRB), verificação bit-precise direta de C, cadeia CROWN no finder e ESBMC para certificação exata de robustez local, medições físicas em placa Khadas VIM3 (ARM Cortex-A73) sob Android Automotive (AAOS), resultado de 1/80 na campanha primária e 2/80 após retomada.

---

## Estrutura da Biblioteca

```text
docs/study_library/
├── 00_Meus_Artigos/           # Artigos do autor (LADC, SBESC, Dissertação, Slides)
├── 01_Fundamentos_Formais/    # SMT, Bounded Model Checking e semântica de C
├── 02_LADC_Preimagens_e_Sintese/ # DeepPoly, MILP preimages, Quadapter, CEG4N, QEBVerif
├── 03_SBESC_CROWN_Embedded/   # CROWN, quantização de ponto fixo, ARM Neon, ISO 26262/21448
├── 04_Livros_e_Tutoriais/     # Livros clássicos de Model Checking, Z3 e SMT
├── 05_Aulas_e_Slides/         # Slides oficiais, palestras e guia de vídeos (VIDEOS.md)
├── 06_Links_Adicionais/       # Metadados e links complementares
├── 07_Notas_e_Exercicios/     # Anotações de estudo e exercícios práticos
├── INDEX.md                   # Este índice navegável
├── DOWNLOAD_STATUS.csv        # Registro detalhado de integridade e SHA-256
├── PLANO_DE_ESTUDOS.md        # Roteiros: Rápido (3 dias) e Aprofundamento (4 semanas)
├── PERGUNTAS_DIFICEIS.md      # Mais de 20 perguntas técnicas e respostas completas
└── FALTANTES.md               # Detalhamento de itens faltantes e passos de obtenção legal
```

---

## 00. Meus Artigos e Apresentações (Repositório Local)

Esta pasta reúne as versões finais submetidas (*camera-ready*), versões arquivadas de repositório, a dissertação de mestrado e os slides oficiais de apresentação.

| ID | Título e Descrição | Arquivo Local | Hash SHA-256 (primeiros 16 hex) | Páginas / Data |
| :--- | :--- | :--- | :--- | :--- |
| **M01** | **LADC 2026 Camera-Ready Final:** *Preimage-Guided Bit-Precise Verification of Fixed-Point Quantized Neural Networks* | [`00_Meus_Artigos/LADC_2026_PreQ-BMC_CameraReady_v9.pdf`](00_Meus_Artigos/LADC_2026_PreQ-BMC_CameraReady_v9.pdf) | `b9c12e5510d89d95` | 17 p. (14/11/2026) |
| **M02** | **LADC 2026 Repo Version:** Versão arquivada do manuscrito no repositório de pesquisa | [`00_Meus_Artigos/LADC_2026_PreQ-BMC_RepoVersion_Oct29.pdf`](00_Meus_Artigos/LADC_2026_PreQ-BMC_RepoVersion_Oct29.pdf) | `37b72c2bb97c0949` | 17 p. (29/10/2026) |
| **M03** | **SBESC SSV 2026 Camera-Ready Final:** *Verified Edge AI for Android Automotive: Deployment-Aware Verification of Fixed-Point Neural Networks* | [`00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf`](00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_CameraReady_v10.pdf) | `30fcfead94a157f6` | 6 p. (11/11/2026) |
| **M04** | **SBESC SSV 2026 Repo Version:** Versão arquivada do manuscrito no repositório de pesquisa | [`00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_RepoVersion_Oct29.pdf`](00_Meus_Artigos/SBESC_SSV_2026_AAOS_PreQ-BMC_RepoVersion_Oct29.pdf) | `8fec8acc4447c75c` | 6 p. (29/10/2026) |
| **M05** | **Dissertação de Mestrado PPGEE/UFAM:** *Preimage-Guided Bit-Precise Verification of Quantized Neural Networks with SMT Solvers* (João Victor Lima de Souza) | [`00_Meus_Artigos/Dissertacao_Mestrado_UFAM_Joao_Victor_PreQ-BMC.pdf`](00_Meus_Artigos/Dissertacao_Mestrado_UFAM_Joao_Victor_PreQ-BMC.pdf) | `e14259d9fe3f39ea` | 103 p. (UFAM) |
| **M06** | **Apresentação Oficial LADC 2026:** Slides finais da conferência (Beamer/LaTeX) | [`00_Meus_Artigos/Apresentacao_LADC2026_PreQ-BMC_UFAM_final.pdf`](00_Meus_Artigos/Apresentacao_LADC2026_PreQ-BMC_UFAM_final.pdf) | `8abbbc03f02caef3` | 19 slides |
| **M07** | **Apresentação Oficial SBESC 2026:** Slides v6 da conferência | [`00_Meus_Artigos/Apresentacao_SBESC2026_SSV_PreQ-BMC_v6.pdf`](00_Meus_Artigos/Apresentacao_SBESC2026_SSV_PreQ-BMC_v6.pdf) | `f5302931623a88ae` | 18 slides |

---

## 01. Fundamentos Formais e SMT-Based Model Checking

Fundamentos da verificação de programas em C via SMT, teoria de bit-vectors e model checking de redes neurais como programas de software.

| ID | Título e Autores | Venue / Ano | Tipo / Status | Caminho Local ou Link | Prioridade | Relevância para o Estudo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **C01** | *SMT-Based Bounded Model Checking for Embedded ANSI-C Software* (Cordeiro et al.) | ASE 2009 | Paper (PDF local) | [`01_Fundamentos_Formais/C01_...pdf`](01_Fundamentos_Formais/C01_SMT-Based_Bounded_Model_Checking_for_Embedded_ANSI-C_Software_Cordeiro_et_al._ASE_2009.pdf) | 1 | Base teórica do ESBMC: SSA form, unrolling, VCs, e representação exata de bit-vectors. |
| **C02** | *Neural Network Verification is a Programming Language Challenge* (Cordeiro et al.) | ESOP 2025 | Paper (PDF local, arXiv) | [`01_Fundamentos_Formais/C02_...pdf`](01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf) | 1 | Argumenta a lacuna semântica entre redes neurais matemáticas e código de software compilado. |
| **C03** | *An SMT Theory of Fixed-Point Arithmetic* (Baranowski et al.) | IJCAR 2020 | Paper (PDF local) | [`01_Fundamentos_Formais/C03_...pdf`](01_Fundamentos_Formais/C03_An_SMT_Theory_of_Fixed-Point_Arithmetic_Baranowski_et_al._IJCAR_2020.pdf) | 1 | Teoria SMT de ponto fixo; contraste com a modelagem do PreQ-BMC (que usa C explícito + bit-vectors). |

---

## 02. LADC: Preimagens, Síntese e Verificação por Blocos

Obras sobre síntese de estratégias de quantização guiadas por pré-imagem, interpretação abstrata (DeepPoly) e métodos correlatos.

| ID | Título e Autores | Venue / Ano | Tipo / Status | Caminho Local ou Link | Prioridade | Relevância para o Estudo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **L01** | *Certified Quantization Strategy Synthesis for Neural Networks (Quadapter)* (Zhang et al.) | FM 2024 | Paper (Springer / SMU InK) | [SpringerLink Chapter](https://doi.org/10.1007/978-3-031-71162-6_18) (Ver [`FALTANTES.md`](FALTANTES.md)) | 1 | Base direta herdada: síntese por pré-imagem via MILP sob DeepPoly; PreQ-BMC adiciona verificação bit-precise de C. |
| **L02** | *An Abstract Domain for Certifying Neural Networks (DeepPoly)* (Singh et al.) | POPL 2019 | Paper (PDF local) | [`02_LADC_Preimagens_e_Sintese/L02_...pdf`](02_LADC_Preimagens_e_Sintese/L02_An_Abstract_Domain_for_Certifying_Neural_Networks_DeepPoly_POPL_2019.pdf) | 1 | Domínio abstrato de poliedros que fundamenta o passo forward do PreQ-BMC. |
| **L03** | *QNNVerifier: A Tool for Verifying Neural Networks using SMT-Based Model Checking* (Cordeiro et al.) | arXiv 2021 | Paper (PDF local) | [`02_LADC_Preimagens_e_Sintese/L03_...pdf`](02_LADC_Preimagens_e_Sintese/L03_QNNVerifier_A_Tool_for_Verifying_Neural_Networks_using_SMT-Based_Model_Checking_2021.pdf) | 1 | Baseline que utiliza ESBMC monolítico em precisão uniforme; o PreQ-BMC resolve a explosão do espaço de estados com blocos e preimagens. |
| **L04** | *Counterexample Guided Neural Network Quantization Refinement (CEG4N)* (Matos Jr. et al.) | IEEE TCAD 2024 | Paper (PDF local, arXiv) | [`02_LADC_Preimagens_e_Sintese/L04_...pdf`](02_LADC_Preimagens_e_Sintese/L04_Counterexample_Guided_Neural_Network_Quantization_Refinement_CEG4N_TCAD_2024_preprint.pdf) | 2 | Refinamento guiado por contraexemplos com ESBMC; foco em equivalência argmax, não robustez local. |
| **L05** | *CEG4N: Counter-Example Guided Quantization Refinement* (Matos Jr. et al.) | FoMLAS 2022 | Paper (PDF local) | [`02_LADC_Preimagens_e_Sintese/L05_...pdf`](02_LADC_Preimagens_e_Sintese/L05_CEG4N_Counter-Example_Guided_Neural_Network_Quantization_Refinement_FoMLAS_2022_author_man.pdf) | 2 | Versão preliminar de workshop do CEG4N para contexto histórico. |
| **L06** | *QEBVerif: Quantization Error Bound Verification of Neural Networks* (Zhang et al.) | CAV 2023 | Paper (PDF local, arXiv) | [`02_LADC_Preimagens_e_Sintese/L06_...pdf`](02_LADC_Preimagens_e_Sintese/L06_QEBVerif_Quantization_Error_Bound_Verification_of_Neural_Networks_CAV_2023.pdf) | 2 | Limites de erro de quantização via Differential Reachability Analysis (DRA); não verifica código C. |
| **L07** | *QNNRepair: Quantized Neural Network Repair* (Song et al.) | SEFM 2023 | Paper (PDF local, arXiv) | [`02_LADC_Preimagens_e_Sintese/L07_...pdf`](02_LADC_Preimagens_e_Sintese/L07_QNNRepair_Quantized_Neural_Network_Repair_SEFM_2023.pdf) | 3 | Reparo pós-quantização via MILP para mitigar perda de acurácia; comparação com síntese construtiva. |

---

## 03. SBESC: CROWN, Aritmética de Ponto Fixo e Edge AI Automotivo

Fundamentos da propagação de limites lineares, inferência inteira e considerações de hardware e segurança veicular.

| ID | Título e Autores | Venue / Ano | Tipo / Status | Caminho Local ou Link | Prioridade | Relevância para o Estudo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **S01** | *Efficient Neural Network Robustness Certification with General Activation Functions (CROWN)* (Zhang et al.) | NeurIPS 2018 | Paper (PDF local) | [`03_SBESC_CROWN_Embedded/S01_...pdf`](03_SBESC_CROWN_Embedded/S01_Efficient_Neural_Network_Robustness_Certification_with_General_Activation_Functions_CROWN_.pdf) | 1 | Base do bound propagation linear do SBESC; substitui caixas simples que perdem correlação. |
| **S02** | *Beta-CROWN: Bound Propagation with Per-neuron Split Constraints* (Wang et al.) | NeurIPS 2021 | Paper (PDF local) | [`03_SBESC_CROWN_Embedded/S02_...pdf`](03_SBESC_CROWN_Embedded/S02_Beta-CROWN_Efficient_Bound_Propagation_with_Per-neuron_Split_Constraints_NeurIPS_2021.pdf) | 2 | Estado da arte em bound propagation com restrições; base comparativa para verificadores modernos. |
| **S03** | *Quantization and Training of Neural Networks for Integer-Arithmetic-Only Inference* (Jacob et al.) | CVPR 2018 | Paper (PDF local) | [`03_SBESC_CROWN_Embedded/S03_...pdf`](03_SBESC_CROWN_Embedded/S03_Quantization_and_Training_of_Neural_Networks_for_Efficient_Integer-Arithmetic-Only_Inferen.pdf) | 1 | Aritmética padrão de inferência quantizada inteira (TFLite int8) com zero-point e scale. |
| **S04** | *A Survey of Quantization Methods for Efficient Neural Network Inference* (Gholami et al.) | Survey 2021 | Paper (PDF local) | [`03_SBESC_CROWN_Embedded/S04_...pdf`](03_SBESC_CROWN_Embedded/S04_A_Survey_of_Quantization_Methods_for_Efficient_Neural_Network_Inference_Gholami_et_al._aut.pdf) | 2 | Panorama completo de formatos (int8, int16, bit-width misto) e impactos no hardware. |
| **S05** | *Neon on Arm Architecture: Official Introduction* | Arm Docs | Link Oficial | [Arm Neon Overview](https://www.arm.com/technologies/neon) | 1 | Explica unidades SIMD no Cortex-A73 e vetorização automática de loops inteiros. |
| **S06** | *Optimizing C Code with Neon Intrinsics: Arm Guide* | Arm Docs | Link Oficial | [Arm Intrinsics Guide](https://support.arm.com/documentation/102467/0201/Using-Neon-intrinsics) | 2 | Referência para interpretar o `objdump` e entender a ausência de vetorização em laços escalares. |
| **S07** | *ISO 21448:2022 — Safety of the Intended Functionality (SOTIF)* | ISO | Link Oficial | [ISO Standard 21448](https://www.iso.org/standard/77490.html) (Ver [`FALTANTES.md`](FALTANTES.md)) | 2 | Diferencia limitações de percepção e robustez local de falhas sistêmicas de software. |
| **S08** | *ISO 26262 — Road Vehicles: Functional Safety* | ISO | Link Oficial | [ISO Standard 26262](https://www.iso.org/publication/PUB200262.html) (Ver [`FALTANTES.md`](FALTANTES.md)) | 2 | Norma de segurança funcional veicular; distingue certificação de módulo vs *safety case* do carro. |
| **S09** | *VNN-COMP: International Verification of Neural Networks Competition* | VNN-COMP | Link Oficial | [VNN-COMP Portal](https://vnn-comp.github.io/) | 3 | Contextualiza benchmarks internacionais de verificação formal. |

---

## 04. Livros-Texto, Guias e Tutoriais Práticos

| ID | Título e Autores | Editora / Origem | Tipo / Status | Caminho Local ou Link | Prioridade | Relevância para o Estudo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **B01** | *Decision Procedures: An Algorithmic Point of View* (Kroening & Strichman) | Springer (2016) | Livro Comercial | [SpringerLink](https://link.springer.com/book/10.1007/978-3-662-50497-0) (Ver [`FALTANTES.md`](FALTANTES.md)) | 1 | Capítulos 3, 5 e 6: SAT, SMT, Bit-Vectors e Simplex/Branch-and-Bound. |
| **B02** | *Principles of Model Checking* (Baier & Katoen) | MIT Press (2008) | Livro Comercial | [MIT Press](https://mitpress.mit.edu/9780262026499/principles-of-model-checking/) (Ver [`FALTANTES.md`](FALTANTES.md)) | 2 | Teoria de model checking, sistemas de transição, invariantes e segurança. |
| **B03** | *Specifying Systems* (Leslie Lamport) | Microsoft / Autor | Livro Aberto (PDF local) | [`04_Livros_e_Tutoriais/B03_...pdf`](04_Livros_e_Tutoriais/B03_Specifying_Systems_Leslie_Lamport_author-permitted_personal_PDF.pdf) | 3 | Rigor formal na especificação de invariantes e propriedades de segurança. |
| **B04** | *Software Foundations* (Benjamin Pierce et al.) | UPenn | Livro Aberto Web | [Software Foundations Online](https://softwarefoundations.cis.upenn.edu/) | 3 | Lógica formal e semântica operacional de linguagens de programação. |
| **C06** | *Programming Z3* (Nikolaj Bjørner et al.) | Z3 Prover | Tutorial Web | [Programming Z3](https://z3prover.github.io/papers/programmingz3) | 1 | Tutorial interativo para praticar consultas SMT em Z3Py com bit-vectors e inteiros. |
| **C07** | *The Z3 Guide* | Microsoft Research | Guia Interativo Web | [Z3 Guide Online](https://microsoft.github.io/z3guide/) | 1 | Exemplos práticos de bit-vectors, overflows e modelos de contraexemplo. |
| **C08** | *ESBMC Documentation* | ESBMC Team | Docs Oficiais Web | [ESBMC Official Site](https://esbmc.github.io/) | 1 | Manual de flags, opções de solver, tratamento de ponteiros e arquitetura SSA. |

---

## 05. Aulas, Slides e Catálogo de Vídeos

Consulte o arquivo dedicado [`05_Aulas_e_Slides/VIDEOS.md`](05_Aulas_e_Slides/VIDEOS.md) para detalhes completos de cada palestra em vídeo.

| ID | Título e Apresentador | Evento / Origem | Tipo / Status | Caminho Local ou Link | Prioridade | Relevância para o Estudo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **C04** | *SMT-Based BMC for Embedded ANSI-C Software* (Lucas Cordeiro) | ASE 2023 Retrospective | Slides (PDF local) | [`05_Aulas_e_Slides/C04_...pdf`](05_Aulas_e_Slides/C04_SMT-Based_Bounded_Model_Checking_for_Embedded_ANSI-C_Software_ASE_2023_retrospective_slide.pdf) | 2 | Explicação visual da arquitetura interna e do frontend do ESBMC. |
| **C05** | *NN Verification is a Programming Language Challenge* (Lucas Cordeiro) | ESOP 2025 Slides | Slides (PDF local) | [`05_Aulas_e_Slides/C05_...pdf`](05_Aulas_e_Slides/C05_Neural_Network_Verification_is_a_Programming_Language_Challenge_ESOP_2025_slides.pdf) | 2 | Slides que estruturam a defesa da verificação em nível de código C gerado. |
| **L08** | *AAAI 2022 Tutorial: Formal Verification of DNNs — Intro Slides* | AAAI 2022 | URL Offline (Ver [`FALTANTES.md`](FALTANTES.md)) | [Vídeo V01 no YouTube](https://www.youtube.com/watch?v=-EKQhkMHWVU) | 1 | Coberto pelo vídeo V01 e pelos slides L10. |
| **L10** | *ECE598HZ: NN Verification with Bound Propagation (Week 4-1)* (Huan Zhang) | UIUC 2024 | Slides (PDF local) | [`05_Aulas_e_Slides/L10_...pdf`](05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf) | 1 | Slides didáticos ilustrando a perda de correlação em caixas e a solução via CROWN. |
| **V01** | *AAAI 2022 Tutorial: Formal Verification of DNNs* (Huan Zhang et al.) | AAAI 2022 | Vídeo YouTube (3h30) | [Assistir no YouTube](https://www.youtube.com/watch?v=-EKQhkMHWVU) | 1 | Melhor introdução audiovisual a bound propagation, relaxações convexas e BaB. |
| **V02** | *How We Trust a Black Box* (Huan Zhang) | Palestra Convidada | Vídeo YouTube | [Assistir no YouTube](https://www.youtube.com/watch?v=pNaIeqrq9lE) | 1 | Visão conceitual sobre garantias formais vs testes empíricos em redes neurais. |
| **V03** | *Beta-CROWN: Bound Propagation with Split Constraints* | ICML 2021 | Vídeo SlidesLive | [Assistir no SlidesLive](https://slideslive.com/38962750/betacrown-efficient-bound-propagation-with-perneuron-split-constraints-for-complete-and-incomplete-neural-network-verification) | 2 | Apresentação de conferência de alto impacto sobre bound propagation moderno. |
| **V04** | *Neural Network Verification Tutorial Website* | Tutorial Online | Portal Web | [Acessar Tutorial](https://neural-network-verification.com/) | 1 | Plataforma de tutoriais, código e referências teóricas. |
| **L09** | *ECE598HZ Course Schedule* | UIUC Course | Cronograma Web | [Acessar Cronograma](https://publish.illinois.edu/ece598hz-fall2024/course-schedule/) | 2 | Cronograma oficial de leituras do curso de pós-graduação de UIUC. |
