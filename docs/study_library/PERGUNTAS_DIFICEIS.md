# Perguntas Difíceis e Respostas Técnicas — PreQ-BMC (LADC 2026 & SBESC SSV 2026)

Este documento reúne mais de 20 perguntas rigorosas de bancas examinadoras, revisores e especialistas em métodos formais e sistemas embarcados, acompanhadas de respostas técnicas diretas, fundamentadas nas provas matemáticas e nos experimentos reais dos artigos **LADC 2026** e **SBESC SSV 2026**.

---

## Parte I: LADC 2026 — Síntese por Pré-Imagens, Contratos e Verificação por Blocos

### 1. Qual é a propriedade formal exata que o PreQ-BMC verifica no LADC 2026? O que compõe a Trusted Computing Base (TCB)?
* **Resposta:** O PreQ-BMC verifica que, para todo vetor de entrada inteiro pertencente a uma caixa quantizada de admissibilidade $A_{in}^{[1]} = q(B_\epsilon(x))$, a execução do código ANSI C com aritmética de ponto fixo (incluindo multiplicação inteira com acumulador de 128 bits, divisão por potência de dois com arredondamento *half-away-from-zero*, adição de bias e saturação por clamp assinado) produz uma classificação invariante, ou seja, $\arg\max_k y_k = c_{\text{true}}$.
* **A TCB (Trusted Computing Base) inclui:**
  1. O software model checker **ESBMC** (frontend Clang, transformação SSA e codificação de bit-vectors).
  2. O solver SMT backend subjacente (Z3, Boolector ou Bitwuzla).
  3. O gerador de código C do PreQ-BMC e os templates de harness em C.
  4. O script Python de coordenação que valida e conecta os contratos de camadas.
  * O DeepPoly e o solver MILP (CBC) **NÃO** fazem parte da TCB de certificação, pois atuam como heurísticas de busca de formatos; a prova final recai estritamente sobre as asserções verificadas pelo ESBMC no código C.

---

### 2. Qual é a diferença entre o domínio codificado ($A_{in}$), a cobertura da entrada real ($B_\epsilon(x)$) e a prova de transferência completa (*deployed transfer*)?
* **Resposta:**
  * **Domínio Codificado ($A_{in}$):** É o conjunto discreto de inteiros obtido pela quantização direta dos limites da bola contínua de perturbação $B_\epsilon(x) = [x - \epsilon, x + \epsilon]$. No LADC, $A_{in} = \left[\text{floor}((x - \epsilon) \cdot 2^F), \text{ceil}((x + \epsilon) \cdot 2^F)\right]$. O ESBMC quantifica universalmente $\forall v \in A_{in}$ sobre inteiros.
  * **Cobertura da Entrada Real:** Em um sistema embarcado real, o sensor/câmera produz números reais (ou float32) que passam por um codificador em C. Para que a prova no domínio codificado transfira com som de certeza (*soundness*) para o domínio real, é necessário provar que a função de codificação $E: \mathbb{R}^n \to \mathbb{Z}^n$ garante que $E(B_\epsilon(x)) \subseteq A_{in}$.
  * **A lacuna de arredondamento:** Se os limites de ponto flutuante forem calculados com arredondamento IEEE-754 ao mais próximo (*round-to-nearest*), pode haver perda de cobertura nas bordas da perturbação. O LADC 2026 declara honestamente que suas 26 provas certificam o domínio codificado de inteiros, e que a transferência para entradas reais exige validação adicional da cobertura de codificação.

---

### 3. O que significa exatamente a métrica "26/26" no LADC 2026?
* **Resposta:** Significa que, em **26 regiões avaliadas no domínio codificado de inteiros** (10 em rede sintética Toy, 3 em Fashion-MNIST e 13 em MNIST), **todos os contratos de camada e asserções de robustez local foram formalmente verificados pelo ESBMC** (`VERIFIED` em todas as consultas por blocos), sem nenhuma refutação (`FAILED`) ou inconclusão (`TIMEOUT` / `UNKNOWN`). Não significa que 26 imagens do mundo real foram certificadas com transferência analógica contínua, mas sim que 26 regiões inteiras discretas foram matematicamente provadas no código C.

---

