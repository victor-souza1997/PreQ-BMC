# Relatório de Recursos Faltantes e Passos Legais de Obtenção

Este documento registra os itens da bibliografia que **não puderam ser baixados como PDF local automático**, explicando os motivos técnicos e de direitos autorais, e indicando como o pesquisador pode obtê-los legitimamente por vias institucionais.

---

## 1. Livros Comerciais e Protegidos por Direitos Autorais

### B01: Decision Procedures: An Algorithmic Point of View (2ª Edição)
- **Autores:** Daniel Kroening e Ofer Strichman
- **Editora:** Springer (2016)
- **Link Oficial:** [https://link.springer.com/book/10.1007/978-3-662-50497-0](https://link.springer.com/book/10.1007/978-3-662-50497-0)
- **Status:** Link preservado; sem download não autorizado.
- **Motivo:** Obra comercial sob copyright da Springer.
- **Passos para Obtenção Legal:**
  1. Acessar o Portal de Periódicos CAPES ou a rede da UFAM / universidade conveniada com assinatura SpringerLink.
  2. Efetuar o download dos capítulos diretamente pelo acesso institucional autenticado (Shibboleth/CAFe).
  3. Capítulos prioritários para o PreQ-BMC:
     - **Capítulo 3:** *Equality and Uninterpreted Functions (EUF)*.
     - **Capítulo 5:** *Linear Arithmetic (Simplex e Branch-and-Bound para inteiros)*.
     - **Capítulo 6:** *Bit Vectors* (aritmética modular de largura finita, essencial para entender a semântica bit-precise do ESBMC).

### B02: Principles of Model Checking
- **Autores:** Christel Baier e Joost-Pieter Katoen
- **Editora:** The MIT Press (2008)
- **Link Oficial:** [https://mitpress.mit.edu/9780262026499/principles-of-model-checking/](https://mitpress.mit.edu/9780262026499/principles-of-model-checking/)
- **Status:** Link preservado; sem download não autorizado.
- **Motivo:** Livro-texto comercial sob copyright do MIT Press.
- **Passos para Obtenção Legal:**
  1. Consultar a biblioteca física ou o acervo digital da universidade (e-books institucionais).
  2. Adquirir cópia legal junto à editora ou plataformas autorizadas.
  3. Capítulos recomendados:
     - **Capítulo 2:** *System Models* (sistemas de transição, semântica operacional).
     - **Capítulo 3:** *Linear-Time Properties* (invariantes e propriedades de segurança - Safety).
     - **Capítulo 4:** *Model Checking Algorithms*.

---

## 2. Normas Técnicas Comerciais (ISO)

### S07: ISO 21448:2022 — Road Vehicles — Safety of the Intended Functionality (SOTIF)
- **Órgão Normativo:** International Organization for Standardization (ISO)
- **Link Oficial:** [https://www.iso.org/standard/77490.html](https://www.iso.org/standard/77490.html)
- **Status:** Link oficial mantido; download comercial restrito.
- **Motivo:** Norma técnica comercial da ISO, sujeita a taxas de licenciamento.
- **Passos Legais:** Acesso via portal ABNT Coleção ou assinaturas institucionais de bibliotecas de engenharia.
- **Nota Acadêmica:** Para o contexto do artigo SBESC SSV 2026, consultar revisões e resumos públicos sobre SOTIF na literatura de veículos autônomos para compreender a diferença entre insuficiências funcionais/perceptivas de IA (Áreas 2 e 3 da SOTIF) e falhas de software/hardware cobertas pela ISO 26262.

### S08: ISO 26262 — Road Vehicles — Functional Safety
- **Órgão Normativo:** ISO
- **Link Oficial:** [https://www.iso.org/publication/PUB200262.html](https://www.iso.org/publication/PUB200262.html)
- **Status:** Link oficial mantido; download comercial restrito.
- **Motivo:** Conjunto normativo comercial para segurança funcional automotiva (Partes 1 a 12).
- **Passos Legais:** Acesso via acervo de normas da universidade ou convênios industriais.
- **Nota Acadêmica:** Fundamental para argumentar em apresentações que o PreQ-BMC verifica contratos de software e propriedades locais em nível de módulo, mas NÃO constitui, por si só, um *safety case* ou conformidade completa com ASIL-D.

---

## 3. Artigos Sob Paywall ou com Desafio Anti-Bot

### L01: Certified Quantization Strategy Synthesis for Neural Networks (Quadapter, FM 2024)
- **Autores:** Yedi Zhang, Guangke Chen, Fu Song, Jun Sun, Jin Song Dong
- **Publicação:** Formal Methods — FM 2024 (Springer LNCS Vol. 14933)
- **DOI Oficial:** [10.1007/978-3-031-71162-6_18](https://doi.org/10.1007/978-3-031-71162-6_18)
- **Status:** Paywalled na Springer; repositório aberto universitário bloqueado por anti-bot.
- **Causa Técnica:** O repositório aberto institucional (SMU InK) hospeda uma cópia aberta, porém protege os downloads automatizados via desafio Incapsula (WAF/bot challenge), o qual agentes automatizados são estritamente instruídos a não contornar.
- **Passos para Obtenção Legal pelo Usuário:**
  1. Acessar manualmente pelo navegador humano a página do repositório da SMU: `https://ink.library.smu.edu.sg/sis_research/9338/` e clicar em *Download*.
  2. Alternativamente, baixar o PDF via login institucional no SpringerLink usando o DOI [10.1007/978-3-031-71162-6_18](https://doi.org/10.1007/978-3-031-71162-6_18).
  3. Salvar o arquivo em: `docs/study_library/02_LADC_Preimagens_e_Sintese/L01_Certified_Quantization_Strategy_Synthesis_for_Neural_Networks_Quadapter_FM_2024.pdf`.

---

## 4. URLs Inacessíveis (HTTP 404)

### L08: AAAI 2022 Tutorial — Introduction Slides
- **URL do Manifesto:** `https://neural-network-verification.com/assets/slides/intro.pdf`
- **Status:** Falha (HTTP Error 404: Not Found).
- **Causa:** O domínio `neural-network-verification.com` encontra-se ativo, porém o arquivo estático específico `intro.pdf` foi removido ou renomeado no servidor de origem.
- **Mitigação Completa Existente na Biblioteca:**
  - O conteúdo teórico idêntico sobre bound propagation, relaxações de ReLU e CROWN está disponível nos slides baixados localmente: `05_Aulas_e_Slides/L10_ECE598HZ_-_Neural_Network_Verification_with_Bound_Propagation_Week_4-1_slides.pdf`.
  - A gravação audiovisual completa do tutorial está catalogada no link verificado: `https://www.youtube.com/watch?v=-EKQhkMHWVU` (ver `05_Aulas_e_Slides/VIDEOS.md`).

---

## 5. Recursos Interativos Web e Documentação Oficial (Mantidos como Links)

Os recursos abaixo não foram concebidos originalmente como PDFs estáticos, mas sim como páginas web interativas, repositórios de código ou plataformas online:
- **C06:** *Programming Z3* (Bjorner et al.) — tutorial interativo online ([https://z3prover.github.io/papers/programmingz3](https://z3prover.github.io/papers/programmingz3)).
- **C07:** *The Z3 Guide* (Microsoft Research) — guia interativo com editor de SMT-LIB2 online ([https://microsoft.github.io/z3guide/](https://microsoft.github.io/z3guide/)).
- **C08:** *ESBMC Documentation* — documentação oficial do software model checker ([https://esbmc.github.io/](https://esbmc.github.io/)).
- **C09:** *An SMT Theory of Fixed-Point Arithmetic (IJCAR 2020)* — metadados e página oficial ([https://soarlab.org/publications/2020_ijcar_bhlnr/](https://soarlab.org/publications/2020_ijcar_bhlnr/)). O artigo completo está baixado em `01_Fundamentos_Formais/C03_...`.
- **S05 & S06:** Guias oficiais ARM sobre arquitetura Neon e otimização em C com Intrinsics ([https://www.arm.com/technologies/neon](https://www.arm.com/technologies/neon)).
- **S09:** Plataforma da competição internacional de verificação de redes neurais VNN-COMP ([https://vnn-comp.github.io/](https://vnn-comp.github.io/)).
- **B04:** *Software Foundations* (Benjamin Pierce et al.) — série de livros em formato digital aberto sobre verificação formal e lógica construtiva ([https://softwarefoundations.cis.upenn.edu/](https://softwarefoundations.cis.upenn.edu/)).
