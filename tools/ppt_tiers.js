// Three-tier additions for each unit deck: roadmap, tier dividers, Application and Production slides.
module.exports = {
1: { roadmap: ["RL problem, four elements, bandit values, incremental updates, UCB, gradient bandits — with derivations",
               "News-recommender case, regret and ε-constraint problems, Experiments 1–2",
               "rlcourse.bandits + tests, bandit-service architecture, PS1 autograder"],
  application: [
    { kind: "cards", title: "Case study: adaptive news recommendation", cards: [
      ["Model", "5 categories = 5 arms; click = reward 1; maximise clicks = minimise regret T·q*(a*) − ΣR."],
      ["Step size", "Popularity drifts during the day → constant α (e.g. 0.05), not 1/n."],
      ["Exploration", "UCB for stable periods; ε-greedy with constant α under strong drift."]] },
    { kind: "compare", title: "Worked application problems", left: ["Regret", ["Best CTR 0.12, 1000 views, 80 clicks", "Regret = 1000×0.12 − 80 = 40 clicks", "Random policy expects 80 clicks — no better: fix it"]],
      right: ["Business constraint on ε", ["At most 8% of views may show non-best content", "Non-greedy share = ε(k−1)/k = 0.8ε ≤ 0.08", "⇒ ε ≤ 0.1"]] }],
  production: [
    { kind: "steps", title: "Bandit service architecture", steps: [
      ["Request", "User arrives with context."], ["Policy service", "UCB / ε-greedy chooses an arm."],
      ["Event log", "Context, action, propensity, reward."], ["Offline learner", "Tests, review, new model version."]] },
    { kind: "table", title: "Production checklist and tests", head: ["Practice", "Why"], colW: [3.2, 5.8], fsize: 11,
      rows: [["Log the propensity", "Enables off-policy evaluation of any future policy (Unit V)"], ["Guardrails after the bandit", "Business and safety rules always win"],
             ["Seeded, reproducible tie-breaking", "Two runs give the same decisions"], ["Monitor reward and arm shares", "Detect drift and failures early"],
             ["Tests: UCB example 2.44 / 2.65 / 3.43", "tests/test_rlcourse.py; PS1 autograder"]] }] },
2: { roadmap: ["Interface, rewards, returns, unified notation, Markov property, finite MDPs",
               "Traffic-signal MDP case, transition-table and horizon problems, Experiments 3–4",
               "TabularMDP + returns with tests, environment API contract, PS1 autograder"],
  application: [
    { kind: "cards", title: "Case study: adaptive traffic-signal control", cards: [
      ["State", "Queue length per approach, current phase, time in phase (makes it ≈ Markov)."],
      ["Action & reward", "Keep / switch phase; reward = −(total queue) per step."],
      ["Discount & risk", "γ = 0.95 (≈ 20-step horizon); penalise very long waits to avoid starving an approach."]] },
    { kind: "compare", title: "Worked application problems", left: ["Valid transition table", ["Good + run: stay 0.8, wear 0.2, reward 10", "Worn + repair: good with 1.0, reward −5", "Every row sums to 1 → valid p(s′|s,a)"]],
      right: ["Horizon of γ", ["Effective horizon ≈ 1/(1 − γ)", "γ = 0.9 → 10 steps; γ = 0.99 → 100 steps", "Cover the delay between action and consequence"]] }],
  production: [
    { kind: "steps", title: "Environment as an API contract", steps: [
      ["reset(seed)", "Returns s₀ reproducibly."], ["step(a)", "Returns (s′, r, done) per p(s′, r | s, a)."],
      ["Contract tests", "Rows sum to 1, reward range, termination, seeding."], ["Versioning", "Any change in reward or dynamics is a new version."]] },
    { kind: "table", title: "Production checklist and tests", head: ["Practice", "Why"], colW: [3.2, 5.8], fsize: 11,
      rows: [["Validate the model on construction", "TabularMDP rejects bad shapes, rows and γ"], ["Gymnasium-compatible interface", "Agents and environments are interchangeable"],
             ["Document Markov assumptions", "Reviewers can spot missing state information"], ["Tests: returns [2, 6, 8, 4, 2]", "tests/test_rlcourse.py; PS1 autograder"]] }] },
3: { roadmap: ["Policies, v_π, q_π, Bellman expectation & optimality equations, optimal policies",
               "Customer-lifetime-value case, Bellman and improvement problems, Experiments 5–6",
               "Exact & iterative evaluation with tests, numerical and explainability checklist, PS2"],
  application: [
    { kind: "cards", title: "Case study: customer lifetime value", cards: [
      ["States", "Active (reward 10), Dormant (reward 1), Churned (terminal); γ = 0.9."],
      ["Bellman equations", "v_A = 10 + 0.9(0.7v_A + 0.2v_D);  v_D = 1 + 0.9(0.3v_A + 0.5v_D)."],
      ["Answer", "v_A ≈ 36.67, v_D ≈ 19.82: reactivating a customer is worth ≈ 16.8."]] },
    { kind: "compare", title: "From values to a decision", left: ["Offer economics", ["Offer costs 5", "Reactivates a dormant customer with probability 0.4", "Expected gain 0.4 × 16.8 = 6.7"]],
      right: ["Decision", ["6.7 > 5 → make the offer", "This is policy improvement in miniature", "Re-evaluate v_π after changing the policy"]] }],
  production: [
    { kind: "cards", title: "Reliable policy evaluation", cards: [
      ["Two solvers, one answer", "Exact linear solve and iterative evaluation, tested to agree."],
      ["Scale", "O(|S|³) inversion → iterative or sparse solvers beyond a few thousand states."],
      ["Explainability", "Report q(s,a) for every action next to the chosen one."]] },
    { kind: "table", title: "Production checklist and tests", head: ["Practice", "Why"], colW: [3.2, 5.8], fsize: 11,
      rows: [["Explicit terminal states and tolerances", "No hidden constants"], ["Deterministic tie-breaking", "Same policy on every run"],
             ["Tests: v_π top row 3.3, 8.8, 4.4, 5.3, 1.5", "Random-policy 5×5 gridworld"], ["Tests: v* top row 22.0, 24.4, 22.0, 19.4, 17.5", "Value iteration; PS2 autograder"]] }] },
4: { roadmap: ["Policy evaluation, improvement theorem, policy & value iteration, async DP, GPI, complexity",
               "Predictive-maintenance case, value iteration by hand, Experiments 7–8",
               "Policy/value iteration with tests, planning-service pipeline, PS2 autograder"],
  application: [
    { kind: "cards", title: "Case study: predictive maintenance", cards: [
      ["Good", "Run: +10, stays good 0.8, wears 0.2. Repair: −5, back to good."],
      ["Worn", "Run: +4, stays worn. Repair: −5, back to good. γ = 0.9."],
      ["Question", "When should we repair? Solve with value iteration."]] },
    { kind: "table", title: "Value iteration by hand", head: ["Sweep", "V(Good)", "V(Worn)", "Greedy in Worn"], colW: [1.8, 2.4, 2.4, 2.4], fsize: 12,
      rows: [["0", "0", "0", "—"], ["1", "max(10, −5) = 10", "max(4, −5) = 4", "run"], ["2", "max(17.92, 4) = 17.92", "max(7.6, 4) = 7.6", "run"], ["∞", "77.12", "64.41", "repair"]],
      caption: "Optimal: run when good, repair when worn — the value of repairing takes many sweeps to propagate." }],
  production: [
    { kind: "steps", title: "Planning-service pipeline", steps: [
      ["Historical data", "Logs of states, actions, outcomes."], ["Estimate model", "p̂(s′|s,a), r̂(s,a)."],
      ["DP solver", "Policy / value iteration with guards."], ["Validate & deploy", "Simulate, compare with old policy, monitor."]] },
    { kind: "table", title: "Production checklist and tests", head: ["Practice", "Why"], colW: [3.2, 5.8], fsize: 11,
      rows: [["Convergence guards (max sweeps)", "Fail loudly, never hang"], ["Vectorised backups R + γPV", "10–100× faster than Python loops"],
             ["Validate by simulation", "Found the 100-step limit in Experiment 7"], ["Tests: 4×4 values −14, −20, −22; gambler 0.16 / 0.40 / 0.64", "tests/test_rlcourse.py; PS2 autograder"]] }] },
5: { roadmap: ["MC prediction & control, exploring starts, ε-soft policies, importance sampling, truncated returns",
               "Off-policy evaluation of a new offer policy, effective sample size, Experiments 9–10",
               "rlcourse.mc with tests, off-policy launch gate, PS3 autograder"],
  application: [
    { kind: "cards", title: "Case study: evaluate a policy before launch", cards: [
      ["Data", "Logs of offers shown, their probabilities under b, and purchases."],
      ["Question", "What would the purchase rate be under a new policy π?"],
      ["Method", "Off-policy evaluation with importance sampling — no risky live test."]] },
    { kind: "table", title: "Worked problem: estimate and effective sample size", head: ["Episode", "b(a|s)", "π(a|s)", "G", "weight w"], colW: [1.6, 1.8, 1.8, 1.6, 2.2], fsize: 12,
      rows: [["1", "0.5", "1", "1", "2"], ["2", "0.25", "0", "0", "0"], ["3", "0.25", "1", "0", "4"]],
      caption: "Ordinary IS 0.67 · weighted IS 0.33 · ESS = 36/20 = 1.8 of 3 episodes — far too little evidence." }],
  production: [
    { kind: "steps", title: "Off-policy launch gate", steps: [
      ["Logs + propensities", "Recorded at decision time."], ["Coverage & ESS", "Fail on b = 0 where π > 0."],
      ["Estimate + 95% CI", "Weighted / doubly robust, bootstrap."], ["Gate", "Lower bound beats current → small A/B test."]] },
    { kind: "table", title: "Production checklist and tests", head: ["Practice", "Why"], colW: [3.2, 5.8], fsize: 11,
      rows: [["Raise on coverage violations", "Never silently ignore missing support"], ["Report ESS and confidence intervals", "rlcourse.stats.mean_ci"],
             ["Prefer weighted / DR; report clipping bias", "Variance control"], ["Human oversight in high-stakes domains", "OPE informs, it does not decide"],
             ["Tests: ρ = 8, OIS 4, WIS 1; first-visit V(A) = 1", "tests/test_rlcourse.py; PS3 autograder"]] }] },
};