### 4. Qual é a proveniência exata do resultado separado de "1/10" de *deployed transfer* citado na literatura do projeto? É um subconjunto dos 26?
* **Resposta:**
  * **Proveniência:** O resultado 1/10 provém de uma **campanha preliminar histórica**, realizada em uma revisão anterior do pipeline, focada na amostra 3 do MNIST (redes MNIST 10 e MNIST 10x10, com cinco raios de perturbação cada: $\epsilon \in \{0.05, 0.10, 0.15, 0.20, 0.25\}$).
  * Nessa campanha anterior sob o critério estrito de transferência *deployed* com endpoints float32, **1 região foi certificada** (MNIST 10 em $\epsilon = 0.25$) e **9 foram inconclusivas** (4 por margem inconclusiva no MNIST 10 e 5 por contratos de camada no MNIST 10x10), sem nenhum contraexemplo (`FAILED`).
  * **Não é um subconjunto pareado:** As 26 regiões da campanha final cobrem essas mesmas geometrias, mas utilizam a revisão consolidada do pipeline focada no domínio codificado. Portanto, 1/10 e 26/26 não são um resultado pareado de causa e efeito, e o 1/10 é mantido nos registros como evidência histórica transparente de limitações de versões anteriores.

---

### 5. Qual é o teorema de *soundness* da composição de contratos *assume-guarantee* entre camadas no LADC?
* **Resposta:** Sejam $L_1, L_2, \dots, L_k$ as camadas da rede neural quantizada. Cada camada $L_i$ possui um contrato verificado pelo ESBMC:
  $$\forall x \in A_{in}^{[i]}, \quad \text{layer}_i(x) \in A_{out}^{[i]}$$
  O passo de composição do PreQ-BMC verifica formalmente que o contrato de saída da camada anterior está estritamente contido no contrato de entrada admissível da camada seguinte:
  $$A_{out}^{[i]} \subseteq A_{in}^{[i+1]} \quad (\forall i \in \{1, \dots, k-1\})$$
  E, para a camada final, que todo elemento do contrato de saída satisfaz a margem de classificação correta:
  $$\forall y \in A_{out}^{[k]}, \quad y_{c_{\text{true}}} > \max_{j \neq c_{\text{true}}} y_j$$
  Por indução matemática sobre as camadas, se cada contrato local é verdadeiro e cada inclusão é verificada, qualquer execução iniciada em $A_{in}^{[1]}$ necessariamente satisfaz a propriedade global na saída.

---

### 6. Por que a verificação por blocos (*block-wise BMC*) é *sound* e quando ela é aplicável?
* **Resposta:** Em uma camada densa $y = \text{ReLU}(W x + b)$, cada neurônio de saída $y_j$ é calculado de forma puramente independente em função do vetor de entrada completo $x$:
  $$y_j = \text{clamp}\left(\left\lfloor \frac{\sum_{i} W_{ji} x_i}{2^F} \right\rceil + b_j\right)$$
  Como não há dependência de dados entre os neurônios de saída da mesma camada durante o cálculo linear, particionar a camada em blocos disjuntos de neurônios de saída (e.g. blocos de tamanho $\beta \ge 1$) e verificar cada bloco separadamente com as mesmas premissas de entrada $A_{in}$ é **estritamente equivalente e comutativo** à verificação conjunta, sem nenhuma perda de exatidão ou *soundness*. A conjunção das garantias dos blocos forma exatamente o hiper-retângulo $A_{out}$.

---

### 7. Como a verificação por blocos reduziu o tempo de consulta de 68,5 s para 2,6 s e a memória de 610 MiB para 190 MiB no MNIST 10?
* **Resposta:** Na verificação monolítica ($\beta = 10$), o ESBMC precisa gerar uma única fórmula lógica SSA contendo todas as multiplicações, acumulações e arredondamentos de todos os 10 neurônios simultaneamente, gerando uma fórmula SMT massiva com dependências cruzadas no espaço de busca do solver. Ao reduzir o bloco para $\beta = 1$ (um neurônio por consulta), a fórmula SMT enviada ao Z3 torna-se linear e minúscula (apenas 1 acumulador e 1 clamp por verificação), reduzindo drasticamente o número de variáveis e cláusulas no unrolling do solver, o que fez o tempo cair de 68,5 s para 2,6 s e a memória de 610 MiB para 190 MiB.

---

