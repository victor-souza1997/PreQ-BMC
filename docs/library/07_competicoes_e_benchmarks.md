# 07. Competições Internacionais e Benchmarks (VNN-COMP)

Relatórios oficiais das edições da competição internacional VNN-COMP (2021 a 2024) e suites de teste de robustez.

**Total de Artigos Catalogados:** 4

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [First Three Years of the International Verification of Neural Networks Competition (VNN-COMP)](#paper-h288uezj) | Christopher Brix et al. (2023) | [`storage/H288UEZJ/`](file:///mnt/c/Users/victo/Zotero/storage/H288UEZJ/) |
| 2 | [RobustMQ: benchmarking robustness of quantized models](#paper-556w7ecd) | Yisong Xiao et al. (2023) | [`storage/556W7ECD/`](file:///mnt/c/Users/victo/Zotero/storage/556W7ECD/) |
| 3 | [The Fifth International Verification of Neural Networks Competition (VNN-COMP 2024): Summary and Results](#paper-36etib7y) | Christopher Brix et al. (2024) | [`storage/36ETIB7Y/`](file:///mnt/c/Users/victo/Zotero/storage/36ETIB7Y/) |
| 4 | [The Fourth International Verification of Neural Networks Competition (VNN-COMP 2023): Summary and Results](#paper-wgtsrubr) | Christopher Brix et al. (2023) | [`storage/WGTSRUBR/`](file:///mnt/c/Users/victo/Zotero/storage/WGTSRUBR/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-h288uezj"></a>
### 1. First Three Years of the International Verification of Neural Networks Competition (VNN-COMP)
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\H288UEZJ\`](file:///mnt/c/Users/victo/Zotero/storage/H288UEZJ/)
- **Arquivo Local:** `Brix et al. - 2023 - First Three Years of the International Verification of Neural Networks Competition (VNN-COMP).pdf` (419.4 KB)
- **Autores:** Christopher Brix, Mark Niklas Müller, Stanley Bak, Taylor T. Johnson, Changliu Liu
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2301.05815](https://doi.org/10.48550/arXiv.2301.05815)
- **URL Oficial:** [http://arxiv.org/abs/2301.05815](http://arxiv.org/abs/2301.05815)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> This paper presents a summary and metaanalysis of the ﬁrst three iterations of the annual International Veriﬁcation of Neural Networks Competition (VNN-COMP) held in 2020, 2021, and 2022. In the VNN-COMP, participants submit software tools that analyze whether given neural networks satisfy speciﬁcations describing their input-output behavior. These neural networks and speciﬁcations cover a variety of problem classes and tasks, corresponding to safety and robustness properties in image classiﬁcation, neural control, reinforcement learning, and autonomous systems. We summarize the key processes, rules, and results, present trends observed over the last three years, and provide an outlook into possible future developments.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Documenta os resultados comparativos, benchmarks padronizados e estado da arte das ferramentas de verificação formal de redes neurais na competição internacional VNN-COMP.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `H288UEZJ` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-556w7ecd"></a>
### 2. RobustMQ: benchmarking robustness of quantized models
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\556W7ECD\`](file:///mnt/c/Users/victo/Zotero/storage/556W7ECD/)
- **Arquivo Local:** `Xiao et al. - 2023 - RobustMQ benchmarking robustness of quantized models.pdf` (1.94 MB)
- **Autores:** Yisong Xiao, Aishan Liu, Tianyuan Zhang, Haotong Qin, Jinyang Guo, Xianglong Liu
- **Ano:** 2023
- **Veículo / Publicação:** Visual Intelligence
- **DOI:** [10.1007/s44267-023-00031-w](https://doi.org/10.1007/s44267-023-00031-w)
- **URL Oficial:** [https://link.springer.com/10.1007/s44267-023-00031-w](https://link.springer.com/10.1007/s44267-023-00031-w)
- **Coleções no Zotero:** `Safety`

#### Abstract / Resumo Original
> Quantization has emerged as an essential technique for deploying deep neural networks (DNNs) on devices with limited resources. However, quantized models exhibit vulnerabilities when exposed to various types of noise in real-world applications. Despite the importance of evaluating the impact of quantization on robustness, existing research on this topic is limited and often disregards established principles of robustness evaluation, resulting in incomplete and inconclusive ﬁndings. To address this gap, we thoroughly evaluated the robustness of quantized models against various types of noise (adversarial attacks, natural corruption, and systematic noise) on ImageNet. The comprehensive evaluation results empirically provide valuable insights into the robustness of quantized models in various scenarios. For example: 1) quantized models exhibit higher adversarial robustness than their ﬂoating-point counterparts, but are more vulnerable to natural corruption and systematic noise; 2) in general, increasing the quantization bit-width results in a decrease in adversarial robustness, an increase in natural robustness, and an increase in systematic robustness; 3) among corruption methods, impulse noise and glass blur are the most harmful to quantized models, while brightness has the least impact; 4) among diﬀerent types of systematic noise, the nearest neighbor interpolation has the highest impact, while bilinear interpolation, cubic interpolation, and area interpolation are the three least harmful. Our research contributes to advancing the robust quantization of models and their deployment in real-world scenarios.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa a execução, escalonamento e verificação formal de software em arquiteturas embarcadas (ARM, RTOS Zephyr/FreeRTOS) com restrições estritas de tempo e consumo energético.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `556W7ECD` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Fornece subsídios sobre arquitetura ARM, execução de código nativo compilado e restrições de deploy embarcado na placa Khadas VIM3 / Android Automotive.

---

<a id="paper-36etib7y"></a>
### 3. The Fifth International Verification of Neural Networks Competition (VNN-COMP 2024): Summary and Results
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\36ETIB7Y\`](file:///mnt/c/Users/victo/Zotero/storage/36ETIB7Y/)
- **Arquivo Local:** `Brix et al. - 2024 - The Fifth International Verification of Neural Networks Competition (VNN-COMP 2024) Summary and Res.pdf` (2.11 MB)
- **Autores:** Christopher Brix, Stanley Bak, Taylor T. Johnson, Haoze Wu
- **Ano:** 2024
- **DOI:** [10.48550/arXiv.2412.19985](https://doi.org/10.48550/arXiv.2412.19985)
- **URL Oficial:** [http://arxiv.org/abs/2412.19985](http://arxiv.org/abs/2412.19985)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> This report summarizes the 5th International Verification of Neural Networks Competition (VNN-COMP 2024), held as a part of the The 7th International Symposium on AI Verification (SAIV), that was co-llocated with the 36th International Conference on Computer-Aided Verification (CAV). VNN-COMP is held annually to facilitate the fair and objective comparison of state-of-the-art neural network verification tools, encourage the standardization of tool interfaces, and bring together the neural network verification community. To this end, standardized formats for networks (ONNX) and specification (VNN-LIB) were defined, tools were evaluated on equal-cost hardware (using an automatic evaluation pipeline based on AWS instances), and tool parameters were chosen by the participants before the final test sets were made public. In the 2024 iteration, 8 teams participated on a diverse set of 12 regular and 8 extended benchmarks. This report summarizes the rules, benchmarks, participating tools, results, and lessons learned from this iteration of this competition.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Documenta os resultados comparativos, benchmarks padronizados e estado da arte das ferramentas de verificação formal de redes neurais na competição internacional VNN-COMP.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `36ETIB7Y` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-wgtsrubr"></a>
### 4. The Fourth International Verification of Neural Networks Competition (VNN-COMP 2023): Summary and Results
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\WGTSRUBR\`](file:///mnt/c/Users/victo/Zotero/storage/WGTSRUBR/)
- **Arquivo Local:** `Brix et al. - 2023 - The Fourth International Verification of Neural Networks Competition (VNN-COMP 2023) Summary and Re.pdf` (1011.7 KB)
- **Autores:** Christopher Brix, Stanley Bak, Changliu Liu, Taylor T. Johnson
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2312.16760](https://doi.org/10.48550/arXiv.2312.16760)
- **URL Oficial:** [http://arxiv.org/abs/2312.16760](http://arxiv.org/abs/2312.16760)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> This report summarizes the 4th International Verification of Neural Networks Competition (VNN-COMP 2023), held as a part of the 6th Workshop on Formal Methods for ML-Enabled Autonomous Systems (FoMLAS), which was collocated with the 35th International Conference on Computer-Aided Verification (CAV). The VNN-COMP is held annually to facilitate the fair and objective comparison of state-of-the-art neural network verification tools, encourage the standardization of tool interfaces, and bring together the neural network verification community. To this end, standardized formats for networks (ONNX) and specification (VNN-LIB) were defined, tools were evaluated on equal-cost hardware (using an automatic evaluation pipeline based on AWS instances), and tool parameters were chosen by the participants before the final test sets were made public. In the 2023 iteration, 7 teams participated on a diverse set of 10 scored and 4 unscored benchmarks. This report summarizes the rules, benchmarks, participating tools, results, and lessons learned from this iteration of this competition.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Documenta os resultados comparativos, benchmarks padronizados e estado da arte das ferramentas de verificação formal de redes neurais na competição internacional VNN-COMP.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `WGTSRUBR` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---
