# 02. Bound Propagation, Domínios Abstratos e Solvers

Métodos de propagação de limites lineares, relaxações convexas e ferramentas centrais de verificação (DeepPoly, CROWN, Beta-CROWN, Marabou, Reluplex, nnenum).

**Total de Artigos Catalogados:** 6

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [An abstract domain for certifying neural networks](#paper-fpbjrt8y) | Gagandeep Singh et al. (2019) | [`storage/FPBJRT8Y/`](file:///mnt/c/Users/victo/Zotero/storage/FPBJRT8Y/) |
| 2 | [Beta-CROWN: Efficient Bound Propagation with Per-neuron Split Constraints for Complete and Incomplete Neural Network Robustness Verification](#paper-3mjt4iai) | Shiqi Wang et al. (2021) | [`storage/3MJT4IAI/`](file:///mnt/c/Users/victo/Zotero/storage/3MJT4IAI/) |
| 3 | [Improved Branch and Bound for Neural Network Verification via Lagrangian Decomposition](#paper-rnugwafw) | Alessandro De Palma et al. (2021) | [`storage/RNUGWAFW/`](file:///mnt/c/Users/victo/Zotero/storage/RNUGWAFW/) |
| 4 | [Marabou 2.0: A Versatile Formal Analyzer of Neural Networks](#paper-hij5agh4) | Haoze Wu et al. (2024) | [`storage/HIJ5AGH4/`](file:///mnt/c/Users/victo/Zotero/storage/HIJ5AGH4/) |
| 5 | [Reluplex: An Efficient SMT Solver for Verifying Deep Neural Networks](#paper-6yzaezau) | Guy Katz et al. (2017) | [`storage/6YZAEZAU/`](file:///mnt/c/Users/victo/Zotero/storage/6YZAEZAU/) |
| 6 | [The Marabou Framework for Verification and Analysis of Deep Neural Networks](#paper-prfqv6eq) | Isil Dillig et al. (2019) | [`storage/PRFQV6EQ/`](file:///mnt/c/Users/victo/Zotero/storage/PRFQV6EQ/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-fpbjrt8y"></a>
### 1. An abstract domain for certifying neural networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\FPBJRT8Y\`](file:///mnt/c/Users/victo/Zotero/storage/FPBJRT8Y/)
- **Arquivo Local:** `Singh et al. - 2019 - An abstract domain for certifying neural networks.pdf` (649.1 KB)
- **Autores:** Gagandeep Singh, Timon Gehr, Markus Püschel, Martin Vechev
- **Ano:** 2019
- **Veículo / Publicação:** Proceedings of the ACM on Programming Languages
- **DOI:** [10.1145/3290354](https://doi.org/10.1145/3290354)
- **URL Oficial:** [https://dl.acm.org/doi/10.1145/3290354](https://dl.acm.org/doi/10.1145/3290354)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> We present a novel method for scalable and precise certification of deep neural networks. The key technical insight behind our approach is a new abstract domain which combines floating point polyhedra with intervals and is equipped with abstract transformers specifically tailored to the setting of neural networks. Concretely, we introduce new transformers for affine transforms, the rectified linear unit (ReLU), sigmoid, tanh, and maxpool functions.
            We implemented our method in a system called DeepPoly and evaluated it extensively on a range of datasets, neural architectures (including defended networks), and specifications. Our experimental results indicate that DeepPoly is more precise than prior work while scaling to large networks.
            We also show how to combine DeepPoly with a form of abstraction refinement based on trace partitioning. This enables us to prove, for the first time, the robustness of the network when the input image is subjected to complex perturbations such as rotations that employ linear interpolation.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Aplica interpretação abstrata utilizando domínios numéricos poliedrais especializados (DeepPoly) para sobreaproximar eficientemente o espaço de ativação.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `FPBJRT8Y` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Fundamento matemático essencial para a cadeia de bound propagation e domínios abstratos utilizados na etapa forward do PreQ-BMC e no finder do SBESC SSV 2026.

---

<a id="paper-3mjt4iai"></a>
### 2. Beta-CROWN: Efficient Bound Propagation with Per-neuron Split Constraints for Complete and Incomplete Neural Network Robustness Verification
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\3MJT4IAI\`](file:///mnt/c/Users/victo/Zotero/storage/3MJT4IAI/)
- **Arquivo Local:** `Wang et al. - 2021 - Beta-CROWN Efficient Bound Propagation with Per-neuron Split Constraints for Complete and Incomplet.pdf` (1.26 MB)
- **Autores:** Shiqi Wang, Huan Zhang, Kaidi Xu, Xue Lin, Suman Jana, Cho-Jui Hsieh, J. Zico Kolter
- **Ano:** 2021
- **DOI:** [10.48550/arXiv.2103.06624](https://doi.org/10.48550/arXiv.2103.06624)
- **URL Oficial:** [http://arxiv.org/abs/2103.06624](http://arxiv.org/abs/2103.06624)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Bound propagation based incomplete neural network veriﬁers such as CROWN are very efﬁcient and can signiﬁcantly accelerate branch-and-bound (BaB) based complete veriﬁcation of neural networks. However, bound propagation cannot fully handle the neuron split constraints introduced by BaB commonly handled by expensive linear programming (LP) solvers, leading to loose bounds and hurting veriﬁcation efﬁciency. In this work, we develop β-CROWN, a new bound propagation based method that can fully encode neuron splits via optimizable parameters β constructed from either primal or dual space. When jointly optimized in intermediate layers, β-CROWN generally produces better bounds than typical LP veriﬁers with neuron split constraints, while being as efﬁcient and parallelizable as CROWN on GPUs. Applied to complete robustness veriﬁcation benchmarks, β-CROWN with BaB is up to three orders of magnitude faster than LP-based BaB methods, and is notably faster than all existing approaches while producing lower timeout rates. By terminating BaB early, our method can also be used for efﬁcient incomplete veriﬁcation. We consistently achieve higher veriﬁed accuracy in many settings compared to powerful incomplete veriﬁers, including those based on convex barrier breaking techniques. Compared to the typically tightest but very costly semideﬁnite programming (SDP) based incomplete veriﬁers, we obtain higher veriﬁed accuracy with three orders of magnitudes less veriﬁcation time. Our algorithm empowered the α,β-CROWN (alpha-beta-CROWN) veriﬁer, the winning tool in VNN-COMP 2021. Our code is available at http://PaperCode.cc/BetaCROWN.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Desenvolve técnicas eficientes de propagação de limites simbólicos lineares (bound propagation) e relaxações convexas para escalar a certificação de redes profundas.
- **Metodologia e Abordagem:** Emprega relaxações lineares superiores e inferiores para funções de ativação com propagação reversa de coeficientes (backsubstitution) e subgradiente dual para refinamento de divisões (splits).
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `3MJT4IAI` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Fundamento matemático essencial para a cadeia de bound propagation e domínios abstratos utilizados na etapa forward do PreQ-BMC e no finder do SBESC SSV 2026.

---

<a id="paper-rnugwafw"></a>
### 3. Improved Branch and Bound for Neural Network Verification via Lagrangian Decomposition
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\RNUGWAFW\`](file:///mnt/c/Users/victo/Zotero/storage/RNUGWAFW/)
- **Arquivo Local:** `Palma et al. - 2021 - Improved Branch and Bound for Neural Network Verification via Lagrangian Decomposition.pdf` (1.63 MB)
- **Autores:** Alessandro De Palma, Rudy Bunel, Alban Desmaison, Krishnamurthy Dvijotham, Pushmeet Kohli, Philip H. S. Torr, M. Pawan Kumar
- **Ano:** 2021
- **DOI:** [10.48550/arXiv.2104.06718](https://doi.org/10.48550/arXiv.2104.06718)
- **URL Oficial:** [http://arxiv.org/abs/2104.06718](http://arxiv.org/abs/2104.06718)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> We improve the scalability of Branch and Bound (BaB) algorithms for formally proving input-output properties of neural networks. First, we propose novel bounding algorithms based on Lagrangian Decomposition. Previous works have used oﬀ-the-shelf solvers to solve relaxations at each node of the BaB tree, or constructed weaker relaxations that can be solved eﬃciently, but lead to unnecessarily weak bounds. Our formulation restricts the optimization to a subspace of the dual domain that is guaranteed to contain the optimum, resulting in accelerated convergence. Furthermore, it allows for a massively parallel implementation, which is amenable to GPU acceleration via modern deep learning frameworks. Second, we present a novel activation-based branching strategy. By coupling an inexpensive heuristic with fast dual bounding, our branching scheme greatly reduces the size of the BaB tree compared to previous heuristic methods. Moreover, it performs competitively with a recent strategy based on learning algorithms, without its large oﬄine training cost. Finally, we design a BaB framework, named Branch and Dual Network Bound (BaDNB), based on our novel bounding and branching algorithms. We show that BaDNB outperforms previous complete veriﬁcation systems by a large margin, cutting average veriﬁcation times by factors up to 50 on adversarial robustness properties.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `RNUGWAFW` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-hij5agh4"></a>
### 4. Marabou 2.0: A Versatile Formal Analyzer of Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\HIJ5AGH4\`](file:///mnt/c/Users/victo/Zotero/storage/HIJ5AGH4/)
- **Arquivo Local:** `Wu et al. - 2024 - Marabou 2.0 A Versatile Formal Analyzer of Neural Networks.pdf` (441.5 KB)
- **Autores:** Haoze Wu, Omri Isac, Aleksandar Zeljić, Teruhiro Tagomori, Matthew Daggitt, Wen Kokke, Idan Refaeli, Guy Amir, Kyle Julian, Shahaf Bassan, Pei Huang, Ori Lahav, Min Wu, Min Zhang, Ekaterina Komendantskaya, Guy Katz, Clark Barrett
- **Ano:** 2024
- **DOI:** [10.48550/arXiv.2401.14461](https://doi.org/10.48550/arXiv.2401.14461)
- **URL Oficial:** [http://arxiv.org/abs/2401.14461](http://arxiv.org/abs/2401.14461)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> This paper serves as a comprehensive system description of version 2.0 of the Marabou framework for formal analysis of neural networks. We discuss the tool’s architectural design and highlight the major features and components introduced since its initial release.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `HIJ5AGH4` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Fundamento matemático essencial para a cadeia de bound propagation e domínios abstratos utilizados na etapa forward do PreQ-BMC e no finder do SBESC SSV 2026.

---

<a id="paper-6yzaezau"></a>
### 5. Reluplex: An Efficient SMT Solver for Verifying Deep Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\6YZAEZAU\`](file:///mnt/c/Users/victo/Zotero/storage/6YZAEZAU/)
- **Arquivo Local:** `Katz et al. - 2017 - Reluplex An Efficient SMT Solver for Verifying Deep Neural Networks.pdf` (600.0 KB)
- **Autores:** Guy Katz, Clark Barrett, David Dill, Kyle Julian, Mykel Kochenderfer
- **Ano:** 2017
- **URL Oficial:** [http://arxiv.org/abs/1702.01135](http://arxiv.org/abs/1702.01135)
- **Coleções no Zotero:** `Mestrado, QNN Quantization, Reference Papers Research`

#### Abstract / Resumo Original
> Deep neural networks have emerged as a widely used and eﬀective means for tackling complex, real-world problems. However, a major obstacle in applying them to safety-critical systems is the great difﬁculty in providing formal guarantees about their behavior. We present a novel, scalable, and eﬃcient technique for verifying properties of deep neural networks (or providing counter-examples). The technique is based on the simplex method, extended to handle the non-convex Rectiﬁed Linear Unit (ReLU ) activation function, which is a crucial ingredient in many modern neural networks. The veriﬁcation procedure tackles neural networks as a whole, without making any simplifying assumptions. We evaluated our technique on a prototype deep neural network implementation of the next-generation airborne collision avoidance system for unmanned aircraft (ACAS Xu). Results show that our technique can successfully prove properties of networks that are an order of magnitude larger than the largest networks veriﬁed using existing methods.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Utiliza codificação lógica em teorias SMT (bit-vectors QF_BV, aritmética linear/não-linear) e software model checking (ESBMC/Z3) para busca exata de contraexemplos e certificação formal.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `6YZAEZAU` e foi publicado em 2017.
- **Conexão com o PreQ-BMC:** Fundamento matemático essencial para a cadeia de bound propagation e domínios abstratos utilizados na etapa forward do PreQ-BMC e no finder do SBESC SSV 2026.

---

<a id="paper-prfqv6eq"></a>
### 6. The Marabou Framework for Verification and Analysis of Deep Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\PRFQV6EQ\`](file:///mnt/c/Users/victo/Zotero/storage/PRFQV6EQ/)
- **Arquivo Local:** `Katz et al. - 2019 - The Marabou Framework for Verification and Analysis of Deep Neural Networks.pdf` (512.2 KB)
- **Autores:** Isil Dillig, Serdar Tasiran, Guy Katz, Derek A. Huang, Duligur Ibeling, Kyle Julian, Christopher Lazarus, Rachel Lim, Parth Shah, Shantanu Thakoor, Haoze Wu, Aleksandar Zeljić, David L. Dill, Mykel J. Kochenderfer, Clark Barrett
- **Ano:** 2019
- **DOI:** [10.1007/978-3-030-25540-4_26](https://doi.org/10.1007/978-3-030-25540-4_26)
- **URL Oficial:** [http://link.springer.com/10.1007/978-3-030-25540-4_26](http://link.springer.com/10.1007/978-3-030-25540-4_26)
- **Coleções no Zotero:** `NN VERIFICATION, Reference Papers Research`

#### Abstract / Resumo Original
> Deep neural networks are revolutionizing the way complex systems are designed. Consequently, there is a pressing need for tools and techniques for network analysis and certiﬁcation. To help in addressing that need, we present Marabou, a framework for verifying deep neural networks. Marabou is an SMT-based tool that can answer queries about a network’s properties by transforming these queries into constraint satisfaction problems. It can accommodate networks with diﬀerent activation functions and topologies, and it performs high-level reasoning on the network that can curtail the search space and improve performance. It also supports parallel execution to further enhance scalability. Marabou accepts multiple input formats, including protocol buﬀer ﬁles generated by the popular TensorFlow framework for neural networks. We describe the system architecture and main components, evaluate the technique and discuss ongoing work.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Utiliza codificação lógica em teorias SMT (bit-vectors QF_BV, aritmética linear/não-linear) e software model checking (ESBMC/Z3) para busca exata de contraexemplos e certificação formal.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `PRFQV6EQ` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Fundamento matemático essencial para a cadeia de bound propagation e domínios abstratos utilizados na etapa forward do PreQ-BMC e no finder do SBESC SSV 2026.

---