### 8. Por que a economia teórica de *packed bits* (e.g. 7 ou 9 bits) não se traduz automaticamente em redução de memória RAM ou ciclos de clock no backend C?
* **Resposta:** As arquiteturas de computadores modernas (x86_64 e AArch64) não endereçam bits individuais; a menor unidade endereçável na memória é o **byte (8 bits)**, e as operações aritméticas da ALU operam eficientemente em tipos nativos alinhados: `int8_t`, `int16_t`, `int32_t` e `int64_t`. Se uma estratégia de quantização seleciona $Q = 9$ bits, ela precisa ser armazenada em variáveis de 16 bits (`int16_t`); se seleciona $Q = 17$ bits, ocupa 32 bits. Armazenar formatos não-múltiplos de 8 exigiria operações adicionais de *bit masking* e *shifting* em tempo de execução, o que aumentaria a sobrecarga de instruções na CPU.

---

## Parte II: SBESC SSV 2026 — Edge AI, CROWN, Convolução e Deploy no Android Automotive

### 9. Qual é a propriedade exata verificada no SBESC SSV 2026 e qual o papel do dataset GTSRB?
* **Resposta:** O artigo verifica a robustez local adversarial de uma rede convolucional restrita (CNN 8x8 RGB com Conv2D, ReLU, Flatten e Dense) treinada no dataset de placas de trânsito alemãs (**GTSRB - German Traffic Sign Recognition Benchmark**). A propriedade garante que, para uma imagem de placa $x$ classificada corretamente, nenhuma perturbação de intensidade de pixel $\delta \in [-\epsilon, +\epsilon]$ no domínio discreto uint8 [0, 255] causa a mudança da predição da placa no código C compilado para o sistema Android Automotive.

---

### 10. O que significam exatamente os números "1/80" na campanha principal e "2/80" após a retomada no SBESC?
* **Resposta:**
  * Na campanha experimental principal sob a matriz frozen de 80 regiões de teste avaliadas, **1 região foi formalmente certificada** com sucesso no código C (`VERIFIED`).
  * Após a retomada dos experimentos com orçamento de busca ampliado, **uma segunda região foi certificada**, totalizando **2/80** regiões provadas com robustez local exata.
  * O denominador 80 representa as regiões de placas candidatas avaliadas. A taxa demonstra o rigor e o conservadorismo da verificação bit-precise completa em redes convolucionais, onde a combinação de acumulação inteira e saturação gera espaços de busca combinatórios altamente desafiadores.

---

### 11. Por que ocorreram 54 casos inconclusivos no finder CROWN e 16 por timeout/memout?
* **Resposta:**
  * **54 casos no finder:** A cadeia CROWN atua como um filtro preliminar rápido (*finder*). Como o CROWN utiliza relaxações lineares convexas sobre números reais, ele calcula uma sobreaproximação dos limites. Quando a perturbação adversarial $\epsilon$ empurra os limites relaxados além da fronteira de decisão, o finder não consegue provar a separação das margens e descarta a região como inconclusiva, evitando desperdiçar tempo do solver SMT.
  * **16 casos por memout/timeout:** Para as regiões que passaram pelo finder, o harness em C completo foi submetido ao ESBMC com limite estrito de 6 GB de RAM e 300 segundos por consulta. Nessas 16 regiões, a fórmula bit-vector resultante da convolução e camadas densas ultrapassou a capacidade do solver dentro dos limites estipulados, retornando `TIMEOUT` ou esgotando a memória.

---

### 12. Por que caixas de intervalo simples (*interval boxes* / IBP) falham frequentemente mesmo quando a região é matematicamente robusta?
* **Resposta:** A propagação por caixas de intervalo (Interval Bound Propagation - IBP) assume que as variações em cada neurônio são independentes. Em redes neurais, as saídas dos neurônios são combinações lineares altamente correlacionadas das mesmas entradas. Ao descartar as correlações e reter apenas $[\min, \max]$ em cada camada (o chamado *wrapping effect*), os limites explodem exponencialmente camada após camada. O CROWN e o DeepPoly mitigam isso preservando relações lineares simbólicas ($w^T x + b$) até a entrada antes de instanciar os intervalos.

---

### 13. Qual é a diferença formal entre `FAILED`, `UNKNOWN` / `TIMEOUT` e um contraexemplo concreto?
* **Resposta:**
  * **`VERIFIED` (UNSAT):** O ESBMC provou formalmente que não existe nenhum vetor de entrada admissível que viole a propriedade (ausência total de falhas no espaço delimitado).
  * **`FAILED` (SAT):** O ESBMC encontrou uma atribuição que viola a asserção e extrai um **contraexemplo concreto** (um vetor de pixels exato que, quando executado no código C, causa a troca de predição).
  * **`UNKNOWN` / `TIMEOUT`:** O solver esgotou os recursos (tempo ou memória) ou o algoritmo de bound propagation encontrou limites que cruzam zero sem conseguir decidir. **Um resultado inconclusivo NÃO é um contraexemplo**; a região pode ser perfeitamente robusta, mas o verificador não dispôs de precisão ou tempo suficiente para provar.

