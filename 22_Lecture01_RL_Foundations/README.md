# 22 · Lecture 01 — Reinforcement Learning Foundations (Beamer deck)

**Course:** 24UADPE315 Reinforcement Learning · **First class**
**Presented by:** Dr S Satyanarayana Ph.D., PDF(AI), FARSC — Professor, Department of AI & DS, Sanjivani University

📄 [**Open the slides (PDF, 48 slides)**](24UADPE315_Lecture01_RL_Foundations.pdf) · 🧾 [LaTeX source](src/24UADPE315_Lecture01_RL_Foundations.tex)

## What the deck covers

| Part | Slides | Content |
|:-:|---|---|
| 01 | AI vs ML vs DL vs RL | How the four relate; **input → process → output** for each paradigm with a real dataset (loan rules, Pune house prices, Cats vs Dogs, GridWorld experience); three learning paradigms; side-by-side comparison |
| 02 | RL in modern LLMs | Why pre-trained LLMs need RL; the RLHF pipeline (input/process/output per stage); an LLM as an RL agent with the KL-regularised objective; timeline 2017–2025; a worked GRPO example with verifiable rewards |
| 03 | Top 10 applications | Games, LLM alignment, robotics, driving, finance, recommenders, data-centre energy, chip design, healthcare, science |
| 04 | Fundamental definitions | 13 terms — agent, environment, state, action, reward, policy, episode, return & discount, V(s), Q(s,a), model, exploration vs exploitation, Markov property & MDP — each with a definition, a diagram, the GridWorld example and **the same 10 real scenarios**; one-page cheat sheet |
| 05 | RL careers | Global market size and growth, sector-wise demand, India hiring signals, top 10 RL job roles, salaries in India and the US, a six-step career roadmap with starter projects |
| — | Wrap-up | Key takeaways, five practice questions, references |

All GridWorld numbers (state values, Q-values, optimal policy, return 1.81 from the start) are computed by value iteration with γ = 0.9, so they can be reproduced in the lab.

## Design
Times font (`mathptmx`), white background with a saffron–white–green tricolour theme (no Ashoka Chakra), Sanjivani University logo on every slide, 16:9. The theme lives in `common/rlbeamer.sty` and is shared with the five unit decks in `02_Presentations`.

## Build
From the repository root, `./build.sh` rebuilds it (step **[4c]**). To build only this deck:

```bash
cd 22_Lecture01_RL_Foundations/src
TEXINPUTS=.:../../common//: latexmk -pdf 24UADPE315_Lecture01_RL_Foundations.tex
mv 24UADPE315_Lecture01_RL_Foundations.pdf ..
```

Needs pdfLaTeX with `beamer`, `tikz`, `tcolorbox`, `tabularx`, `colortbl` and `mathptmx` (standard TeX Live). The logo is read from `common/sanjivani_logo.png`.

## A note on the career figures
Market sizes, hiring signals and salaries are taken from the sources named on each slide (Grand View Research, The Business Research Company, NASSCOM, TeamLease Digital, CIEL HR, LinkedIn, AmbitionBox, Indeed, ZipRecruiter, Levels.fyi and job postings), as read in December 2026. They are indicative and change quickly. In the sector table, demand levels other than "largest share" and "fastest growth" are the instructor's own rating.
