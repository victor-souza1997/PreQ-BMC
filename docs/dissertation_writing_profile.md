# Writing profile for the dissertation

Created 2026-11-17 (Step 1). This file describes how the existing chapters are written, so that new text keeps the same voice. It is applied from Step 3 (Chapter 4) onwards.

It does not change any scientific rule. Where style and evidence disagree, the evidence ledger and the conflict register decide.

---

## 1. What the profile is based on

Measured on the active text (comments and commented blocks removed) of the chapters written in the author's voice:

| Chapter | File | Words | Sentences |
|---|---|---|---|
| Introduction | `1-introdução.tex` | 1,657 | 62 |
| Fundamentals | `2-fundamentos.tex` | 3,632 | 172 |
| Methodology, first part | `3-metodologia.tex` L1–211 | 1,965 | 74 |
| Experimental Evaluation | `4-experimentos.tex` | 858 | 48 |

**Not used as a model:** the section "The PreQ-BMC Methodology" (`3-metodologia.tex` L382–810). Its register is different: no first person at all, 32 words per sentence on average, long sentences joined by semicolons, and `\emph` and `\textsc` instead of `\textit`. Its formal content is reused; its sentences are rewritten in the voice below.

If you prefer the denser register of that section, say so and this file changes in one place (§2).

---

## 2. Voice

| Feature | What the chapters do | Rule for new text |
|---|---|---|
| Person | First person plural: "we", "our work", "our framework", "our approach". From 4 uses per 1,000 words (introduction) to 29 (experiments). | Use "we" and "our" for what the dissertation does. More often in method and results chapters, less in background. |
| Tense | Your own note in the introduction source: present tense for this dissertation, past tense for earlier works. | Present for what the dissertation states and shows; past for experiments already run and for other authors' work. No future tense for work that is done. |
| Sentence length | Mean 21 to 27 words; median 17 to 27. The experiments chapter is shorter (mean 18). | Aim for 18 to 26 words. Split anything above about 40. |
| Paragraphs | 4 to 7 sentences on one idea. A topic sentence first, a consequence last. | Same. |
| Order of explanation | Define the concept, give an example or formula, then say what it means for this work ("Consequently, symmetric quantization will be used throughout this work."). | Same order: concept, illustration, consequence for our work. |
| Chapter opening | One sentence listing the content: "In this chapter, we will explore the fundamental concepts used throughout this work, including …". | Keep the pattern, in the present tense: "In this chapter, we present …, including …, …, and …." |

**Connectors you use** (counts in the four chapters):

- contrast: "However," (15), "Instead" (2), "Unlike" (2), "Despite that," (1);
- consequence: "Thus," / "thus" (11), "thereby" (5), "Consequently," (3), "As a result," (3), "Therefore," (1);
- addition: "Furthermore," (2), "At the same time," (2), "In particular," (1), "Additionally," (1);
- illustration: "such as" (20), "i.e.," (13), "e.g.," (10), "For example," (3), "For instance," (2);
- purpose: "aims to" (6).

New text uses this set. It avoids connectors you never use ("Moreover", "Hence", "Nevertheless": 0 occurrences each).

---

## 3. Conventions

**Wording and spelling**

| Item | Your usage | Rule |
|---|---|---|
| Spelling | American ("behavior", "analyze") | American |
| Serial comma | Yes ("robustness, backdoor-freeness, and behavioral integrity") | Yes, also in headings |
| Acronyms | Defined at first use: "Artificial Neural Network (ANN)"; plurals "ANNs", "QNNs" | Same |
| Hyphenation | bit-width (31), fixed-point (23), floating-point (14), bit-precise (12), state-of-the-art, layer-by-layer | Same |
| One word | preimage (23), nondeterministic | Same |
| Variants | counterexample (12) and counter-example (7) | "counterexample" |
| Coined terms | Double quotes: ``implementation gap'' | Same, at first mention only |
| Emphasis | `\textit` for a term at first mention; no `\emph` | `\textit` |
| Abbreviations | "i.e.," and "e.g.," with a comma | Same |
| Footnotes | Rare (1), for a definition | Rare |

**Citations and cross-references**

