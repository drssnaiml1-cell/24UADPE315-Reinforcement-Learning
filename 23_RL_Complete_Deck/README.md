# 23 · Reinforcement Learning — Complete Animated Deck (Beamer)

**Course:** 24UADPE315 Reinforcement Learning
**Presented by:** Dr S Satyanarayana Ph.D., PDF(AI), FARSC — Professor & Research Supervisor, AI & Data Science, Sanjivani University

📄 [**Animated slides (PDF)**](24UADPE315_RL_Complete_Deck.pdf) — 114 slides, 465 click-through steps, for the classroom
🖨️ [**Handout (PDF)**](24UADPE315_RL_Complete_Deck_Handout.pdf) — the same 114 slides, one page each, for printing and self-study
🧾 [LaTeX source](src/24UADPE315_RL_Complete_Deck.tex) · 🐍 [Q-learning program](src/q_learning.py)

## What the deck covers

| Part | Topic | Content |
|:-:|---|---|
| 1 | AI, ML, DL and RL | Input → process → output for each, one traffic signal solved four ways, comparison table, the four learning objectives as equations |
| 2 | RL components | The agent-environment loop; 12 components, each with a definition, its mathematics, a diagram and four real systems; MDP; Q-learning by hand and in code |
| 3 | Mathematics of RL | Bellman equations derived line by line, contraction proof, value iteration sweep by sweep, matrix solution, Monte Carlo and TD, SARSA, UCB, DQN, policy gradient, GAE, PPO, SAC, formula sheet |
| 4 | Twenty real systems | Each split into agent, environment, state, action, reward and policy, with its source; all twenty reward functions as (simplified) equations |
| 5 | RL inside LLMs | RLHF, Bradley-Terry reward model, DPO derivation, GRPO equations and worked example, agentic RL, reward ethics and safety |
| 6 | Careers | What an RL specialist does, roles, skills, US and India salaries, six-month path, projects, interview questions |

Module 22 is the shorter first-class deck; this one is the full reference deck for the course.

## Design
Navy-and-gold theme (`src/rltheme.sty`), sans-serif text for projection with Palatino mathematics, 16:9. Each RL component keeps one colour throughout: agent blue, environment green, state purple, action orange, reward gold, policy magenta, value teal. The animation is built from Beamer overlays, so it works in any PDF viewer.

## Build
From the repository root, `./build.sh` rebuilds both PDFs (step **[4d]**). To build only this deck:

```bash
cd 23_RL_Complete_Deck/src
export TEXINPUTS=.:../../common//:
latexmk -pdf 24UADPE315_RL_Complete_Deck.tex
latexmk -pdf -jobname=24UADPE315_RL_Complete_Deck_Handout \
  -pdflatex='pdflatex %O "\def\HANDOUT{1}\input{%S}"' 24UADPE315_RL_Complete_Deck.tex
mv 24UADPE315_RL_Complete_Deck*.pdf ..
```

Needs pdfLaTeX with `beamer`, `tikz`, `pgfplots`, `tabularx`, `listings`, `qrcode`, `mathpazo` and `helvet` (standard TeX Live). The logo is read from `common/sanjivani_logo.png`.

## Notes
- Grid-world values, Q-values and the learning curve are computed with γ = 0.9 on the grid in `src/q_learning.py`.
- Salary ranges come from the job posts and salary sites named on each slide, as read in December 2026. They are indicative and change often.
- The GRPO code sample (Hugging Face TRL) is illustrative and needs a GPU; it has not been run as part of this build.
- Icons: Font Awesome Free 6 (CC BY 4.0).
