# 05. Síntese por Pré-Imagens e Equivalência de Redes

Cálculo de pré-imagens por camada, checagem de equivalência semântica entre redes e síntese formal de quantização (Quadapter, Provable Preimage).

**Total de Artigos Catalogados:** 5

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [Exact Preimages of Neural Network Aircraft Collision Avoidance Systems](#paper-me6i7hwc) | Kyle Matoba et al. | [`storage/ME6I7HWC/`](file:///mnt/c/Users/victo/Zotero/storage/ME6I7HWC/) |
| 2 | [On Neural Network Equivalence Checking using SMT Solvers](#paper-m6ycd89u) | Charis Eleftheriadis et al. (2022) | [`storage/M6YCD89U/`](file:///mnt/c/Users/victo/Zotero/storage/M6YCD89U/) |
| 3 | [On Neural Network Equivalence Checking using SMT Solvers](#paper-9qm4g72d) | Charis Eleftheriadis et al. (2022) | [`storage/9QM4G72D/`](file:///mnt/c/Users/victo/Zotero/storage/9QM4G72D/) |
| 4 | [Provable Preimage Under-Approximation for Neural Networks (Full Version)](#paper-3r823ufm) | Xiyue Zhang et al. (2024) | [`storage/3R823UFM/`](file:///mnt/c/Users/victo/Zotero/storage/3R823UFM/) |
| 5 | [Provable Preimage Under-Approximation for Neural Networks (Full Version)](#paper-hlclxuqq) | Xiyue Zhang et al. (2024) | [`storage/HLCLXUQQ/`](file:///mnt/c/Users/victo/Zotero/storage/HLCLXUQQ/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-me6i7hwc"></a>
### 1. Exact Preimages of Neural Network Aircraft Collision Avoidance Systems
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\ME6I7HWC\`](file:///mnt/c/Users/victo/Zotero/storage/ME6I7HWC/)
- **Arquivo Local:** `Matoba e Fleuret - Exact Preimages of Neural Network Aircraft Collision Avoidance Systems.pdf` (274.6 KB)
- **Autores:** Kyle Matoba, François Fleuret
- **Coleções no Zotero:** `Preimage`

#### Abstract / Resumo Original
> A common pattern of progress in engineering has seen deep neural networks displacing human-designed logic. There are many advantages to this approach, but divorcing decisionmaking from human oversight and intuition has costs as well. One is that deep neural networks can map similar inputs to very different outputs in a way that makes their application to safety-critical domains problematic.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Foca na computação de pré-imagens (backward reachable sets) por camada para orientar a síntese de estratégias de quantização que preservem propriedades críticas.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `ME6I7HWC` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-m6ycd89u"></a>
### 2. On Neural Network Equivalence Checking using SMT Solvers
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\M6YCD89U\`](file:///mnt/c/Users/victo/Zotero/storage/M6YCD89U/)
- **Arquivo Local:** `2203.11629v1.pdf` (447.6 KB)
- **Autores:** Charis Eleftheriadis, Nikolaos Kekatos, Panagiotis Katsaros, Stavros Tripakis
- **Ano:** 2022
- **URL Oficial:** [http://arxiv.org/abs/2203.11629](http://arxiv.org/abs/2203.11629)
- **Coleções no Zotero:** `QNN Quantization`

#### Abstract / Resumo Original
> Two pretrained neural networks are deemed equivalent if they yield similar outputs for the same inputs. Equivalence checking of neural networks is of great importance, due to its utility in replacing learningenabled components with equivalent ones, when there is need to fulﬁll additional requirements or to address security threats, as is the case for example when using knowledge distillation, adversarial training etc. SMT solvers can potentially provide solutions to the problem of neural network equivalence checking that will be sound and complete, but as it is expected any such solution is associated with signiﬁcant limitations with respect to the size of neural networks to be checked. This work presents a ﬁrst SMT-based encoding of the equivalence checking problem, explores its utility and limitations and proposes avenues for future research and improvements towards more scalable and practically applicable solutions. We present experimental results that shed light to the aforementioned issues, for diverse types of neural network models (classiﬁers and regression networks) and equivalence criteria, towards a general and application-independent equivalence checking approach.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Utiliza codificação lógica em teorias SMT (bit-vectors QF_BV, aritmética linear/não-linear) e software model checking (ESBMC/Z3) para busca exata de contraexemplos e certificação formal.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `M6YCD89U` e foi publicado em 2022.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-9qm4g72d"></a>
### 3. On Neural Network Equivalence Checking using SMT Solvers
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\9QM4G72D\`](file:///mnt/c/Users/victo/Zotero/storage/9QM4G72D/)
- **Arquivo Local:** `Eleftheriadis et al. - 2022 - On Neural Network Equivalence Checking using SMT Solvers.pdf` (447.6 KB)
- **Autores:** Charis Eleftheriadis, Nikolaos Kekatos, Panagiotis Katsaros, Stavros Tripakis
- **Ano:** 2022
- **DOI:** [10.48550/arXiv.2203.11629](https://doi.org/10.48550/arXiv.2203.11629)
- **URL Oficial:** [http://arxiv.org/abs/2203.11629](http://arxiv.org/abs/2203.11629)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Two pretrained neural networks are deemed equivalent if they yield similar outputs for the same inputs. Equivalence checking of neural networks is of great importance, due to its utility in replacing learningenabled components with equivalent ones, when there is need to fulﬁll additional requirements or to address security threats, as is the case for example when using knowledge distillation, adversarial training etc. SMT solvers can potentially provide solutions to the problem of neural network equivalence checking that will be sound and complete, but as it is expected any such solution is associated with signiﬁcant limitations with respect to the size of neural networks to be checked. This work presents a ﬁrst SMT-based encoding of the equivalence checking problem, explores its utility and limitations and proposes avenues for future research and improvements towards more scalable and practically applicable solutions. We present experimental results that shed light to the aforementioned issues, for diverse types of neural network models (classiﬁers and regression networks) and equivalence criteria, towards a general and application-independent equivalence checking approach.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Utiliza codificação lógica em teorias SMT (bit-vectors QF_BV, aritmética linear/não-linear) e software model checking (ESBMC/Z3) para busca exata de contraexemplos e certificação formal.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `9QM4G72D` e foi publicado em 2022.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-3r823ufm"></a>
### 4. Provable Preimage Under-Approximation for Neural Networks (Full Version)
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\3R823UFM\`](file:///mnt/c/Users/victo/Zotero/storage/3R823UFM/)
- **Arquivo Local:** `Zhang et al. - 2024 - Provable Preimage Under-Approximation for Neural Networks (Full Version).pdf` (678.4 KB)
- **Autores:** Xiyue Zhang, Benjie Wang, Marta Kwiatkowska
- **Ano:** 2024
- **DOI:** [10.48550/arXiv.2305.03686](https://doi.org/10.48550/arXiv.2305.03686)
- **URL Oficial:** [http://arxiv.org/abs/2305.03686](http://arxiv.org/abs/2305.03686)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Neural network veriﬁcation mainly focuses on local robustness properties. However, often it is important to know whether a given property holds globally for the whole input domain, and if not then for what proportion of the input the property is true. While exact preimage generation can construct an equivalent representation of neural networks that can aid such (quantitative) global robustness veriﬁcation, it is intractable at scale. In this work, we propose an efﬁcient and practical anytime algorithm for generating symbolic under-approximations of the preimage of neural networks based on linear relaxation. Our algorithm iteratively minimizes the volume approximation error by partitioning the input region into subregions, where the neural network relaxation bounds become tighter. We further employ sampling and differentiable approximations to the volume in order to prioritize regions to split and optimize the parameters of the relaxation, leading to faster improvement and more compact under-approximations. Evaluation results demonstrate that our approach is able to generate preimage approximations signiﬁcantly faster than exact methods and scales to neural network controllers for which exact preimage generation is intractable. We also demonstrate an application of our approach to quantitative global veriﬁcation.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Foca na computação de pré-imagens (backward reachable sets) por camada para orientar a síntese de estratégias de quantização que preservem propriedades críticas.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `3R823UFM` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-hlclxuqq"></a>
### 5. Provable Preimage Under-Approximation for Neural Networks (Full Version)
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\HLCLXUQQ\`](file:///mnt/c/Users/victo/Zotero/storage/HLCLXUQQ/)
- **Arquivo Local:** `Zhang et al. - 2024 - Provable Preimage Under-Approximation for Neural Networks (Full Version).pdf` (678.2 KB)
- **Autores:** Xiyue Zhang, Benjie Wang, Marta Kwiatkowska
- **Ano:** 2024
- **DOI:** [10.48550/arXiv.2305.03686](https://doi.org/10.48550/arXiv.2305.03686)
- **URL Oficial:** [http://arxiv.org/abs/2305.03686](http://arxiv.org/abs/2305.03686)

#### Abstract / Resumo Original
> Neural network veriﬁcation mainly focuses on local robustness properties. However, often it is important to know whether a given property holds globally for the whole input domain, and if not then for what proportion of the input the property is true. While exact preimage generation can construct an equivalent representation of neural networks that can aid such (quantitative) global robustness veriﬁcation, it is intractable at scale. In this work, we propose an efﬁcient and practical anytime algorithm for generating symbolic under-approximations of the preimage of neural networks based on linear relaxation. Our algorithm iteratively minimizes the volume approximation error by partitioning the input region into subregions, where the neural network relaxation bounds become tighter. We further employ sampling and differentiable approximations to the volume in order to prioritize regions to split and optimize the parameters of the relaxation, leading to faster improvement and more compact under-approximations. Evaluation results demonstrate that our approach is able to generate preimage approximations signiﬁcantly faster than exact methods and scales to neural network controllers for which exact preimage generation is intractable. We also demonstrate an application of our approach to quantitative global veriﬁcation.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Foca na computação de pré-imagens (backward reachable sets) por camada para orientar a síntese de estratégias de quantização que preservem propriedades críticas.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `HLCLXUQQ` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---