| Item | Your usage | Rule |
|---|---|---|
| Citation position | After the claim, before the period; a space before `\cite` (104 times) or a tie (16) | `~\cite{…}` everywhere (no line break before a citation) |
| Narrative citation | "Katz et al. introduced Reluplex … `\cite{…}`" (18 times) | Same, with the correct first author (see the audit, §3.1) |
| Cross-references | Capitalized: "Figure", "Table", "Equation", "Chapter", "Algorithm", "Definition" | Same, with a tie: `Table~\ref{…}` |
| Labels | `cap:`/`chap:`, `sec:`, `fig:`, `tab:`, `eq:`, `alg:`; words joined by underscores | Same; new section labels carry a chapter prefix (`sec:fw_…`) so they cannot clash with labels in the old files |

**Equations, lists, floats**

| Item | Your usage | Rule |
|---|---|---|
| Equations | Introduced by a sentence ending in a colon; followed by "where …" explaining each symbol | Same |
| Lists | `itemize` with a bold lead-in, then a sentence (objectives, contributions, analysis, threats) | Same |
| Figures | `[!ht]`, `\centering`, caption below, then label | Same |
| Tables | Caption above the `tabular`, then label | Same; `booktabs` rules |
| Headings | Title Case ("Problem Statement", "Threats to Validity") | Title Case with serial comma |

**Notation**

| Symbol | Your chapters | Newer section and both papers | Used in the draft | Status |
|---|---|---|---|---|
| Radius | `\epsilon` (33 times) | `\varepsilon` | `\varepsilon` | Decided by the author, 2026-11-17 |
| Norm | `\ell_\infty` (4) and `\ell^\infty` (3) | `L_\infty` | `\ell_\infty` | My default; not yet confirmed |

Text moved from the old chapters has its `\epsilon` changed to `\varepsilon`.

---

## 4. What is kept and what is corrected

**Kept:** person, tense rule, sentence length, paragraph shape, connectors, order of explanation, the conventions of §3.

**Corrected without changing the voice:**

- spelling and grammar slips, for example "ideia", "ditiguish", "retricts", "Algortihm", "In resume", "Boolevector" (Boolector), "Bound Model Check" (Bounded Model Checking);
- contractions ("wasn't", "It's") become full forms;
- Portuguese captions and headers inside English chapters;
- future tense for work that is finished ("we will detail" becomes "we detail").

**Corrected because the evidence requires it** (these override style):

- "optimal bit-width", "ensures the preservation of soundness", "guarantees" without its trust boundary;
- every number, status and denominator comes from `evidence_ledger.csv`;
- the five proof levels are named as they are in the ledger.

---

## 5. Blue text

| Case | Colour |
|---|---|
| A sentence I write | Blue |
| A sentence of yours that I rewrite | Blue, the whole sentence |
| A sentence of yours moved unchanged from an old chapter | Black |
| A new table, figure caption, algorithm, lemma or theorem | Blue |
| Chapter and section headings of the approved structure | Black |
| Notes for the author (sources, constraints, TODO) | LaTeX comments, not printed |

How to write it:

- inside one paragraph: `\sug{…}`;
- several paragraphs, lists, displayed equations, lemmas: `\begin{sugblock} … \end{sugblock}`;
- inside a `table` or `figure`: `\color{blue}` after `\begin{table}`, because LaTeX resets the colour inside floats.

`\sug` cannot contain a blank line; LaTeX stops with an error if it does. Links and citations print in dark green in the draft, also inside blue text.

---

## 6. Sentence patterns

Patterns taken from the existing chapters, with placeholders. They show form only.

- Chapter opening: "In this chapter, we present …, including …, …, and …."
- Definition: "… is a … that … `~\cite{…}`. In summary, the idea is to … ."
- Equation: "… can be expressed as: *(equation)* where … denotes …, … is …, and … is … ."
- Contrast with earlier work: "… `~\cite{…}` … . However, … . Unlike …, our work … ."
- Result: "As shown in Table~\ref{…}, … . For instance, in the … configuration, … ."
- Consequence: "Consequently, … ." or "Thus, … , thereby … ."
- Limit: "However, … may not be applicable to … ."
