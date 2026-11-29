# 03. Quantização e Inferência em Ponto Fixo

Técnicas de quantização pós-treinamento (PTQ), treinamento consciente de quantização (QAT), formatos de ponto fixo e surveys de eficiência.

**Total de Artigos Catalogados:** 14

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [A comprehensive review of model compression techniques in machine learning](#paper-ak925jcj) | Pierre Vilar Dantas et al. (2024) | [`storage/AK925JCJ/`](file:///mnt/c/Users/victo/Zotero/storage/AK925JCJ/) |
| 2 | [A Survey of Quantization Methods for Efficient Neural Network Inference](#paper-7fvchyk2) | Amir Gholami et al. (2021) | [`storage/7FVCHYK2/`](file:///mnt/c/Users/victo/Zotero/storage/7FVCHYK2/) |
| 3 | [Adaptive Quantization for Deep Neural Network](#paper-mcymsh4l) | Yiren Zhou et al. (2018) | [`storage/MCYMSH4L/`](file:///mnt/c/Users/victo/Zotero/storage/MCYMSH4L/) |
| 4 | [Defensive Quantization: When Efficiency Meets Robustness](#paper-3xp2g9u9) | Ji Lin et al. (2019) | [`storage/3XP2G9U9/`](file:///mnt/c/Users/victo/Zotero/storage/3XP2G9U9/) |
| 5 | [EvoQ: Mixed Precision Quantization of DNNs via Sensitivity Guided Evolutionary Search](#paper-fhlisx9e) | Yong Yuan et al. (2020) | [`storage/FHLISX9E/`](file:///mnt/c/Users/victo/Zotero/storage/FHLISX9E/) |
| 6 | [Integer-arithmetic-only Certified Robustness for Quantized Neural Networks](#paper-ttm9xyib) | Haowen Lin et al. (2021) | [`storage/TTM9XYIB/`](file:///mnt/c/Users/victo/Zotero/storage/TTM9XYIB/) |
| 7 | [Integer-arithmetic-only Certified Robustness for Quantized Neural Networks](#paper-6cssdif6) | Haowen Lin et al. (2021) | [`storage/6CSSDIF6/`](file:///mnt/c/Users/victo/Zotero/storage/6CSSDIF6/) |
| 8 | [Low-bit Quantization of Neural Networks for Efficient Inference](#paper-672yiffv) | Yoni Choukroun et al. (2019) | [`storage/672YIFFV/`](file:///mnt/c/Users/victo/Zotero/storage/672YIFFV/) |
| 9 | [Low-bit Quantization of Neural Networks for Efficient Inference](#paper-3pmkkjcp) | Yoni Choukroun et al. (2019) | [`storage/3PMKKJCP/`](file:///mnt/c/Users/victo/Zotero/storage/3PMKKJCP/) |
| 10 | [Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference](#paper-itip8srq) | Benoit Jacob et al. (2017) | [`storage/ITIP8SRQ/`](file:///mnt/c/Users/victo/Zotero/storage/ITIP8SRQ/) |
| 11 | [Quantized Neural Networks: Training Neural Networks with Low Precision Weights and Activations](#paper-t6qlwd72) | Itay Hubara et al. (2016) | [`storage/T6QLWD72/`](file:///mnt/c/Users/victo/Zotero/storage/T6QLWD72/) |
| 12 | [Sound Mixed Fixed-Point Quantization of Neural Networks](#paper-pah6sa5y) | Debasmita Lohar et al. (2023) | [`storage/PAH6SA5Y/`](file:///mnt/c/Users/victo/Zotero/storage/PAH6SA5Y/) |
| 13 | [Sound Mixed Fixed-Point Quantization of Neural Networks](#paper-ipzipifb) | Debasmita Lohar et al. (2023) | [`storage/IPZIPIFB/`](file:///mnt/c/Users/victo/Zotero/storage/IPZIPIFB/) |
| 14 | [Understanding the Impact of Precision Quantization on the Accuracy and Energy of Neural Networks](#paper-7quaz2d7) | Soheil Hashemi et al. (2016) | [`storage/7QUAZ2D7/`](file:///mnt/c/Users/victo/Zotero/storage/7QUAZ2D7/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-ak925jcj"></a>
### 1. A comprehensive review of model compression techniques in machine learning
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\AK925JCJ\`](file:///mnt/c/Users/victo/Zotero/storage/AK925JCJ/)
- **Arquivo Local:** `Dantas et al. - 2024 - A comprehensive review of model compression techniques in machine learning.pdf` (1.29 MB)
- **Autores:** Pierre Vilar Dantas, Waldir Sabino Da Silva, Lucas Carvalho Cordeiro, Celso Barbosa Carvalho
- **Ano:** 2024
- **Veículo / Publicação:** Applied Intelligence
- **DOI:** [10.1007/s10489-024-05747-w](https://doi.org/10.1007/s10489-024-05747-w)
- **URL Oficial:** [https://link.springer.com/10.1007/s10489-024-05747-w](https://link.springer.com/10.1007/s10489-024-05747-w)
- **Coleções no Zotero:** `Neural Network Equivalence Definition`

#### Abstract / Resumo Original
> This paper critically examines model compression techniques within the machine learning (ML) domain, emphasizing their role in enhancing model efﬁciency for deployment in resource-constrained environments, such as mobile devices, edge computing, and Internet of Things (IoT) systems. By systematically exploring compression techniques and lightweight design architectures, it is provided a comprehensive understanding of their operational contexts and effectiveness. The synthesis of these strategies reveals a dynamic interplay between model performance and computational demand, highlighting the balance required for optimal application. As machine learning (ML) models grow increasingly complex and data-intensive, the demand for computational resources and memory has surged accordingly. This escalation presents signiﬁcant challenges for the deployment of artiﬁcial intelligence (AI) systems in real-world applications, particularly where hardware capabilities are limited. Therefore, model compression techniques are not merely advantageous but essential for ensuring that these models can be utilized across various domains, maintaining high performance without prohibitive resource requirements. Furthermore, this review underscores the importance of model compression in sustainable artiﬁcial intelligence (AI) development. The introduction of hybrid methods, which combine multiple compression techniques, promises to deliver superior performance and efﬁciency. Additionally, the development of intelligent frameworks capable of selecting the most appropriate compression strategy based on speciﬁc application needs is crucial for advancing the ﬁeld. The practical examples and engineering applications discussed demonstrate the real-world impact of these techniques. By optimizing the balance between model complexity and computational efﬁciency, model compression ensures that the advancements in AI technology remain sustainable and widely applicable. This comprehensive review thus contributes to the academic discourse and guides innovative solutions for efﬁcient and responsible machine learning practices, paving the way for future advancements in the ﬁeld.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `AK925JCJ` e foi publicado em 2024.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-7fvchyk2"></a>
### 2. A Survey of Quantization Methods for Efficient Neural Network Inference
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\7FVCHYK2\`](file:///mnt/c/Users/victo/Zotero/storage/7FVCHYK2/)
- **Arquivo Local:** `Gholami et al. - 2021 - A Survey of Quantization Methods for Efficient Neural Network Inference.pdf` (2.13 MB)
- **Autores:** Amir Gholami, Sehoon Kim, Zhen Dong, Zhewei Yao, Michael W. Mahoney, Kurt Keutzer
- **Ano:** 2021
- **DOI:** [10.48550/arXiv.2103.13630](https://doi.org/10.48550/arXiv.2103.13630)
- **URL Oficial:** [http://arxiv.org/abs/2103.13630](http://arxiv.org/abs/2103.13630)
- **Coleções no Zotero:** `Quantization`

#### Abstract / Resumo Original
> As soon as abstract mathematical computations were adapted to computation on digital computers, the problem of efﬁcient representation, manipulation, and communication of the numerical values in those computations arose. Strongly related to the problem of numerical representation is the problem of quantization: in what manner should a set of continuous real-valued numbers be distributed over a ﬁxed discrete set of numbers to minimize the number of bits required and also to maximize the accuracy of the attendant computations? This perennial problem of quantization is particularly relevant whenever memory and/or computational resources are severely restricted, and it has come to the forefront in recent years due to the remarkable performance of Neural Network models in computer vision, natural language processing, and related areas. Moving from ﬂoating-point representations to low-precision ﬁxed integer values represented in four bits or less holds the potential to reduce the memory footprint and latency by a factor of 16x; and, in fact, reductions of 4x to 8x are often realized in practice in these applications. Thus, it is not surprising that quantization has emerged recently as an important and very active sub-area of research in the efﬁcient implementation of computations associated with Neural Networks. In this article, we survey approaches to the problem of quantizing the numerical values in deep Neural Network computations, covering the advantages/disadvantages of current methods. With this survey and its organization, we hope to have presented a useful snapshot of the current research in quantization for Neural Networks and to have given an intelligent organization to ease the evaluation of future research in this area.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `7FVCHYK2` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-mcymsh4l"></a>
### 3. Adaptive Quantization for Deep Neural Network
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\MCYMSH4L\`](file:///mnt/c/Users/victo/Zotero/storage/MCYMSH4L/)
- **Arquivo Local:** `Zhou et al. - 2018 - Adaptive Quantization for Deep Neural Network.pdf` (1.54 MB)
- **Autores:** Yiren Zhou, Seyed-Mohsen Moosavi-Dezfooli, Ngai-Man Cheung, Pascal Frossard
- **Ano:** 2018
- **Veículo / Publicação:** Proceedings of the AAAI Conference on Artificial Intelligence
- **DOI:** [10.1609/aaai.v32i1.11623](https://doi.org/10.1609/aaai.v32i1.11623)
- **URL Oficial:** [https://ojs.aaai.org/index.php/AAAI/article/view/11623](https://ojs.aaai.org/index.php/AAAI/article/view/11623)
- **Coleções no Zotero:** `Safety`

#### Abstract / Resumo Original
> In recent years Deep Neural Networks (DNNs) have been rapidly developed in various applications, together with increasingly complex architectures. The performance gain of these DNNs generally comes with high computational costs and large memory consumption, which may not be affordable for mobile platforms. Deep model quantization can be used for reducing the computation and memory costs of DNNs, and deploying complex DNNs on mobile equipment. In this work, we propose an optimization framework for deep model quantization. First, we propose a measurement to estimate the effect of parameter quantization errors in individual layers on the overall model prediction accuracy. Then, we propose an optimization process based on this measurement for ﬁnding optimal quantization bit-width for each layer. This is the ﬁrst work that theoretically analyse the relationship between parameter quantization errors of individual layers and model accuracy. Our new quantization algorithm outperforms previous quantization optimization methods, and achieves 20-40% higher compression rate compared to equal bit-width quantization at the same model prediction accuracy.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `MCYMSH4L` e foi publicado em 2018.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-3xp2g9u9"></a>
### 4. Defensive Quantization: When Efficiency Meets Robustness
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\3XP2G9U9\`](file:///mnt/c/Users/victo/Zotero/storage/3XP2G9U9/)
- **Arquivo Local:** `Lin et al. - 2019 - Defensive Quantization When Efficiency Meets Robustness.pdf` (1.10 MB)
- **Autores:** Ji Lin, Chuang Gan, Song Han
- **Ano:** 2019
- **DOI:** [10.48550/arXiv.1904.08444](https://doi.org/10.48550/arXiv.1904.08444)
- **URL Oficial:** [http://arxiv.org/abs/1904.08444](http://arxiv.org/abs/1904.08444)
- **Coleções no Zotero:** `Safety`

#### Abstract / Resumo Original
> Neural network quantization is becoming an industry standard to efﬁciently deploy deep learning models on hardware platforms, such as CPU, GPU, TPU, and FPGAs. However, we observe that the conventional quantization approaches are vulnerable to adversarial attacks. This paper aims to raise people’s awareness about the security of the quantized models, and we designed a novel quantization methodology to jointly optimize the efﬁciency and robustness of deep learning models. We ﬁrst conduct an empirical study to show that vanilla quantization suffers more from adversarial attacks. We observe that the inferior robustness comes from the error ampliﬁcation effect, where the quantization operation further enlarges the distance caused by ampliﬁed noise. Then we propose a novel Defensive Quantization (DQ) method by controlling the Lipschitz constant of the network during quantization, such that the magnitude of the adversarial noise remains non-expansive during inference. Extensive experiments on CIFAR-10 and SVHN datasets demonstrate that our new quantization method can defend neural networks against adversarial examples, and even achieves superior robustness than their fullprecision counterparts, while maintaining the same hardware efﬁciency as vanilla quantization approaches. As a by-product, DQ can also improve the accuracy of quantized models without adversarial attack.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `3XP2G9U9` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-fhlisx9e"></a>
### 5. EvoQ: Mixed Precision Quantization of DNNs via Sensitivity Guided Evolutionary Search
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\FHLISX9E\`](file:///mnt/c/Users/victo/Zotero/storage/FHLISX9E/)
- **Arquivo Local:** `Yuan et al. - 2020 - EvoQ Mixed Precision Quantization of DNNs via Sensitivity Guided Evolutionary Search.pdf` (863.9 KB)
- **Autores:** Yong Yuan, Chen Chen, Xiyuan Hu, Silong Peng
- **Ano:** 2020
- **DOI:** [10.1109/IJCNN48605.2020.9207413](https://doi.org/10.1109/IJCNN48605.2020.9207413)
- **URL Oficial:** [https://ieeexplore.ieee.org/document/9207413/](https://ieeexplore.ieee.org/document/9207413/)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Network quantization can effectively reduce computation and memory costs without modifying network structures, facilitating the deployment of deep neural networks (DNNs) on edge devices. However, most of the existing methods usually need time-consuming training or ﬁne-tuning and access to the original training dataset that may be unavailable due to privacy or security concerns. In this paper, we introduce a novel method named EvoQ that employs evolutionary search to achieve mixed precision quantization with limited data, which can optimize the resource allocation without adding computation consumption. Considering the shortage of samples and expensive search costs, we use 50 samples to measure the output difference between the quantization model and the pre-trained model for the evaluation of quantization policy, which can save the time obviously while maintaining high accuracy. To improve the search efﬁciency, we analyze the quantization sensitivity of each layer and utilize the results to optimize the mutation operation. At last, we calibrate the outputs and intermediate features of the quantization model using the selected 50 samples to improve the performance further. We implement extensive experiments on a diverse set of models, including ResNet18/50/101, SqueezeNet, ShufﬂeNetV2, and MobileNetV2 on ImageNet, as well as SSD-VGG and SSDResNet50 on PASCAL VOC. Our method can improve the performance apparently and outperforms the existing post-training quantization methods, demonstrating the effectiveness of EvoQ.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `FHLISX9E` e foi publicado em 2020.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-ttm9xyib"></a>
### 6. Integer-arithmetic-only Certified Robustness for Quantized Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\TTM9XYIB\`](file:///mnt/c/Users/victo/Zotero/storage/TTM9XYIB/)
- **Arquivo Local:** `Lin et al. - 2021 - Integer-arithmetic-only Certified Robustness for Quantized Neural Networks.pdf` (5.54 MB)
- **Autores:** Haowen Lin, Jian Lou, Li Xiong, Cyrus Shahabi
- **Ano:** 2021
- **DOI:** [10.48550/arXiv.2108.09413](https://doi.org/10.48550/arXiv.2108.09413)
- **URL Oficial:** [http://arxiv.org/abs/2108.09413](http://arxiv.org/abs/2108.09413)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Adversarial data examples have drawn signiﬁcant attention from the machine learning and security communities. A line of work on tackling adversarial examples is certiﬁed robustness via randomized smoothing that can provide a theoretical robustness guarantee. However, such a mechanism usually uses ﬂoating-point arithmetic for calculations in inference and requires large memory footprints and daunting computational costs. These defensive models cannot run efﬁciently on edge devices nor be deployed on integer-only logical units such as Turing Tensor Cores or integer-only ARM processors. To overcome these challenges, we propose an integer randomized smoothing approach with quantization to convert any classiﬁer into a new smoothed classiﬁer, which uses integer-only arithmetic for certiﬁed robustness against adversarial perturbations. We prove a tight robustness guarantee under `2-norm for the proposed approach. We show our approach can obtain a comparable accuracy and 4× ∼ 5× speedup over ﬂoating-point arithmetic certiﬁed robust methods on general-purpose CPUs and mobile devices on two distinct datasets (CIFAR-10 and Caltech101).

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `TTM9XYIB` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Fornece subsídios sobre arquitetura ARM, execução de código nativo compilado e restrições de deploy embarcado na placa Khadas VIM3 / Android Automotive.

---

<a id="paper-6cssdif6"></a>
### 7. Integer-arithmetic-only Certified Robustness for Quantized Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\6CSSDIF6\`](file:///mnt/c/Users/victo/Zotero/storage/6CSSDIF6/)
- **Arquivo Local:** `Lin et al. - 2021 - Integer-arithmetic-only Certified Robustness for Quantized Neural Networks.pdf` (1.33 MB)
- **Autores:** Haowen Lin, Jian Lou, Li Xiong, Cyrus Shahabi
- **Ano:** 2021
- **DOI:** [10.1109/ICCV48922.2021.00773](https://doi.org/10.1109/ICCV48922.2021.00773)
- **URL Oficial:** [https://ieeexplore.ieee.org/document/9710138/](https://ieeexplore.ieee.org/document/9710138/)
- **Coleções no Zotero:** `Safety`

#### Abstract / Resumo Original
> Adversarial data examples have drawn significant attention from the machine learning and security communities. A line of work on tackling adversarial examples is certified robustness via randomized smoothing that can provide a theoretical robustness guarantee. However, such a mechanism usually uses floating-point arithmetic for calculations in inference and requires large memory footprints and daunting computational costs. These defensive models cannot run efficiently on edge devices nor be deployed on integer-only logical units such as Turing Tensor Cores or integer-only ARM processors. To overcome these challenges, we propose an integer randomized smoothing approach with quantization to convert any classifier into a new smoothed classifier, which uses integer-only arithmetic for certified robustness against adversarial perturbations. We prove a tight robustness guarantee under ℓ2-norm for the proposed approach. We show our approach can obtain a comparable accuracy and 4× ∼ 5× speedup over floating-point arithmetic certified robust methods on general-purpose CPUs and mobile devices on two distinct datasets (CIFAR-10 and Caltech101).

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `6CSSDIF6` e foi publicado em 2021.
- **Conexão com o PreQ-BMC:** Fornece subsídios sobre arquitetura ARM, execução de código nativo compilado e restrições de deploy embarcado na placa Khadas VIM3 / Android Automotive.

---

<a id="paper-672yiffv"></a>
### 8. Low-bit Quantization of Neural Networks for Efficient Inference
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\672YIFFV\`](file:///mnt/c/Users/victo/Zotero/storage/672YIFFV/)
- **Arquivo Local:** `Choukroun et al. - 2019 - Low-bit Quantization of Neural Networks for Efficient Inference.pdf` (1.62 MB)
- **Autores:** Yoni Choukroun, Eli Kravchik, Fan Yang, Pavel Kisilev
- **Ano:** 2019
- **URL Oficial:** [http://arxiv.org/abs/1902.06822](http://arxiv.org/abs/1902.06822)
- **Coleções no Zotero:** `QNN Quantization`

#### Abstract / Resumo Original
> Recent machine learning methods use increasingly large deep neural networks to achieve state of the art results in various tasks. The gains in performance come at the cost of a substantial increase in computation and storage requirements. This makes real-time implementations on limited resources hardware a challenging task. One popular approach to address this challenge is to perform lowbit precision computations via neural network quantization. However, aggressive quantization generally entails a severe penalty in terms of accuracy, and often requires retraining of the network, or resorting to higher bit precision quantization. In this paper, we formalize the linear quantization task as a Minimum Mean Squared Error (MMSE) problem for both weights and activations, allowing low-bit precision inference without the need for full network retraining. The main contributions of our approach are the optimizations of the constrained MSE problem at each layer of the network, the hardware aware partitioning of the network parameters, and the use of multiple low precision quantized tensors for poorly approximated layers. The proposed approach allows 4 bits integer (INT4) quantization for deployment of pretrained models on limited hardware resources. Multiple experiments on various network architectures show that the suggested method yields state of the art results with minimal loss of tasks accuracy.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `672YIFFV` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-3pmkkjcp"></a>
### 9. Low-bit Quantization of Neural Networks for Efficient Inference
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\3PMKKJCP\`](file:///mnt/c/Users/victo/Zotero/storage/3PMKKJCP/)
- **Arquivo Local:** `Choukroun et al. - 2019 - Low-bit Quantization of Neural Networks for Efficient Inference.pdf` (1.62 MB)
- **Autores:** Yoni Choukroun, Eli Kravchik, Fan Yang, Pavel Kisilev
- **Ano:** 2019
- **DOI:** [10.48550/arXiv.1902.06822](https://doi.org/10.48550/arXiv.1902.06822)
- **URL Oficial:** [http://arxiv.org/abs/1902.06822](http://arxiv.org/abs/1902.06822)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Recent machine learning methods use increasingly large deep neural networks to achieve state of the art results in various tasks. The gains in performance come at the cost of a substantial increase in computation and storage requirements. This makes real-time implementations on limited resources hardware a challenging task. One popular approach to address this challenge is to perform lowbit precision computations via neural network quantization. However, aggressive quantization generally entails a severe penalty in terms of accuracy, and often requires retraining of the network, or resorting to higher bit precision quantization. In this paper, we formalize the linear quantization task as a Minimum Mean Squared Error (MMSE) problem for both weights and activations, allowing low-bit precision inference without the need for full network retraining. The main contributions of our approach are the optimizations of the constrained MSE problem at each layer of the network, the hardware aware partitioning of the network parameters, and the use of multiple low precision quantized tensors for poorly approximated layers. The proposed approach allows 4 bits integer (INT4) quantization for deployment of pretrained models on limited hardware resources. Multiple experiments on various network architectures show that the suggested method yields state of the art results with minimal loss of tasks accuracy.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `3PMKKJCP` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-itip8srq"></a>
### 10. Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\ITIP8SRQ\`](file:///mnt/c/Users/victo/Zotero/storage/ITIP8SRQ/)
- **Arquivo Local:** `Jacob et al. - 2017 - Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference.pdf` (258.7 KB)
- **Autores:** Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang, Andrew Howard, Hartwig Adam, Dmitry Kalenichenko
- **Ano:** 2017
- **DOI:** [10.48550/arXiv.1712.05877](https://doi.org/10.48550/arXiv.1712.05877)
- **URL Oficial:** [http://arxiv.org/abs/1712.05877](http://arxiv.org/abs/1712.05877)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> The rising popularity of intelligent mobile devices and the daunting computational cost of deep learning-based models call for efﬁcient and accurate on-device inference schemes. We propose a quantization scheme that allows inference to be carried out using integer-only arithmetic, which can be implemented more efﬁciently than ﬂoating point inference on commonly available integer-only hardware. We also co-design a training procedure to preserve end-to-end model accuracy post quantization. As a result, the proposed quantization scheme improves the tradeoff between accuracy and on-device latency. The improvements are signiﬁcant even on MobileNets, a model family known for run-time efﬁciency, and are demonstrated in ImageNet classiﬁcation and COCO detection on popular CPUs.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `ITIP8SRQ` e foi publicado em 2017.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-t6qlwd72"></a>
### 11. Quantized Neural Networks: Training Neural Networks with Low Precision Weights and Activations
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\T6QLWD72\`](file:///mnt/c/Users/victo/Zotero/storage/T6QLWD72/)
- **Arquivo Local:** `Hubara et al. - 2016 - Quantized Neural Networks Training Neural Networks with Low Precision Weights and Activations.pdf` (501.6 KB)
- **Autores:** Itay Hubara, Matthieu Courbariaux, Daniel Soudry, Ran El-Yaniv, Yoshua Bengio
- **Ano:** 2016
- **DOI:** [10.48550/arXiv.1609.07061](https://doi.org/10.48550/arXiv.1609.07061)
- **URL Oficial:** [http://arxiv.org/abs/1609.07061](http://arxiv.org/abs/1609.07061)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> We introduce a method to train Quantized Neural Networks (QNNs) — neural networks with extremely low precision (e.g., 1-bit) weights and activations, at run-time. At traintime the quantized weights and activations are used for computing the parameter gradients. During the forward pass, QNNs drastically reduce memory size and accesses, and replace most arithmetic operations with bit-wise operations. As a result, power consumption is expected to be drastically reduced. We trained QNNs over the MNIST, CIFAR-10, SVHN and ImageNet datasets. The resulting QNNs achieve prediction accuracy comparable to their 32-bit counterparts. For example, our quantized version of AlexNet with 1-bit weights and 2-bit activations achieves 51% top-1 accuracy. Moreover, we quantize the parameter gradients to 6-bits as well which enables gradients computation using only bit-wise operation. Quantized recurrent neural networks were tested over the Penn Treebank dataset, and achieved comparable accuracy as their 32-bit counterparts using only 4-bits. Last but not least, we programmed a binary matrix multiplication GPU kernel with which it is possible to run our MNIST QNN 7 times faster than with an unoptimized GPU kernel, without suﬀering any loss in classiﬁcation accuracy. The QNN code is available online.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `T6QLWD72` e foi publicado em 2016.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-pah6sa5y"></a>
### 12. Sound Mixed Fixed-Point Quantization of Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\PAH6SA5Y\`](file:///mnt/c/Users/victo/Zotero/storage/PAH6SA5Y/)
- **Arquivo Local:** `Lohar et al. - 2023 - Sound Mixed Fixed-Point Quantization of Neural Networks.pdf` (607.1 KB)
- **Autores:** Debasmita Lohar, Clothilde Jeangoudoux, Anastasia Volkova, Eva Darulova
- **Ano:** 2023
- **Veículo / Publicação:** ACM Transactions on Embedded Computing Systems
- **DOI:** [10.1145/3609118](https://doi.org/10.1145/3609118)
- **URL Oficial:** [https://dl.acm.org/doi/10.1145/3609118](https://dl.acm.org/doi/10.1145/3609118)

#### Abstract / Resumo Original
> Neural networks are increasingly being used as components in safety-critical applications, for instance, as controllers in embedded systems. Their formal safety verification has made significant progress but typically considers only idealized real-valued networks. For practical applications, such neural networks have to be quantized, i.e., implemented in finite-precision arithmetic, which inevitably introduces roundoff errors. Choosing a suitable precision that is both guaranteed to satisfy a roundoff error bound to ensure safety and that is as small as possible to not waste resources is highly nontrivial to do manually. This task is especially challenging when quantizing a neural network in fixed-point arithmetic, where one can choose among a large number of precisions and has to ensure overflow-freedom explicitly.
            This paper presents the first sound and fully automated mixed-precision quantization approach that specifically targets deep feed-forward neural networks. Our quantization is based on mixed-integer linear programming (MILP) and leverages the unique structure of neural networks and effective over-approximations to make MILP optimization feasible. Our approach efficiently optimizes the number of bits needed to implement a network while guaranteeing a provided error bound. Our evaluation on existing embedded neural controller benchmarks shows that our optimization translates into precision assignments that mostly use fewer machine cycles when compiled to an FPGA with a commercial HLS compiler than code generated by (sound) state-of-the-art. Furthermore, our approach handles significantly more benchmarks substantially faster, especially for larger networks.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Aborda a verificação formal de propriedades de segurança e robustez local em redes neurais após a quantização para representações de baixa precisão (ponto fixo, inteiros ou binarização).
- **Metodologia e Abordagem:** Modela as ativações não-lineares (como ReLU) e restrições de quantização via Programação Linear Inteira Mista (MILP/ILP), resolvendo problemas de otimização exata via solvers como Gurobi ou CBC.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `PAH6SA5Y` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-ipzipifb"></a>
### 13. Sound Mixed Fixed-Point Quantization of Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\IPZIPIFB\`](file:///mnt/c/Users/victo/Zotero/storage/IPZIPIFB/)
- **Arquivo Local:** `Lohar et al. - 2023 - Sound Mixed Fixed-Point Quantization of Neural Networks.pdf` (607.1 KB)
- **Autores:** Debasmita Lohar, Clothilde Jeangoudoux, Anastasia Volkova, Eva Darulova
- **Ano:** 2023
- **Veículo / Publicação:** ACM Transactions on Embedded Computing Systems
- **DOI:** [10.1145/3609118](https://doi.org/10.1145/3609118)
- **URL Oficial:** [https://dl.acm.org/doi/10.1145/3609118](https://dl.acm.org/doi/10.1145/3609118)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Neural networks are increasingly being used as components in safety-critical applications, for instance, as controllers in embedded systems. Their formal safety verification has made significant progress but typically considers only idealized real-valued networks. For practical applications, such neural networks have to be quantized, i.e., implemented in finite-precision arithmetic, which inevitably introduces roundoff errors. Choosing a suitable precision that is both guaranteed to satisfy a roundoff error bound to ensure safety and that is as small as possible to not waste resources is highly nontrivial to do manually. This task is especially challenging when quantizing a neural network in fixed-point arithmetic, where one can choose among a large number of precisions and has to ensure overflow-freedom explicitly.
            This paper presents the first sound and fully automated mixed-precision quantization approach that specifically targets deep feed-forward neural networks. Our quantization is based on mixed-integer linear programming (MILP) and leverages the unique structure of neural networks and effective over-approximations to make MILP optimization feasible. Our approach efficiently optimizes the number of bits needed to implement a network while guaranteeing a provided error bound. Our evaluation on existing embedded neural controller benchmarks shows that our optimization translates into precision assignments that mostly use fewer machine cycles when compiled to an FPGA with a commercial HLS compiler than code generated by (sound) state-of-the-art. Furthermore, our approach handles significantly more benchmarks substantially faster, especially for larger networks.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Aborda a verificação formal de propriedades de segurança e robustez local em redes neurais após a quantização para representações de baixa precisão (ponto fixo, inteiros ou binarização).
- **Metodologia e Abordagem:** Modela as ativações não-lineares (como ReLU) e restrições de quantização via Programação Linear Inteira Mista (MILP/ILP), resolvendo problemas de otimização exata via solvers como Gurobi ou CBC.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `IPZIPIFB` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-7quaz2d7"></a>
### 14. Understanding the Impact of Precision Quantization on the Accuracy and Energy of Neural Networks
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\7QUAZ2D7\`](file:///mnt/c/Users/victo/Zotero/storage/7QUAZ2D7/)
- **Arquivo Local:** `Hashemi et al. - 2016 - Understanding the Impact of Precision Quantization on the Accuracy and Energy of Neural Networks.pdf` (1.26 MB)
- **Autores:** Soheil Hashemi, Nicholas Anthony, Hokchhay Tann, R. Iris Bahar, Sherief Reda
- **Ano:** 2016
- **DOI:** [10.48550/arXiv.1612.03940](https://doi.org/10.48550/arXiv.1612.03940)
- **URL Oficial:** [http://arxiv.org/abs/1612.03940](http://arxiv.org/abs/1612.03940)
- **Coleções no Zotero:** `Reference Papers Research`

#### Abstract / Resumo Original
> Deep neural networks are gaining in popularity as they are used to generate state-of-the-art results for a variety of computer vision and machine learning applications. At the same time, these networks have grown in depth and complexity in order to solve harder problems. Given the limitations in power budgets dedicated to these networks, the importance of low-power, low-memory solutions has been stressed in recent years. While a large number of dedicated hardware using different precisions has recently been proposed, there exists no comprehensive study of different bit precisions and arithmetic in both inputs and network parameters. In this work, we address this issue and perform a study of different bit-precisions in neural networks (from ﬂoating-point to ﬁxed-point, powers of two, and binary). In our evaluation, we consider and analyze the effect of precision scaling on both network accuracy and hardware metrics including memory footprint, power and energy consumption, and design area. We also investigate training-time methodologies to compensate for the reduction in accuracy due to limited bit precision and demonstrate that in most cases, precision scaling can deliver signiﬁcant beneﬁts in design metrics at the cost of very modest decreases in network accuracy. In addition, we propose that a small portion of the beneﬁts achieved when using lower precisions can be forfeited to increase the network size and therefore the accuracy. We evaluate our experiments, using three well-recognized networks and datasets to show its generality. We investigate the trade-offs and highlight the beneﬁts of using lower precisions in terms of energy and memory footprint.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `7QUAZ2D7` e foi publicado em 2016.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---