---

### 14. Por que o modelo quantizado em int64 foi MAIS LENTO do que o modelo float32 no processador Cortex-A73 da placa Khadas VIM3?
* **Resposta:**
  1. **Falta de Vetorização SIMD (Neon):** O código C gerado pelo PreQ-BMC foi escrito em laços ANSI C escalares com aritmética de 64 bits (`int64_t`). O compilador Clang da NDK não auto-vetorizou esses laços para instruções SIMD Neon de 128 bits.
  2. **Sobrecarga de Registradores de 64 bits:** O ARM Cortex-A73 possui pipelines de execução aritmética onde operações escalares de 64 bits competem por portas de ALU genéricas, sem paralelismo de dados.
  3. **Otimização Extrema das Bibliotecas Float:** O TensorFlow Lite e bibliotecas de float32 no Android utilizam rotinas em assembly altamente otimizadas e pré-compiladas com aceleração Neon multithread, processando múltiplos canais e pixels em paralelo por ciclo de clock.

---

### 15. O que a inspeção com `objdump` do binário ARM64 realmente estabelece e o que ela NÃO é capaz de provar?
* **Resposta:**
  * **O que o `objdump` estabelece:** Analisando a desmontagem das instruções assembly (`objdump -d preqbmc_ssv_benchmark`), ele **prova quais instruções foram efetivamente geradas pelo compilador**: comprova a ausência de instruções vetoriais Neon (como `fmla`, `smlal`, `vld1`) e a presença exclusiva de instruções escalares de 64 bits (`ldr`, `str`, `add`, `mul` em registradores `x0`-`x30`) e desvios condicionais escalares.
  * **O que o `objdump` NÃO prova:** Ele **não prova o tempo de execução de pior caso (Worst-Case Execution Time - WCET)**, não mede latência dinâmica de hardware, não contabiliza perdas de cache (cache misses) e não diagnostica conflitos de pipeline e branch prediction na microarquitetura do chip.

---

### 16. Por que a verificação de robustez local bit-precise NÃO equivale à conformidade com as normas ISO 26262 e ISO 21448 (SOTIF)?
* **Resposta:**
  * **Escopo de Módulo vs Escopo de Sistema:** O PreQ-BMC verifica um contrato matemático de software em um único componente isolado (a rede neural em C).
  * **ISO 26262 (Segurança Funcional):** Trata de ausência de riscos causados por falhas de hardware e software sistêmico no veículo (processos de desenvolvimento, tolerância a falhas, ASIL, diagnósticos e redundâncias de atuadores). Uma rede neural com prova matemática ainda pode falhar se o hardware sofrer *single event upset* (SEU) ou se o sistema operacional travar.
  * **ISO 21448 (SOTIF):** Trata da "Segurança da Funcionalidade Pretendida", isto é, perigos decorrentes de limitações de especificação ou deficiências de percepção (e.g. câmera ofuscada por sol, chuva intensa, placa pichada fora do raio $\epsilon$). Provar robustez para um raio $\epsilon = 2/256$ não garante que o sistema detectará uma placa real em qualquer condição atmosférica.

---

## Parte III: Fundamentos Formais, Solvers e Arquitetura

### 17. Por que o DeepPoly e o MILP propõem formatos e limites, mas NÃO certificam o código C final?
* **Resposta:** O DeepPoly e as formulações MILP tradicionais operam sob uma semântica matemática idealizada de números reais ($\mathbb{R}$) ou inteiros ideais sem restrições de arquitetura de computadores. Eles ignoram peculiaridades de implementação em baixo nível:
  - Tamanho finito de registradores de CPU e overflows silenciosos de acumulador.
  - Comportamento de casting de tipos assinados/não assinados em C.
  - Semântica exata de divisão inteira truncada versus arredondamento simétrico.
  Por isso, eles servem como excelentes ferramentas de busca (*oracles*) para propor a estratégia de quantização $Q/I/F$, mas apenas um verificador a nível de código fonte como o ESBMC pode garantir que o programa C real está livre de bugs e respeita a propriedade.

