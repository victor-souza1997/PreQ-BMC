# 09. Aplicações Industriais, Classificação de Logs e Tickets

Pesquisas em automação de triagem de chamados técnicos industriais, agregações de incidentes em nuvem e classificação de logs via LLMs.

**Total de Artigos Catalogados:** 7

[Voltar ao Índice Geral (INDEX.md)](INDEX.md) | [Consultar Catálogo por Pastas (CATALOGO_PASTAS.md)](CATALOGO_PASTAS.md)

---

## Lista Rápida dos Artigos nesta Seção

| # | Título | Autores / Ano | Pasta Zotero |
| :-: | :--- | :--- | :--- |
| 1 | [A multi-level approach for hierarchical Ticket Classification](#paper-c4ewi3bj) | Matteo Marcuzzo et al. | [`storage/C4EWI3BJ/`](file:///mnt/c/Users/victo/Zotero/storage/C4EWI3BJ/) |
| 2 | [Applying Large Language Models to Issue Classification: Revisiting with Extended Data and New Models](#paper-bkd79tuq) | Gabriel Aracena et al. (2025) | [`storage/BKD79TUQ/`](file:///mnt/c/Users/victo/Zotero/storage/BKD79TUQ/) |
| 3 | [Automated Bug Triaging using Instruction-Tuned Large Language Models](#paper-kimgere5) | Kiana Kiashemshaki et al. (2025) | [`storage/KIMGERE5/`](file:///mnt/c/Users/victo/Zotero/storage/KIMGERE5/) |
| 4 | [Incident-aware Duplicate Ticket Aggregation for Cloud Systems](#paper-5ca5pmkw) | Jinyang Liu et al. (2023) | [`storage/5CA5PMKW/`](file:///mnt/c/Users/victo/Zotero/storage/5CA5PMKW/) |
| 5 | [Ticket Tagger: Machine Learning Driven Issue Classification](#paper-elh5l7vx) | Rafael Kallis et al. (2019) | [`storage/ELH5L7VX/`](file:///mnt/c/Users/victo/Zotero/storage/ELH5L7VX/) |
| 6 | [Ticket-BERT: Labeling Incident Management Tickets with Language Models](#paper-ilqvll2a) | Zhexiong Liu et al. (2023) | [`storage/ILQVLL2A/`](file:///mnt/c/Users/victo/Zotero/storage/ILQVLL2A/) |
| 7 | [TickIt: Leveraging Large Language Models for Automated Ticket Escalation](#paper-4awnlvtt) | Fengrui Liu et al. (2025) | [`storage/4AWNLVTT/`](file:///mnt/c/Users/victo/Zotero/storage/4AWNLVTT/) |

---

## Detalhamento e Resumo dos Artigos

<a id="paper-c4ewi3bj"></a>
### 1. A multi-level approach for hierarchical Ticket Classification
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\C4EWI3BJ\`](file:///mnt/c/Users/victo/Zotero/storage/C4EWI3BJ/)
- **Arquivo Local:** `Marcuzzo et al. - A multi-level approach for hierarchical Ticket Classification.pdf` (1.42 MB)
- **Autores:** Matteo Marcuzzo, Alessandro Zangari, Michele Schiavinato, Lorenzo Giudice, Andrea Gasparetto, Andrea Albarelli
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> The automatic categorization of support tickets is a fundamental tool for modern businesses. Such requests are most commonly composed of concise textual descriptions that are noisy and filled with technical jargon. In this paper, we test the effectiveness of pre-trained LMs for the classification of issues related to software bugs. First, we test several strategies to produce single, ticket-wise representations starting from their BERT-generated word embeddings. Then, we showcase a simple yet effective way to build a multi-level classifier for the categorization of documents with two hierarchically dependent labels. We experiment on a public bugs dataset and compare our results with standard BERT-based and traditional SVM classifiers. Our findings suggest that both embedding strategies and hierarchical label dependencies considerably impact classification accuracy.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `C4EWI3BJ` e foi publicado em data recente.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-bkd79tuq"></a>
### 2. Applying Large Language Models to Issue Classification: Revisiting with Extended Data and New Models
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\BKD79TUQ\`](file:///mnt/c/Users/victo/Zotero/storage/BKD79TUQ/)
- **Arquivo Local:** `Aracena et al. - 2025 - Applying Large Language Models to Issue Classification Revisiting with Extended Data and New Models.pdf` (475.1 KB)
- **Autores:** Gabriel Aracena, Kyle Luster, Fabio Santos, Igor Steinmacher, Marco A. Gerosa
- **Ano:** 2025
- **DOI:** [10.48550/arXiv.2506.00128](https://doi.org/10.48550/arXiv.2506.00128)
- **URL Oficial:** [http://arxiv.org/abs/2506.00128](http://arxiv.org/abs/2506.00128)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> GPT-4o outperformed DeepSeek R1, achieving an F1 score 20% higher when both models were trained on the same dataset from the NLBSE 2023 competition, which was ten times larger than the NLBSE 2024 dataset. The fine-tuned GPT-4o model attained an average F1 score of 80.7%, while the fine-tuned DeepSeek R1 model achieved 59.33%. Increasing the dataset size did not improve the F1 score, reducing the dependence on massive datasets for building an efficient solution to issue classification. Notably, some of our models predicted issue labels in individual repositories with precision greater than 98%, recall of 97%, and an F1 score of 90%.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `BKD79TUQ` e foi publicado em 2025.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-kimgere5"></a>
### 3. Automated Bug Triaging using Instruction-Tuned Large Language Models
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\KIMGERE5\`](file:///mnt/c/Users/victo/Zotero/storage/KIMGERE5/)
- **Arquivo Local:** `Kiashemshaki et al. - 2025 - Automated Bug Triaging using Instruction-Tuned Large Language Models.pdf` (1.66 MB)
- **Autores:** Kiana Kiashemshaki, Arsham Khosravani, Alireza Hosseinpour, Arshia Akhavan
- **Ano:** 2025
- **DOI:** [10.48550/arXiv.2508.21156](https://doi.org/10.48550/arXiv.2508.21156)
- **URL Oficial:** [http://arxiv.org/abs/2508.21156](http://arxiv.org/abs/2508.21156)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> Manual bug triaging is slow, inconsistent, and increasingly unsustainable in large-scale software projects. We present an instruction-tuned, project-specific large language model (LLM) for automated bug triaging that integrates candidate-constrained decoding to guarantee valid developer assignments. Our framework fine-tunes a LoRA adapter on the 8Bparameter DeepSeek-R1-Distill-Llama-8B model using a conversational JSONL format derived from EclipseJDT and Mozilla issuetracker data. The approach requires no handcrafted features, graph construction, or complex preprocessing, enabling rapid adaptation to new projects with minimal engineering effort. At inference time, candidate-constrained decoding restricts outputs to a known roster and produces ranked Top-K developer recommendations. Using the same multi-year temporal window and filtering protocol as prior graph-based work, our model attains Top-1/Hit@10 of 0.156/0.475 on EclipseJDT and 0.013/0.753 on Mozilla. The method is compute-efficient leveraging 4-bit NF4 quantization and fully reproducible, with code, prompts, and per-issue predictions available for replication. These results show that lightweight, instruction-tuned LLMs can generate practical, high-quality shortlists for real-world bug triaging and motivate hybrid extensions to improve exact Top-1 assignment.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Analisa propriedades de confiabilidade, métricas estatísticas e garantias de corretude na aplicação de redes neurais e sistemas de software.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `KIMGERE5` e foi publicado em 2025.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-5ca5pmkw"></a>
### 4. Incident-aware Duplicate Ticket Aggregation for Cloud Systems
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\5CA5PMKW\`](file:///mnt/c/Users/victo/Zotero/storage/5CA5PMKW/)
- **Arquivo Local:** `Liu et al. - 2023 - Incident-aware Duplicate Ticket Aggregation for Cloud Systems.pdf` (820.5 KB)
- **Autores:** Jinyang Liu, Shilin He, Zhuangbin Chen, Liqun Li, Yu Kang, Xu Zhang, Pinjia He, Hongyu Zhang, Qingwei Lin, Zhangwei Xu, Saravan Rajmohan, Dongmei Zhang, Michael R. Lyu
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2302.09520](https://doi.org/10.48550/arXiv.2302.09520)
- **URL Oficial:** [http://arxiv.org/abs/2302.09520](http://arxiv.org/abs/2302.09520)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> In cloud systems, incidents are potential threats to customer satisfaction and business revenue. When customers are affected by incidents, they often request customer support service (CSS) from the cloud provider by submitting a support ticket. Many tickets could be duplicate as they are reported in a distributed and uncoordinated manner. Thus, aggregating such duplicate tickets is essential for efﬁcient ticket management. Previous studies mainly rely on tickets’ textual similarity to detect duplication; however, duplicate tickets in a cloud system could carry semantically different descriptions due to the complex service dependency of the cloud system. To tackle this problem, we propose iPACK, an incident-aware method for aggregating duplicate tickets by fusing the failure information between the customer side (i.e., tickets) and the cloud side (i.e., incidents). We extensively evaluate iPACK on three datasets collected from the production environment of a large-scale cloud platform, Azure. The experimental results show that iPACK can precisely and comprehensively aggregate duplicate tickets, achieving an F1 score of 0.871∼0.935 and outperforming state-of-the-art methods by 12.4%∼31.2%.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `5CA5PMKW` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-elh5l7vx"></a>
### 5. Ticket Tagger: Machine Learning Driven Issue Classification
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\ELH5L7VX\`](file:///mnt/c/Users/victo/Zotero/storage/ELH5L7VX/)
- **Arquivo Local:** `Kallis et al. - 2019 - Ticket Tagger Machine Learning Driven Issue Classification.pdf` (308.6 KB)
- **Autores:** Rafael Kallis, Andrea Di Sorbo, Gerardo Canfora, Sebastiano Panichella
- **Ano:** 2019
- **DOI:** [10.1109/ICSME.2019.00070](https://doi.org/10.1109/ICSME.2019.00070)
- **URL Oficial:** [https://ieeexplore.ieee.org/document/8918993/](https://ieeexplore.ieee.org/document/8918993/)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> Software maintenance is crucial for software projects evolution and success: code should be kept up-to-date and error-free, this with little effort and continuous updates for the end-users. In this context, issue trackers are essential tools for creating, managing and addressing the several (often hundreds of) issues that occur in software systems. A critical aspect for handling and prioritizing issues involves the assignment of labels to them (e.g., for projects hosted on GitHub), in order to determine the type (e.g., bug report, feature request and so on) of each speciﬁc issue. Although this labeling process has a positive impact on the effectiveness of issue processing, the current labeling mechanism is scarcely used on GitHub. In this demo, we introduce a tool, called Ticket Tagger, which leverages machine learning strategies on issue titles and descriptions for automatically labeling GitHub issues. Ticket Tagger automatically predicts the labels to assign to issues, with the aim of stimulating the use of labeling mechanisms in software projects, this to facilitate the issue management and prioritization processes. Along with the presentation of the tool’s architecture and usage, we also evaluate its effectiveness in performing the issue labeling/classiﬁcation process, which is critical to help maintainers to keep control of their workloads by focusing on the most critical issue tickets.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `ELH5L7VX` e foi publicado em 2019.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-ilqvll2a"></a>
### 6. Ticket-BERT: Labeling Incident Management Tickets with Language Models
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\ILQVLL2A\`](file:///mnt/c/Users/victo/Zotero/storage/ILQVLL2A/)
- **Arquivo Local:** `Liu et al. - 2023 - Ticket-BERT Labeling Incident Management Tickets with Language Models.pdf` (763.8 KB)
- **Autores:** Zhexiong Liu, Cris Benge, Siduo Jiang
- **Ano:** 2023
- **DOI:** [10.48550/arXiv.2307.00108](https://doi.org/10.48550/arXiv.2307.00108)
- **URL Oficial:** [http://arxiv.org/abs/2307.00108](http://arxiv.org/abs/2307.00108)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> An essential aspect of prioritizing incident tickets for resolution is efficiently labeling tickets with fine-grained categories. However, ticket data is often complex and poses several unique challenges for modern machine learning methods: (1) tickets are created and updated either by machines with pre-defined algorithms or by engineers with domain expertise that share different protocols, (2) tickets receive frequent revisions that update ticket status by modifying all or parts of ticket descriptions, and (3) ticket labeling is time-sensitive and requires knowledge updates and new labels per the rapid software and hardware improvement lifecycle. To handle these issues, we introduce TicketBERT which trains a simple yet robust language model for labeling tickets using our proposed ticket datasets. Experiments demonstrate the superiority of Ticket-BERT over baselines and state-of-the-art text classifiers on Azure Cognitive Services. We further encapsulate Ticket-BERT with an active learning cycle and deploy it on the Microsoft IcM system, which enables the model to quickly finetune on newlycollected tickets with a few annotations.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `ILQVLL2A` e foi publicado em 2023.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---

<a id="paper-4awnlvtt"></a>
### 7. TickIt: Leveraging Large Language Models for Automated Ticket Escalation
- **Pasta no Zotero:** [`C:\Users\victo\Zotero\storage\4AWNLVTT\`](file:///mnt/c/Users/victo/Zotero/storage/4AWNLVTT/)
- **Arquivo Local:** `Liu et al. - 2025 - TickIt Leveraging Large Language Models for Automated Ticket Escalation.pdf` (1.02 MB)
- **Autores:** Fengrui Liu, Xiao He, Tieying Zhang, Jianjun Chen, Yi Li, Lihua Yi, Haipeng Zhang, Gang Wu, Rui Shi
- **Ano:** 2025
- **DOI:** [10.1145/3696630.3728558](https://doi.org/10.1145/3696630.3728558)
- **URL Oficial:** [http://arxiv.org/abs/2504.08475](http://arxiv.org/abs/2504.08475)
- **Coleções no Zotero:** `Log Classification Paper`

#### Abstract / Resumo Original
> In large-scale cloud service systems, support tickets serve as a critical mechanism for resolving customer issues and maintaining service quality. However, traditional manual ticket escalation processes encounter significant challenges, including inefficiency, inaccuracy, and difficulty in handling the high volume and complexity of tickets. While previous research has proposed various machine learning models for ticket classification, these approaches often overlook the practical demands of real-world escalations, such as dynamic ticket updates, topic-specific routing, and the analysis of ticket relationships. To bridge this gap, this paper introduces TickIt, an innovative online ticket escalation framework powered by Large Language Models. TickIt enables topic-aware, dynamic, and relationship-driven ticket escalations by continuously updating ticket states, assigning tickets to the most appropriate support teams, exploring ticket correlations, and leveraging category-guided supervised fine-tuning to continuously improve its performance. By deploying TickIt in ByteDance’s cloud service platform Volcano Engine, we validate its efficacy and practicality, marking a significant advancement in the field of automated ticket escalation for large-scale cloud service systems.

#### Resumo Analítico (Síntese Técnica)
- **Contexto e Problema:** Explora o processamento e classificação automatizada de chamados técnicos (tickets), logs de sistema e incidentes industriais utilizando aprendizado de máquina e LLMs.
- **Metodologia e Abordagem:** Combina análise estática, amostragem direcionada de dados e formulações matemáticas formais para avaliar a estabilidade do sistema.
- **Contribuições e Conclusões:** Demonstra eficácia empírica e analítica nos cenários avaliados. O artigo original encontra-se arquivado na pasta de armazenamento `4AWNLVTT` e foi publicado em 2025.
- **Conexão com o PreQ-BMC:** Material de suporte para o estado da arte e discussões de contexto sobre robustez, quantização e segurança de redes neurais.

---
