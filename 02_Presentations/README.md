# 02 · Presentations — one detailed deck per unit

LaTeX Beamer decks (16:9, Times font, saffron–white–green theme on white, Sanjivani University logo on every slide), built from `src/` with the shared style `common/rlbeamer.sty` — the same design as the [Lecture 01 deck](../22_Lecture01_RL_Foundations).

| Unit | Deck (PDF) | Source | Slides | Input → process → output slides |
|:-:|---|---|:-:|---|
| I — RL Primitives | [24UADPE315_PPT_Unit1.pdf](24UADPE315_PPT_Unit1.pdf) | [tex](src/24UADPE315_PPT_Unit1.tex) | 38 | ε-greedy bandit learning · tracking a drifting arm · UCB decision · gradient bandit |
| II — Markov Decision Process | [24UADPE315_PPT_Unit2.pdf](24UADPE315_PPT_Unit2.pdf) | [tex](src/24UADPE315_PPT_Unit2.tex) | 32 | designing an RL problem · computing returns · using the dynamics · incremental action value |
| III — Value Functions & Bellman Equations | [24UADPE315_PPT_Unit3.pdf](24UADPE315_PPT_Unit3.pdf) | [tex](src/24UADPE315_PPT_Unit3.tex) | 30 | Bellman system by hand · matrix solution · robot optimality · values → optimal policy · customer lifetime value |
| IV — Dynamic Programming | [24UADPE315_PPT_Unit4.pdf](24UADPE315_PPT_Unit4.pdf) | [tex](src/24UADPE315_PPT_Unit4.tex) | 30 | iterative policy evaluation · policy improvement · policy iteration · value iteration |
| V — Monte Carlo Methods | [24UADPE315_PPT_Unit5.pdf](24UADPE315_PPT_Unit5.pdf) | [tex](src/24UADPE315_PPT_Unit5.tex) | 32 | first- vs every-visit · Blackjack prediction · MC ES · on-policy control · importance sampling · off-policy evaluation |

## What every deck contains
1. Title, unit roadmap, learning outcomes (COPE315.x with Bloom's levels) and where the unit fits.
2. **Foundation** — each key term on its own slide: definition, diagram, a link to the running example, and **the same 10 real-world scenarios** (chess, self-driving car, robot arm, robot vacuum, trading, LLM chatbot, video game, YouTube recommendations, smart AC, delivery drone).
3. **Input → Process → Output** slides for every main algorithm, with real numbers.
4. Worked examples identical to the unit notes, plus results from the unit's experiments (`06_Notebooks/figures`).
5. **Application** case study and **Production** checklist (the three-tier structure), top 10 real-world uses, careers that use the unit.
6. Cheat sheet, BTL-tagged practice questions (L1–L6), references.

## Build
`./build.sh` (step [6a]) rebuilds all five. One deck only:

```bash
cd 02_Presentations/src
TEXINPUTS=.:../../common//: latexmk -pdf 24UADPE315_PPT_Unit3.tex
mv 24UADPE315_PPT_Unit3.pdf ..
```

All worked-example numbers were re-computed in Python and match `tests/test_rlcourse.py`. The earlier PowerPoint versions of the unit decks remain in the git history (before December 2026).
