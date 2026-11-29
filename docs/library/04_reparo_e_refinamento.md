# 04. Reparo e Refinamento de Redes Neurais

Metodologias de refinamento guiado por contraexemplos (CEGAR, CEG4N) e técnicas de reparo de pesos para restauração de propriedades.

**Total de Artigos Catalogados:** 23

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [AIREPAIR: A Repair Platform for Neural Networks](#paper-gff9we44) | Xidan Song et al. (2022) | [`storage/GFF9WE44/`](file:///mnt/c/Users/victo/Zotero/storage/GFF9WE44/) |
| 2 | [An Abstraction-Refinement Approach to Verification of Artificial Neural Networks](#paper-ecznl4z7) | David Hutchison et al. (2010) | [`storage/ECZNL4Z7/`](file:///mnt/c/Users/victo/Zotero/storage/ECZNL4Z7/) |
| 3 | [An Abstraction-Refinement Approach to Verifying Convolutional Neural Networks](#paper-badnkeiq) | Matan Ostrovsky et al. (2022) | [`storage/BADNKEIQ/`](file:///mnt/c/Users/victo/Zotero/storage/BADNKEIQ/) |
| 4 | [An Automated Method for Neural Network Quantization Refinement](#paper-dmg8xpsa) | Lucas Carvalho Cordeiro | [`storage/DMG8XPSA/`](file:///mnt/c/Users/victo/Zotero/storage/DMG8XPSA/) |
| 5 | [An Automated Method for Neural Network Quantization Refinement](#paper-b26v4d7e) | Lucas Carvalho Cordeiro | [`storage/B26V4D7E/`](file:///mnt/c/Users/victo/Zotero/storage/B26V4D7E/) |
| 6 | [An Automated Method for Neural Network Quantization Refinement](#paper-yq3mx3ni) | Lucas Carvalho Cordeiro | [`storage/YQ3MX3NI/`](file:///mnt/c/Users/victo/Zotero/storage/YQ3MX3NI/) |
| 7 | [An Automated Method for Neural Network Quantization Refinement](#paper-azhbhsbe) | Lucas Carvalho Cordeiro | [`storage/AZHBHSBE/`](file:///mnt/c/Users/victo/Zotero/storage/AZHBHSBE/) |
| 8 | [An Automated Method for Neural Network Quantization Refinement](#paper-ejrgz6vz) | Lucas Carvalho Cordeiro | [`storage/EJRGZ6VZ/`](file:///mnt/c/Users/victo/Zotero/storage/EJRGZ6VZ/) |
| 9 | [Automated Verification and Repair of Quantized Neural Networks](#paper-4fwnd4fw) | Xidan Song | [`storage/4FWND4FW/`](file:///mnt/c/Users/victo/Zotero/storage/4FWND4FW/) |
| 10 | [Automated Verification and Repair of Quantized Neural Networks](#paper-x2h6t7dp) | Xidan Song | [`storage/X2H6T7DP/`](file:///mnt/c/Users/victo/Zotero/storage/X2H6T7DP/) |
| 11 | [Automated Verification and Repair of Quantized Neural Networks](#paper-6kfea9qp) | Xidan Song | [`storage/6KFEA9QP/`](file:///mnt/c/Users/victo/Zotero/storage/6KFEA9QP/) |
| 12 | [Counterexample Guided Neural Network Quantization Refinement](#paper-uq5jdec9) | João Batista P. Matos et al. (2024) | [`storage/UQ5JDEC9/`](file:///mnt/c/Users/victo/Zotero/storage/UQ5JDEC9/) |
| 13 | [Counterexample Guided Neural Network Quantization Refinement](#paper-aytmdcmu) | João Batista P. Matos et al. (2024) | [`storage/AYTMDCMU/`](file:///mnt/c/Users/victo/Zotero/storage/AYTMDCMU/) |
| 14 | [DL2: Training and Querying Neural Networks with Logic](#paper-uu5utsat) | Marc Fischer et al. | [`storage/UU5UTSAT/`](file:///mnt/c/Users/victo/Zotero/storage/UU5UTSAT/) |
| 15 | [Efficient Neural Network Verification via Adaptive Refinement and Adversarial Search](#paper-yi8zhkbn) | Henriksen P. et al. (2020) | [`storage/YI8ZHKBN/`](file:///mnt/c/Users/victo/Zotero/storage/YI8ZHKBN/) |
| 16 | [Minimal Modifications of Deep Neural Networks using Verification](#paper-j85qljfm) | Ben Goldberger et al. | [`storage/J85QLJFM/`](file:///mnt/c/Users/victo/Zotero/storage/J85QLJFM/) |
| 17 | [nnenum: Verification of ReLU Neural Networks with Optimized Abstraction Refinement](#paper-wupd4zzw) | Aaron Dutle et al. (2021) | [`storage/WUPD4ZZW/`](file:///mnt/c/Users/victo/Zotero/storage/WUPD4ZZW/) |
| 18 | [NNrepair: Constraint-based Repair of Neural Network Classifiers](#paper-tmrq9ble) | Muhammad Usman et al. (2021) | [`storage/TMRQ9BLE/`](file:///mnt/c/Users/victo/Zotero/storage/TMRQ9BLE/) |
| 19 | [Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement](#paper-bgqwwnx5) | Jianan Ma et al. (2025) | [`storage/BGQWWNX5/`](file:///mnt/c/Users/victo/Zotero/storage/BGQWWNX5/) |
| 20 | [QNNRepair: Quantized Neural Network Repair](#paper-npyz4kud) | Xidan Song et al. (2023) | [`storage/NPYZ4KUD/`](file:///mnt/c/Users/victo/Zotero/storage/NPYZ4KUD/) |
| 21 | [QNNRepair: Quantized Neural Network Repair](#paper-kt22wvqx) | Xidan Song et al. (2023) | [`storage/KT22WVQX/`](file:///mnt/c/Users/victo/Zotero/storage/KT22WVQX/) |
| 22 | [RNNRepair: Automatic RNN Repair via Model-based Analysis](#paper-3rvqifir) | Xiaofei Xie et al. | [`storage/3RVQIFIR/`](file:///mnt/c/Users/victo/Zotero/storage/3RVQIFIR/) |
| 23 | [RNNRepair: Automatic RNN Repair via Model-based Analysis](#paper-jtxdszby) | Xiaofei Xie et al. | [`storage/JTXDSZBY/`](file:///mnt/c/Users/victo/Zotero/storage/JTXDSZBY/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-gff9we44"></a>
### 1. AIREPAIR: A Repair Platform for Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\GFF9WE44\`](file:///mnt/c/Users/victo/Zotero/storage/GFF9WE44/)
- **Arquivo Local:** `Song et al. - 2022 - AIREPAIR A Repair Platform for Neural Networks.pdf` (448.3 KB)
- **Autores:** Xidan Song, Youcheng Sun, Mustafa A. Mustafa, Lucas Cordeiro
- **Ano:** 2022
- **DOI:** [10.48550/arXiv.2211.15387](https://doi.org/10.48550/arXiv.2211.15387)
- **URL Oficial:** [http://arxiv.org/abs/2211.15387](http://arxiv.org/abs/2211.15387)
- **Coleções no Zotero:** `NN VERIFICATION`

#### Abstract / Resumo Original
> We present AIREPAIR, a platform for repairing neural networks. It features the integration of existing network repair tools. Based on AIREPAIR, one can run different repair methods on the same model, thus enabling the fair comparison of different repair techniques. In this paper, we evaluate AIREPAIR with ﬁve recent repair methods on popular deeplearning datasets and models. Our evaluation conﬁrms the utility of AIREPAIR, by comparing and analyzing the results from different repair techniques. A demonstration is available at https://youtu.be/UkKw5neeWhw.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `GFF9WE44` e foi publicado em 2022.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-ecznl4z7"></a>
### 2. An Abstraction-Refinement Approach to Verification of Artificial Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\ECZNL4Z7\`](file:///mnt/c/Users/victo/Zotero/storage/ECZNL4Z7/)
- **Arquivo Local:** `Pulina e Tacchella - 2010 - An Abstraction-Refinement Approach to Verification of Artificial Neural Networks.pdf` (372.8 KB)
- **Autores:** David Hutchison, Takeo Kanade, Josef Kittler, Jon M. Kleinberg, Friedemann Mattern, John C. Mitchell, Moni Naor, Oscar Nierstrasz, C. Pandu Rangan, Bernhard Steffen, Madhu Sudan, Demetri Terzopoulos, Doug Tygar, Moshe Y. Vardi, Gerhard Weikum, Tayssir Touili, Byron Cook, Paul Jackson, Luca Pulina, Armando Tacchella
- **Ano:** 2010
- **DOI:** [10.1007/978-3-642-14295-6_24](https://doi.org/10.1007/978-3-642-14295-6_24)
- **URL Oficial:** [http://link.springer.com/10.1007/978-3-642-14295-6_24](http://link.springer.com/10.1007/978-3-642-14295-6_24)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> A key problem in the adoption of artiﬁcial neural networks in safetyrelated applications is that misbehaviors can be hardly ruled out with traditional analytical or probabilistic techniques. In this paper we focus on speciﬁc networks known as Multi-Layer Perceptrons (MLPs), and we propose a solution to verify their safety using abstractions to Boolean combinations of linear arithmetic constraints. We show that our abstractions are consistent, i.e., whenever the abstract MLP is declared to be safe, the same holds for the concrete one. Spurious counterexamples, on the other hand, trigger reﬁnements and can be leveraged to automate the correction of misbehaviors. We describe an implementation of our approach based on the HYSAT solver, detailing the abstraction-reﬁnement process and the automated correction strategy. Finally, we present experimental results conﬁrming the feasibility of our approach on a realistic case study.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `ECZNL4Z7` e foi publicado em 2010.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-badnkeiq"></a>
### 3. An Abstraction-Refinement Approach to Verifying Convolutional Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\BADNKEIQ\`](file:///mnt/c/Users/victo/Zotero/storage/BADNKEIQ/)
- **Arquivo Local:** `Ostrovsky et al. - 2022 - An Abstraction-Refinement Approach to Verifying Convolutional Neural Networks.pdf` (1.15 MB)
- **Autores:** Matan Ostrovsky, Clark Barrett, Guy Katz
- **Ano:** 2022
- **DOI:** [10.48550/arXiv.2201.01978](https://doi.org/10.48550/arXiv.2201.01978)
- **URL Oficial:** [http://arxiv.org/abs/2201.01978](http://arxiv.org/abs/2201.01978)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Convolutional neural networks have gained vast popularity due to their excellent performance in the ﬁelds of computer vision, image processing, and others. Unfortunately, it is now well known that convolutional networks often produce erroneous results — for example, minor perturbations of the inputs of these networks can result in severe classiﬁcation errors. Numerous veriﬁcation approaches have been proposed in recent years to prove the absence of such errors, but these are typically geared for fully connected networks and suﬀer from exacerbated scalability issues when applied to convolutional networks. To address this gap, we present here the Cnn-Abs framework, which is particularly aimed at the veriﬁcation of convolutional networks. The core of Cnn-Abs is an abstraction-reﬁnement technique, which simpliﬁes the veriﬁcation problem through the removal of convolutional connections in a way that soundly creates an over-approximation of the original problem; and which restores these connections if the resulting problem becomes too abstract. Cnn-Abs is designed to use existing veriﬁcation engines as a backend, and our evaluation demonstrates that it can signiﬁcantly boost the performance of a state-of-the-art DNN veriﬁcation engine, reducing runtime by 15.7% on average.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `BADNKEIQ` e foi publicado em 2022.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-dmg8xpsa"></a>
### 4. An Automated Method for Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\DMG8XPSA\`](file:///mnt/c/Users/victo/Zotero/storage/DMG8XPSA/)
- **Arquivo Local:** `Cordeiro - An Automated Method for Neural Network Quantization Refinement.pdf` (966.9 KB)
- **Autores:** Lucas Carvalho Cordeiro

#### Abstract / Resumo Original
> UNIVERSIDADE FEDERAL DO AMAZONAS – UFAM INSTITUTO DE COMPUTAÇÃO – ICOMP PROGRAMA DE PÓS-GRADUAÇÃO EM INFORMÁTICA – PPGI An Automated Method for Neural Network João Batista Pereira Matos Júnior João Batista Pereira Matos Júnior An Automated Method for Neural Network Tese de doutorado apresentada ao Programa

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `DMG8XPSA` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-b26v4d7e"></a>
### 5. An Automated Method for Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\B26V4D7E\`](file:///mnt/c/Users/victo/Zotero/storage/B26V4D7E/)
- **Arquivo Local:** `Cordeiro - An Automated Method for Neural Network Quantization Refinement.pdf` (966.9 KB)
- **Autores:** Lucas Carvalho Cordeiro
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> UNIVERSIDADE FEDERAL DO AMAZONAS – UFAM INSTITUTO DE COMPUTAÇÃO – ICOMP PROGRAMA DE PÓS-GRADUAÇÃO EM INFORMÁTICA – PPGI An Automated Method for Neural Network João Batista Pereira Matos Júnior João Batista Pereira Matos Júnior An Automated Method for Neural Network Tese de doutorado apresentada ao Programa

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `B26V4D7E` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-yq3mx3ni"></a>
### 6. An Automated Method for Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\YQ3MX3NI\`](file:///mnt/c/Users/victo/Zotero/storage/YQ3MX3NI/)
- **Arquivo Local:** `Cordeiro - An Automated Method for Neural Network Quantization Refinement.pdf` (966.9 KB)
- **Autores:** Lucas Carvalho Cordeiro

#### Abstract / Resumo Original
> UNIVERSIDADE FEDERAL DO AMAZONAS – UFAM INSTITUTO DE COMPUTAÇÃO – ICOMP PROGRAMA DE PÓS-GRADUAÇÃO EM INFORMÁTICA – PPGI An Automated Method for Neural Network João Batista Pereira Matos Júnior João Batista Pereira Matos Júnior An Automated Method for Neural Network Tese de doutorado apresentada ao Programa

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `YQ3MX3NI` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-azhbhsbe"></a>
### 7. An Automated Method for Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\AZHBHSBE\`](file:///mnt/c/Users/victo/Zotero/storage/AZHBHSBE/)
- **Arquivo Local:** `Cordeiro - An Automated Method for Neural Network Quantization Refinement.pdf` (966.9 KB)
- **Autores:** Lucas Carvalho Cordeiro

#### Abstract / Resumo Original
> UNIVERSIDADE FEDERAL DO AMAZONAS – UFAM INSTITUTO DE COMPUTAÇÃO – ICOMP PROGRAMA DE PÓS-GRADUAÇÃO EM INFORMÁTICA – PPGI An Automated Method for Neural Network João Batista Pereira Matos Júnior João Batista Pereira Matos Júnior An Automated Method for Neural Network Tese de doutorado apresentada ao Programa

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `AZHBHSBE` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-ejrgz6vz"></a>
### 8. An Automated Method for Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\EJRGZ6VZ\`](file:///mnt/c/Users/victo/Zotero/storage/EJRGZ6VZ/)
- **Arquivo Local:** `Cordeiro - An Automated Method for Neural Network Quantization Refinement.pdf` (966.9 KB)
- **Autores:** Lucas Carvalho Cordeiro
- **Coleções no Zotero:** `Thesis-Dissertation`

#### Abstract / Resumo Original
> UNIVERSIDADE FEDERAL DO AMAZONAS – UFAM INSTITUTO DE COMPUTAÇÃO – ICOMP PROGRAMA DE PÓS-GRADUAÇÃO EM INFORMÁTICA – PPGI An Automated Method for Neural Network João Batista Pereira Matos Júnior João Batista Pereira Matos Júnior An Automated Method for Neural Network Tese de doutorado apresentada ao Programa

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `EJRGZ6VZ` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-4fwnd4fw"></a>
### 9. Automated Verification and Repair of Quantized Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\4FWND4FW\`](file:///mnt/c/Users/victo/Zotero/storage/4FWND4FW/)
- **Arquivo Local:** `Song - Automated Verification and Repair of Quantized Neural Networks.pdf` (2.92 MB)
- **Autores:** Xidan Song

#### Abstract / Resumo Original
> 9 Declaration of originality 11 Copyright statement 12 List of publications 13 Acknowledgements 14 Terms and abbreviations 15

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Aborda a verificação formal de propriedades de segurança e robustez local em redes neurais após a quantização para representações de baixa precisão (ponto fixo, inteiros ou binarização).
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `4FWND4FW` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-x2h6t7dp"></a>
### 10. Automated Verification and Repair of Quantized Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\X2H6T7DP\`](file:///mnt/c/Users/victo/Zotero/storage/X2H6T7DP/)
- **Arquivo Local:** `Song - Automated Verification and Repair of Quantized Neural Networks.pdf` (2.92 MB)
- **Autores:** Xidan Song

#### Abstract / Resumo Original
> 9 Declaration of originality 11 Copyright statement 12 List of publications 13 Acknowledgements 14 Terms and abbreviations 15

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Aborda a verificação formal de propriedades de segurança e robustez local em redes neurais após a quantização para representações de baixa precisão (ponto fixo, inteiros ou binarização).
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `X2H6T7DP` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-6kfea9qp"></a>
### 11. Automated Verification and Repair of Quantized Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\6KFEA9QP\`](file:///mnt/c/Users/victo/Zotero/storage/6KFEA9QP/)
- **Arquivo Local:** `Song - Automated Verification and Repair of Quantized Neural Networks.pdf` (2.92 MB)
- **Autores:** Xidan Song
- **Coleções no Zotero:** `Thesis-Dissertation`

#### Abstract / Resumo Original
> 9 Declaration of originality 11 Copyright statement 12 List of publications 13 Acknowledgements 14 Terms and abbreviations 15

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Aborda a verificação formal de propriedades de segurança e robustez local em redes neurais após a quantização para representações de baixa precisão (ponto fixo, inteiros ou binarização).
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `6KFEA9QP` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-uq5jdec9"></a>
### 12. Counterexample Guided Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\UQ5JDEC9\`](file:///mnt/c/Users/victo/Zotero/storage/UQ5JDEC9/)
- **Arquivo Local:** `Matos et al. - 2024 - Counterexample Guided Neural Network Quantization Refinement.pdf` (1.92 MB)
- **Autores:** João Batista P. Matos, Eddie B. De Lima Filho, Iury Bessa, Edoardo Manino, Xidan Song, Lucas C. Cordeiro
- **Ano:** 2024
- **Veículo / Publicação:** file:///home/joao/Documents/Mestrado/00_Articles/2203.11629v1.pdf
- **DOI:** [10.1109/TCAD.2023.3335313](https://doi.org/10.1109/TCAD.2023.3335313)
- **URL Oficial:** [https://ieeexplore.ieee.org/document/10324349/](https://ieeexplore.ieee.org/document/10324349/)
- **Coleções no Zotero:** `QNN Quantization, Reference Papers Research`

#### Abstract / Resumo Original
> Deploying neural networks (NNs) in low-resource domains is challenging because of their high computing, memory, and power requirements. For this reason, NNs are often quantized before deployment, but such an approach degrades their accuracy. Thus, we propose the counterexample-guided neural network quantization reﬁnement (CEG4N) framework, which combines search-based quantization and equivalence checking. The former minimizes computational requirements, while the latter guarantees that the behavior of an NN does not change after quantization. We evaluate CEG4N on a diverse set of benchmarks, including large and small NNs. Our technique successfully quantizes the networks in the chosen evaluation set, while producing models with up to 163% better accuracy than state-of-the-art techniques.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `UQ5JDEC9` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-aytmdcmu"></a>
### 13. Counterexample Guided Neural Network Quantization Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\AYTMDCMU\`](file:///mnt/c/Users/victo/Zotero/storage/AYTMDCMU/)
- **Arquivo Local:** `2312.12679v2.pdf` (7.13 MB)
- **Autores:** João Batista P. Matos, Eddie B. De Lima Filho, Iury Bessa, Edoardo Manino, Xidan Song, Lucas C. Cordeiro
- **Ano:** 2024
- **Veículo / Publicação:** file:///home/joao/Documents/Mestrado/00_Articles/2203.11629v1.pdf
- **DOI:** [10.1109/TCAD.2023.3335313](https://doi.org/10.1109/TCAD.2023.3335313)
- **URL Oficial:** [https://ieeexplore.ieee.org/document/10324349/](https://ieeexplore.ieee.org/document/10324349/)
- **Coleções no Zotero:** `QNN Quantization, Reference Papers Research`

#### Abstract / Resumo Original
> Deploying neural networks (NNs) in low-resource domains is challenging because of their high computing, memory, and power requirements. For this reason, NNs are often quantized before deployment, but such an approach degrades their accuracy. Thus, we propose the counterexample-guided neural network quantization reﬁnement (CEG4N) framework, which combines search-based quantization and equivalence checking. The former minimizes computational requirements, while the latter guarantees that the behavior of an NN does not change after quantization. We evaluate CEG4N on a diverse set of benchmarks, including large and small NNs. Our technique successfully quantizes the networks in the chosen evaluation set, while producing models with up to 163% better accuracy than state-of-the-art techniques.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `AYTMDCMU` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-uu5utsat"></a>
### 14. DL2: Training and Querying Neural Networks with Logic
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\UU5UTSAT\`](file:///mnt/c/Users/victo/Zotero/storage/UU5UTSAT/)
- **Arquivo Local:** `Fischer et al. - DL2 Training and Querying Neural Networks with Logic.pdf` (467.0 KB)
- **Autores:** Marc Fischer, Mislav Balunovic, Dana Drachsler-Cohen, Timon Gehr, Ce Zhang, Martin Vechev
- **Coleções no Zotero:** `NN Repair`

#### Abstract / Resumo Original
> We present DL2, a system for training and querying neural networks with logical constraints. Using DL2, one can declaratively specify domain knowledge constraints to be enforced during training, as well as pose queries on the model to ﬁnd inputs that satisfy a set of constraints. DL2 works by translating logical constraints into a loss function with desirable mathematical properties. The loss is then minimized with standard gradientbased methods. We evaluate DL2 by training networks with interesting constraints in unsupervised, semi-supervised and supervised settings. Our experimental evaluation demonstrates that DL2 is more expressive than prior approaches combining logic and neural networks, and its loss functions are better suited for optimization. Further, we show that for a number of queries, DL2 can ﬁnd the desired inputs in seconds (even for large models such as ResNet-50 on ImageNet).

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `UU5UTSAT` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-yi8zhkbn"></a>
### 15. Efficient Neural Network Verification via Adaptive Refinement and Adversarial Search
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\YI8ZHKBN\`](file:///mnt/c/Users/victo/Zotero/storage/YI8ZHKBN/)
- **Arquivo Local:** `Henriksen P. e Lomuscio A. - 2020 - Efficient Neural Network Verification via Adaptive Refinement and Adversarial Search.pdf` (444.2 KB)
- **Autores:** Henriksen P., Lomuscio A.
- **Ano:** 2020
- **DOI:** [10.3233/FAIA200385](https://doi.org/10.3233/FAIA200385)
- **URL Oficial:** [https://www.medra.org/servlet/aliasResolver?alias=iospressISBN&isbn=978-1-64368-100-9&spage=2513&doi=10.3233/FAIA200385](https://www.medra.org/servlet/aliasResolver?alias=iospressISBN&isbn=978-1-64368-100-9&spage=2513&doi=10.3233/FAIA200385)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> We propose a novel veriﬁcation method for highdimensional feed-forward neural networks governed by ReLU, Sigmoid and Tanh activation functions. We show that the method is complete for ReLU networks and sound for other activation functions. The technique extends symbolic interval propagation by using gradient-descent to locate counter-examples from spurious solutions generated by the associated LP problems. The approach includes a novel adaptive splitting strategy intended to reﬁne the nodes with the greatest impact on the output of the network. The resulting implementation, called VERINET, achieved speed-ups of approximately one order of magnitude for safe cases and three orders of magnitude for unsafe cases on MNIST models against SoA complete methods. VERINET could verify networks of over 50,000 ReLU nodes trained on the CIFAR-10 data-set; these are larger than networks that could previously veriﬁed via complete methods.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `YI8ZHKBN` e foi publicado em 2020.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-j85qljfm"></a>
### 16. Minimal Modifications of Deep Neural Networks using Verification
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\J85QLJFM\`](file:///mnt/c/Users/victo/Zotero/storage/J85QLJFM/)
- **Arquivo Local:** `Goldberger et al. - Minimal Modifications of Deep Neural Networks using Verification.pdf` (565.7 KB)
- **Autores:** Ben Goldberger, Guy Katz, Yossi Adi, Joseph Keshet
- **DOI:** [10.29007/699q](https://doi.org/10.29007/699q)
- **URL Oficial:** [https://easychair.org/publications/paper/CWhF](https://easychair.org/publications/paper/CWhF)
- **Coleções no Zotero:** `NN Repair`

#### Abstract / Resumo Original
> Deep neural networks (DNNs) are revolutionizing the way complex systems are designed, developed and maintained. As part of the life cycle of DNN-based systems, there is often a need to modify a DNN in subtle ways that aﬀect certain aspects of its behavior, while leaving other aspects of its behavior unchanged (e.g., if a bug is discovered and needs to be ﬁxed, without altering other functionality). Unfortunately, retraining a DNN is often diﬃcult and expensive, and may produce a new DNN that is quite diﬀerent from the original. We leverage recent advances in DNN veriﬁcation and propose a technique for modifying a DNN according to certain requirements, in a way that is provably minimal, does not require any retraining, and is thus less likely to aﬀect other aspects of the DNN’s behavior. Using a proof-of-concept implementation, we demonstrate the usefulness and potential of our approach in addressing two real-world needs: (i) measuring the resilience of DNN watermarking schemes; and (ii) bug repair in already-trained DNNs.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `J85QLJFM` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-wupd4zzw"></a>
### 17. nnenum: Verification of ReLU Neural Networks with Optimized Abstraction Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\WUPD4ZZW\`](file:///mnt/c/Users/victo/Zotero/storage/WUPD4ZZW/)
- **Arquivo Local:** `Bak - 2021 - nnenum Verification of ReLU Neural Networks with Optimized Abstraction Refinement.pdf` (334.3 KB)
- **Autores:** Aaron Dutle, Mariano M. Moscato, Laura Titolo, César A. Muñoz, Ivan Perez, Stanley Bak
- **Ano:** 2021
- **DOI:** [10.1007/978-3-030-76384-8_2](https://doi.org/10.1007/978-3-030-76384-8_2)
- **URL Oficial:** [https://link.springer.com/10.1007/978-3-030-76384-8_2](https://link.springer.com/10.1007/978-3-030-76384-8_2)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> The surge of interest in applications of deep neural networks has led to a surge of interest in veriﬁcation methods for such architectures. In summer 2020, the ﬁrst international competition on neural network veriﬁcation was held. This paper presents and evaluates the main optimizations used in the nnenum tool, which outperformed all other tools in the ACAS Xu benchmark category, sometimes by orders of magnitude. The method uses fast abstractions for speed, combined with reﬁnement through ReLU splitting to increase accuracy when properties cannot be proven. Although the abstraction reﬁnement process is a classic approach in formal methods, directly applying it to the neural network veriﬁcation problem actually reduces performance, due to a cascade of overapproxmation error when using abstraction. This makes optimizations and their systematic evaluation essential for high performance.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `WUPD4ZZW` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-tmrq9ble"></a>
### 18. NNrepair: Constraint-based Repair of Neural Network Classifiers
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\TMRQ9BLE\`](file:///mnt/c/Users/victo/Zotero/storage/TMRQ9BLE/)
- **Arquivo Local:** `Usman et al. - 2021 - NNrepair Constraint-based Repair of Neural Network Classifiers.pdf` (718.0 KB)
- **Autores:** Muhammad Usman, Divya Gopinath, Youcheng Sun, Yannic Noller, Corina Pasareanu
- **Ano:** 2021
- **DOI:** [10.48550/arXiv.2103.12535](https://doi.org/10.48550/arXiv.2103.12535)
- **URL Oficial:** [http://arxiv.org/abs/2103.12535](http://arxiv.org/abs/2103.12535)
- **Coleções no Zotero:** `NN Repair`

#### Abstract / Resumo Original
> We present NNrepair, a constraint-based technique for repairing neural network classiﬁers. The technique aims to ﬁx the logic of the network at an intermediate layer or at the last layer. NNrepair ﬁrst uses fault localization to ﬁnd potentially faulty network parameters (such as the weights) and then performs repair using constraint solving to apply small modiﬁcations to the parameters to remedy the defects. We present novel strategies to enable precise yet eﬃcient repair such as inferring correctness speciﬁcations to act as oracles for intermediate layer repair, and generation of experts for each class. We demonstrate the technique in the context of three diﬀerent scenarios: (1) Improving the overall accuracy of a model, (2) Fixing security vulnerabilities caused by poisoning of training data and (3) Improving the robustness of the network against adversarial attacks. Our evaluation on MNIST and CIFAR-10 models shows that NNrepair can improve the accuracy by 45.56 percentage points on poisoned data and 10.40 percentage points on adversarial data. NNrepair also provides small improvement in the overall accuracy of models, without requiring new data or re-training.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `TMRQ9BLE` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-bgqwwnx5"></a>
### 19. Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\BGQWWNX5\`](file:///mnt/c/Users/victo/Zotero/storage/BGQWWNX5/)
- **Arquivo Local:** `Ma et al. - 2025 - Provable Repair of Deep Neural Network Defects by Preimage Synthesis and Property Refinement.pdf` (4.18 MB)
- **Autores:** Jianan Ma, Jingyi Wang, Qi Xuan, Zhen Wang
- **Ano:** 2025
- **DOI:** [10.1145/3719027.3765057](https://doi.org/10.1145/3719027.3765057)
- **URL Oficial:** [https://dl.acm.org/doi/10.1145/3719027.3765057](https://dl.acm.org/doi/10.1145/3719027.3765057)
- **Coleções no Zotero:** `Preimage`

#### Abstract / Resumo Original
> and achieving significantly improved generalization, with a speedup of 5× to 2000× over existing provable approaches. In region-wise repair, ProRepair successfully repairs all 36 safety property violation instances (compared to 8 by the best existing method), and can handle 18× higher dimensional spaces. It is known that deep neural networks may exhibit dangerous behaviors under various security threats (e.g., backdoor attacks, adversarial attacks and safety property violation) and there exists an ongoing arms race between attackers and defenders. In this work, we propose a complementary perspective to utilize recent progress on “neural network repair” to mitigate these security threats and repair various kinds of neural network defects (arising from different security threats) within a unified framework, offering a potential silver bullet solution to real-world scenarios. To substantially push the boundary of existing repair techniques (suffering from limitations such as lack of guarantees, limited scalability, considerable overhead, etc) in addressing more practical contexts, we propose ProRepair, a novel provable neural network repair framework driven by formal preimage synthesis and property refinement. The key intuitions are: (i) synthesizing a precise proxy box to characterize the feature space preimage, which can derive a bounded distance term sufficient to guide the sub

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `BGQWWNX5` e foi publicado em 2025.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-npyz4kud"></a>
### 20. QNNRepair: Quantized Neural Network Repair
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\NPYZ4KUD\`](file:///mnt/c/Users/victo/Zotero/storage/NPYZ4KUD/)
- **Arquivo Local:** `Song et al. - 2023 - QNNRepair Quantized Neural Network Repair.pdf` (690.8 KB)
- **Autores:** Xidan Song, Youcheng Sun, Mustafa A. Mustafa, Lucas C. Cordeiro
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2306.13793](https://doi.org/10.48550/arXiv.2306.13793)
- **URL Oficial:** [http://arxiv.org/abs/2306.13793](http://arxiv.org/abs/2306.13793)
- **Coleções no Zotero:** `QNN Quantization, Reference Papers Research`

#### Abstract / Resumo Original
> We present QNNRepair, the first method in the literature for repairing quantized neural networks (QNNs). QNNRepair aims to improve the accuracy of a neural network model after quantization. It accepts the full-precision and weight-quantized neural networks, together with a repair dataset of passing and failing tests. At first, QNNRepair applies a software fault localization method to identify the neurons that cause performance degradation during neural network quantization. Then, it formulates the repair problem into a MILP, solving neuron weight parameters, which corrects the QNN’s performance on failing tests while not compromising its performance on passing tests. We evaluate QNNRepair with widely used neural network architectures such as MobileNetV2, ResNet, and VGGNet on popular datasets, including high-resolution images. We also compare QNNRepair with the state-of-the-art data-free quantization method SQuant [22]. According to the experiment results, we conclude that QNNRepair is effective in improving the quantized model’s performance in most cases. Its repaired models have 24% higher accuracy than SQuant’s in the independent validation set, especially for the ImageNet dataset.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Modela as ativações não-lineares (como ReLU) e restrições de quantização via Programação Linear Inteira Mista (MILP/ILP), resolvendo problemas de otimização exata via solvers como Gurobi ou CBC.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `NPYZ4KUD` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-kt22wvqx"></a>
### 21. QNNRepair: Quantized Neural Network Repair
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\KT22WVQX\`](file:///mnt/c/Users/victo/Zotero/storage/KT22WVQX/)
- **Arquivo Local:** `milp-emsoft22.pdf` (1.64 MB)
- **Autores:** Xidan Song, Youcheng Sun, Mustafa A. Mustafa, Lucas C. Cordeiro
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2306.13793](https://doi.org/10.48550/arXiv.2306.13793)
- **URL Oficial:** [http://arxiv.org/abs/2306.13793](http://arxiv.org/abs/2306.13793)
- **Coleções no Zotero:** `QNN Quantization, Reference Papers Research`

#### Abstract / Resumo Original
> We present QNNRepair, the first method in the literature for repairing quantized neural networks (QNNs). QNNRepair aims to improve the accuracy of a neural network model after quantization. It accepts the full-precision and weight-quantized neural networks, together with a repair dataset of passing and failing tests. At first, QNNRepair applies a software fault localization method to identify the neurons that cause performance degradation during neural network quantization. Then, it formulates the repair problem into a MILP, solving neuron weight parameters, which corrects the QNN’s performance on failing tests while not compromising its performance on passing tests. We evaluate QNNRepair with widely used neural network architectures such as MobileNetV2, ResNet, and VGGNet on popular datasets, including high-resolution images. We also compare QNNRepair with the state-of-the-art data-free quantization method SQuant [22]. According to the experiment results, we conclude that QNNRepair is effective in improving the quantized model’s performance in most cases. Its repaired models have 24% higher accuracy than SQuant’s in the independent validation set, especially for the ImageNet dataset.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Modela as ativações não-lineares (como ReLU) e restrições de quantização via Programação Linear Inteira Mista (MILP/ILP), resolvendo problemas de otimização exata via solvers como Gurobi ou CBC.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `KT22WVQX` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Relevância DIRETA para a dissertação e artigos PreQ-BMC (LADC 2026 e SBESC 2026). Serve como linha de base conceitual (baseline), fundamentação teórica de preimagens ou comparação experimental direta.

---

<a id="paper-3rvqifir"></a>
### 22. RNNRepair: Automatic RNN Repair via Model-based Analysis
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\3RVQIFIR\`](file:///mnt/c/Users/victo/Zotero/storage/3RVQIFIR/)
- **Arquivo Local:** `Xie et al. - RNNRepair Automatic RNN Repair via Model-based Analysis.pdf` (792.9 KB)
- **Autores:** Xiaofei Xie, Wenbo Guo, Lei Ma, Wei Le, Jian Wang, Lingjun Zhou, Xinyu Xing, Yang Liu
- **Coleções no Zotero:** `NN Repair`

#### Abstract / Resumo Original
> Deep neural networks are vulnerable to adversarial attacks. Due to their black-box nature, it is rather challenging to interpret and properly repair these incorrect behaviors. This paper focuses on interpreting and repairing the incorrect behaviors of Recurrent Neural Networks (RNNs). We propose a lightweight model-based approach (RNNRepair) to help understand and repair incorrect behaviors of an RNN. Speciﬁcally, we build an inﬂuence model to characterize the stateful and statistical behaviors of an RNN over all the training data and to perform the inﬂuence analysis for the errors. Compared with the existing techniques on inﬂuence function, our method can efﬁciently estimate the inﬂuence of existing or newly added training samples for a given prediction at both sample level and segmentation level. Our empirical evaluation shows that the proposed inﬂuence model is able to extract accurate and understandable features. Based on the inﬂuence model, our proposed technique could effectively infer the inﬂuential instances from not only an entire testing sequence but also a segment within that sequence. Moreover, with the sample-level and segmentlevel inﬂuence relations, RNNRepair could further remediate two types of incorrect predictions at the sample level and segment level.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `3RVQIFIR` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-jtxdszby"></a>
### 23. RNNRepair: Automatic RNN Repair via Model-based Analysis
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\JTXDSZBY\`](file:///mnt/c/Users/victo/Zotero/storage/JTXDSZBY/)
- **Arquivo Local:** `Xie et al. - RNNRepair Automatic RNN Repair via Model-based Analysis.pdf` (792.9 KB)
- **Autores:** Xiaofei Xie, Wenbo Guo, Lei Ma, Wei Le, Jian Wang, Lingjun Zhou, Xinyu Xing, Yang Liu

#### Abstract / Resumo Original
> Deep neural networks are vulnerable to adversarial attacks. Due to their black-box nature, it is rather challenging to interpret and properly repair these incorrect behaviors. This paper focuses on interpreting and repairing the incorrect behaviors of Recurrent Neural Networks (RNNs). We propose a lightweight model-based approach (RNNRepair) to help understand and repair incorrect behaviors of an RNN. Speciﬁcally, we build an inﬂuence model to characterize the stateful and statistical behaviors of an RNN over all the training data and to perform the inﬂuence analysis for the errors. Compared with the existing techniques on inﬂuence function, our method can efﬁciently estimate the inﬂuence of existing or newly added training samples for a given prediction at both sample level and segmentation level. Our empirical evaluation shows that the proposed inﬂuence model is able to extract accurate and understandable features. Based on the inﬂuence model, our proposed technique could effectively infer the inﬂuential instances from not only an entire testing sequence but also a segment within that sequence. Moreover, with the sample-level and segmentlevel inﬂuence relations, RNNRepair could further remediate two types of incorrect predictions at the sample level and segment level.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Investiga metodologias automatizadas de reparo em redes neurais para corrigir classificações incorretas ou violações de especificações formais sem degradar a acurácia global.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `JTXDSZBY` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---
