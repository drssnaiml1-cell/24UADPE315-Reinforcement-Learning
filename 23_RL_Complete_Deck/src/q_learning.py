"""Q-learning on the 4x4 delivery-robot grid used in the slides."""
import random

GOAL, PIT, WALL = (3, 3), (3, 2), (1, 1)
MOVES = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}

def step(s, a):                       # the ENVIRONMENT
    n = (s[0] + MOVES[a][0], s[1] + MOVES[a][1])
    if n == WALL or not (0 <= n[0] < 4 and 0 <= n[1] < 4):
        n = s
    if n == GOAL: return n, 10, True
    if n == PIT:  return n, -10, True
    return n, -1, False

def train(episodes=300, alpha=0.5, gamma=0.9, eps=0.1, seed=0):
    rng = random.Random(seed)
    Q, history = {}, []
    q = lambda s, a: Q.get((s, a), 0.0)
    for _ in range(episodes):
        s, done, total = (0, 0), False, 0
        while not done:
            if rng.random() < eps:    # explore
                a = rng.choice("UDLR")
            else:                     # exploit
                a = max("UDLR", key=lambda x: (q(s, x), rng.random()))
            s2, r, done = step(s, a)
            best = 0 if done else max(q(s2, b) for b in "UDLR")
            Q[s, a] = q(s, a) + alpha * (r + gamma * best - q(s, a))
            s, total = s2, total + r
        history.append(total)
    return Q, history

if __name__ == "__main__":
    Q, h = train()
    print("mean return, first 20 episodes:", sum(h[:20]) / 20)
    print("mean return, last 100 episodes:", sum(h[-100:]) / 100)
