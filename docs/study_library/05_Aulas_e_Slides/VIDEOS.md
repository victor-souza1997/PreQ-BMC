# Guia de Vídeos e Aulas — PreQ-BMC Study Library

Este documento cataloga vídeos acadêmicos, tutoriais de conferência e palestras gravadas essenciais para o domínio dos conceitos de verificação formal de redes neurais, bound propagation, SMT/BMC e verificação de software embarcado.

---

## 1. Tutoriais de Verificação Formal de Redes Neurais

### V01: Formal Verification of Deep Neural Networks: Theory and Practice
- **Evento / Venue:** AAAI 2022 Tutorial
- **Apresentadores:** Huan Zhang, Kaidi Xu, Shiqi Wang, Cho-Jui Hsieh
- **Link Oficial:** [YouTube - AAAI 2022 Tutorial](https://www.youtube.com/watch?v=-EKQhkMHWVU)
- **Duração Aprox.:** ~3 horas e 30 minutos (dividido em partes temáticas)
- **Tópicos Principais:**
  1. *Introdução e Formulação:* Definição formal de propriedades de robustez local $\epsilon$-ball em $\ell_\infty$ e $\ell_2$; por que testes empíricos estatísticos (e.g. ataques adversariais como PGD/FGSM) não provam ausência de contraexemplos.
  2. *Incomplete Verification / Bound Propagation:* Interval Bound Propagation (IBP), relaxações lineares convexas de ativações não-lineares (ReLU), método CROWN (linear relaxation with backsubstitution).
  3. *Complete Verification:* Branch-and-Bound (BaB) sobre estados de ReLU incertos, $\beta$-CROWN e solvers baseados em GPU (`auto_LiRPA`).
  4. *Aplicações Práticas:* VNN-COMP, verificação de redes de controle e visão computacional.
- **Por que assistir para LADC e SBESC:** Explica de forma visual e intuitiva como limites simbólicos lineares (CROWN) e domínios abstratos (DeepPoly) contornam a explosão combinatória das ativações ReLU.

### V02: How We Trust a Black Box: Formal Verification of Deep Neural Networks
- **Palestrante:** Huan Zhang (UIUC / Carnegie Mellon / UCLA)
- **Link Oficial:** [YouTube - How We Trust a Black Box](https://www.youtube.com/watch?v=pNaIeqrq9lE)
- **Tópicos Principais:**
  - O dilema fundamental entre acurácia estatística e garantias formais determinísticas.
  - A lacuna semântica entre redes treinadas e modelos verificáveis.
  - Como a propagação eficiente de limites lineares permite escalar a verificação para arquiteturas maiores sem perder soundness.
- **Foco de Estudo:** Argumentação para bancas e revisores: por que verificação formal é necessária em sistemas de segurança crítica e quais são os trade-offs entre completeza (completeness) e escalabilidade (scalability).

### V03: Beta-CROWN: Efficient Bound Propagation with Per-Neuron Split Constraints
- **Evento / Venue:** ICML 2021 Conference Presentation
- **Palestrante:** Huan Zhang / Equipe CROWN
- **Link Oficial:** [SlidesLive - Beta-CROWN ICML 2021](https://slideslive.com/38962750/betacrown-efficient-bound-propagation-with-perneuron-split-constraints-for-complete-and-incomplete-neural-network-verification)
- **Tópicos Principais:**
  - Como integrar restrições de divisão (splits) por neurônio em formulações de bound propagation via subgradiente dual.
  - Comparação de desempenho contra abordagens puras de MILP (Gurobi/CBC) e SMT.
- **Foco de Estudo para SBESC:** No SBESC SSV 2026, a cadeia CROWN é usada no *finder* para pré-selecionar regiões e fornecer envelopes de acumulação e margens. Compreender o $\beta$-CROWN permite entender por que ele é muito mais rápido que MILP para propagação direta, mas requer solvers exatos (como ESBMC) para certificar a semântica bit-precise de C.

---

## 2. Palestras e Apresentações sobre ESBMC e Verificação de Software C

### Palestras do Prof. Lucas Cordeiro (Coautor do PreQ-BMC)
- **ASE 2023 Retrospective (Slides C04):**
  - Slides locais disponíveis em: `05_Aulas_e_Slides/C04_SMT-Based_Bounded_Model_Checking_for_Embedded_ANSI-C_Software_ASE_2023_retrospective_slide.pdf`
  - Explicação arquitetural do ESBMC: AST parsing (Clang/GIMPLE frontend), conversão para Single Static Assignment (SSA), geração de Verification Conditions (VCs), unwinding de laços, tratamento de bit-vectors de largura finita e delegação para solvers SMT (Z3, Boolector, Bitwuzla, MathSAT).
- **ESOP 2025: Neural Network Verification is a Programming Language Challenge (C02 e C05):**
  - Slides locais disponíveis em: `05_Aulas_e_Slides/C05_Neural_Network_Verification_is_a_Programming_Language_Challenge_ESOP_2025_slides.pdf`
  - Artigo em: `01_Fundamentos_Formais/C02_Neural_Network_Verification_is_a_Programming_Language_Challenge_Cordeiro_et_al._ESOP_2025.pdf`
  - **Mensagem Central:** Verificar uma rede neural abstrata (pesos float32 no PyTorch/TensorFlow) NÃO garante que o programa compilado em C/C++ ou assembly que roda no microcontrolador/SoC seja seguro. É preciso verificar o *programa real* com sua semântica finita, arredondamentos e saturações.

---

## 3. Cursos e Plataformas Web

### V04: Neural Network Verification Tutorial Website
- **URL:** [https://neural-network-verification.com/](https://neural-network-verification.com/)
- **Recursos:** Roteiro estruturado cobrindo Fundamentos (Parte I), Algoritmos Incompletos (Parte II) e Verificadores Completos (Parte III).

### L09: ECE598HZ — Advanced Topics in ML and Formal Methods (UIUC)
- **URL:** [https://publish.illinois.edu/ece598hz-fall2024/course-schedule/](https://publish.illinois.edu/ece598hz-fall2024/course-schedule/)
- **Aulas Recomendadas:**
  - Semanas 2 e 3: Linear Programming e SMT para verificação.
  - Semana 4: Bound Propagation e CROWN (Slides da Semana 4-1 baixados localmente em `05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf`).
  - Semanas 7 e 8: Branch and Bound e verificação completa.