---

### 18. Por que a teoria SMT de ponto fixo de Baranowski et al. (IJCAR 2020) NÃO é a mesma formulação usada pelo PreQ-BMC?
* **Resposta:** Baranowski et al. introduzem uma teoria SMT dedicada para aritmética de ponto fixo no nível do solver lógico, tratando números fracionários de ponto fixo como tipos de dados primitivos da lógica. O PreQ-BMC adota uma abordagem mais pragmática e fiel à engenharia de software: ele traduz a rede neural em **código ANSI C real** utilizando tipos inteiros padrão (`int16_t`, `int64_t`), e delega a verificação para o ESBMC, que codifica o programa em **bit-vectors clássicos da teoria QF_BV**. Isso garante que o que está sendo verificado é exatamente a semântica da linguagem C e não uma abstração teórica do solver.

---

### 19. Como o PreQ-BMC garante que o código gerado em C não sofre de Comportamento Indefinido (*Undefined Behavior*) por overflow de acumulador?
* **Resposta:**
  1. Durante a síntese, o algoritmo calcula o envelope absoluto conservador do acumulador:
     $$\text{Acc}_{\max} = \sum_{i} |W_i| \cdot \max(|X_{\min}|, |X_{\max}|)$$
  2. O gerador de código C seleciona um tipo de acumulador nativo cuja largura de bits suporta estritamente esse envelope sem saturação intermediária (utilizando inteiros de 128 bits `__int128` nos kernels de convolução e produto escalar).
  3. No gate de sanidade da SSV (`run_ssv_cnn_gate.py`), o código C é compilado com GCC e executado com o **UndefinedBehaviorSanitizer (UBSan)** habilitado (`-fsanitize=undefined -fno-sanitize-recover=all`) sobre todas as combinações de entrada para atestar dinamicamente a ausência de overflows antes da verificação formal.

---

### 20. Qual a diferença fundamental de posicionamento entre o PreQ-BMC e o CEG4N (IEEE TCAD 2024)?
* **Resposta:** O CEG4N realiza refinamento pós-treinamento guiado por contraexemplos gerados pelo ESBMC com o objetivo de restaurar a **equivalência de predição top-1 (argmax)** entre a rede original em ponto flutuante e a rede quantizada sobre amostras de treino. O PreQ-BMC, por sua vez, realiza **síntese construtiva por pré-imagem** voltada para **robustez local garantida ($\epsilon$-ball)** em torno de regiões de entrada, gerando contratos modulares por camada e eliminando a necessidade de verificar a rede inteira monoliticamente.

---

### 21. Qual a diferença de posicionamento entre o PreQ-BMC e o QNNVerifier (2021)?
* **Resposta:** O QNNVerifier utiliza o ESBMC para verificar redes neurais quantizadas previamente fixadas, tratando a rede como um único bloco monolítico em precisão uniforme. Essa abordagem sofre de explosão imediata do espaço de estados em redes densas com mais de uma centena de neurônios. O PreQ-BMC inova em três eixos:
  1. Sintetiza a quantização de forma heterogênea por camada guiada por preimagens;
  2. Decompõe a verificação em blocos de neurônios de saída independentes ($\beta$);
  3. Estabelece contratos *assume-guarantee* entre camadas, permitindo verificar redes maiores que o QNNVerifier não consegue escalar.

---

### 22. Por que as métricas 26/26 (LADC) e 2/80 (SBESC) NÃO são intercambiáveis nem comparáveis diretamente?
* **Resposta:** Elas pertencem a problemas de pesquisa, modelos e propriedades completamente diferentes:
  - **LADC (26/26):** Avalia redes puramente densas (MLP) sobre MNIST e Toy; o objeto da métrica é a satisfação de **contratos de camadas no domínio codificado de inteiros** $A_{in}$, onde a verificação modular por blocos decompõe o problema camada por camada.
  - **SBESC (2/80):** Avalia uma rede **convolucional** em imagens coloridas de placas de trânsito (GTSRB); o objeto da métrica é a **prova ponta a ponta de robustez local adversarial** no código C sobre um espaço de entrada multidimensional contínuo/discreto com o filtro rigoroso do CROWN chain e do ESBMC.
  Comparar diretamente 26/26 com 2/80 seria confundir contratos modulares em domínio discreto de MLP com certificação robusta ponta a ponta de uma CNN física.
