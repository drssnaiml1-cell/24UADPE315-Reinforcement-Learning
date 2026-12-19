"""Build the animated SVG cards used in README.md (self-hosted, so GitHub always renders them).
Usage (repo root): python tools/build_readme_svgs.py  ->  docs/assets/banner.svg, docs/assets/course_professor.svg"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
LOGO = base64.b64encode((ROOT / "common" / "sanjivani_logo.png").read_bytes()).decode()
FONT = "'Times New Roman', Times, 'Liberation Serif', 'TeX Gyre Termes', serif"

# ------------------------------------------------------------------ banner
banner = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="960" height="210" viewBox="0 0 960 210" role="img" aria-label="24UADPE315 Reinforcement Learning — Course Pack, Sanjivani University">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0B1F4B"/><stop offset="1" stop-color="#1D3A75"/>
    </linearGradient>
    <linearGradient id="shine" x1="0" x2="1">
      <stop offset="0" stop-color="#C9A227" stop-opacity="0"/><stop offset=".5" stop-color="#F3D774"/><stop offset="1" stop-color="#C9A227" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="titleclip"><rect x="250" y="40" height="80" width="0">
      <animate attributeName="width" values="0;690;690" keyTimes="0;0.35;1" dur="7s" repeatCount="indefinite"/></rect></clipPath>
  </defs>
  <rect width="960" height="210" rx="16" fill="url(#bg)"/>
  <!-- drifting agent–environment loop in the background -->
  <g opacity=".14" stroke="#C9A227" fill="none" stroke-width="2">
    <circle cx="880" cy="160" r="70"><animate attributeName="r" values="60;80;60" dur="6s" repeatCount="indefinite"/></circle>
    <circle cx="880" cy="160" r="40"><animate attributeName="r" values="45;30;45" dur="6s" repeatCount="indefinite"/></circle>
  </g>
  <rect x="26" y="52" width="200" height="60" rx="8" fill="#fff"/>
  <image x="34" y="58" width="184" height="48" xlink:href="data:image/png;base64,{LOGO}"/>
  <text x="252" y="70" font-family="{FONT}" font-size="15" letter-spacing="3" fill="#C9A227" font-weight="600">COURSE PACK · OBE · FORM AIDS/CP/01
    <animate attributeName="opacity" values="0;1;1" keyTimes="0;0.12;1" dur="7s" repeatCount="indefinite"/></text>
  <g clip-path="url(#titleclip)">
    <text x="250" y="110" font-family="{FONT}" font-size="36" font-weight="700" fill="#FFFFFF">24UADPE315 · Reinforcement Learning</text>
  </g>
  <rect x="250" y="124" height="3" rx="1.5" width="0" fill="#C9A227">
    <animate attributeName="width" values="0;0;640;640" keyTimes="0;0.3;0.5;1" dur="7s" repeatCount="indefinite"/></rect>
  <rect x="250" y="124" height="3" width="120" fill="url(#shine)">
    <animate attributeName="x" values="250;250;770;250" keyTimes="0;0.5;0.85;1" dur="7s" repeatCount="indefinite"/></rect>
  <text x="252" y="158" font-family="{FONT}" font-size="15" fill="#DCE3F2">Sanjivani University, Kopargaon · Department of Artificial Intelligence &amp; Data Science
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.4;0.55;1" dur="7s" repeatCount="indefinite"/></text>
  <text x="252" y="184" font-family="{FONT}" font-size="13" fill="#C9A227">B.Tech AI &amp; DS (TY) · Professional Elective · L–T–P 3–0–0 · 3 credits · 45 hours
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.5;0.65;1" dur="7s" repeatCount="indefinite"/></text>
</svg>
"""

# ------------------------------------------------------------------ course professor card
name, creds = "Dr S. Satyanarayana", "Ph.D., PDF (AI), FARSC"
prof = f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="150" viewBox="0 0 960 150" role="img" aria-label="Course Professor: {name}, {creds}">
  <defs>
    <linearGradient id="card" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F6EED3"/>
    </linearGradient>
    <clipPath id="typed"><rect x="150" y="40" height="60" width="0">
      <animate attributeName="width" values="0;0;372;372" keyTimes="0;0.08;0.45;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>
  </defs>
  <rect x="2" y="2" width="956" height="146" rx="14" fill="url(#card)"/>
  <!-- gold border that draws itself -->
  <rect x="2" y="2" width="956" height="146" rx="14" fill="none" stroke="#C9A227" stroke-width="3"
        stroke-dasharray="2200" stroke-dashoffset="2200">
    <animate attributeName="stroke-dashoffset" values="2200;0;0" keyTimes="0;0.4;1" dur="8s" repeatCount="indefinite"/></rect>
  <!-- emblem: pulsing agent ring -->
  <g transform="translate(78,75)">
    <circle r="44" fill="#0B1F4B"/>
    <circle r="44" fill="none" stroke="#C9A227" stroke-width="2">
      <animate attributeName="r" values="44;58" dur="2.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.9;0" dur="2.4s" repeatCount="indefinite"/></circle>
    <text y="10" text-anchor="middle" font-family="{FONT}" font-size="30" font-weight="700" fill="#C9A227">SS</text>
  </g>
  <text x="152" y="40" font-family="{FONT}" font-size="14" letter-spacing="4" font-weight="700" fill="#B8901A">COURSE PROFESSOR
    <animate attributeName="opacity" values="0;1;1" keyTimes="0;0.08;1" dur="8s" repeatCount="indefinite"/></text>
  <g clip-path="url(#typed)">
    <text x="150" y="84" font-family="{FONT}" font-size="36" font-weight="700" fill="#0B1F4B">{name}</text>
  </g>
  <!-- blinking caret that follows the typing -->
  <rect y="52" width="3" height="38" fill="#C9A227">
    <animate attributeName="x" values="150;150;514;514" keyTimes="0;0.08;0.45;1" dur="8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/></rect>
  <g opacity="0">
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.45;0.55;1" dur="8s" repeatCount="indefinite"/>
    <rect x="540" y="54" width="290" height="38" rx="19" fill="#0B1F4B"/>
    <text x="685" y="80" text-anchor="middle" font-family="{FONT}" font-size="19" font-weight="600" fill="#F3D774">{creds}</text>
  </g>
  <text x="152" y="122" font-family="{FONT}" font-size="15" fill="#3F4A5A" opacity="0">Department of Artificial Intelligence &amp; Data Science · Sanjivani University, Kopargaon
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;0.55;0.65;1" dur="8s" repeatCount="indefinite"/></text>
</svg>
"""

(OUT / "banner.svg").write_text(banner)
(OUT / "course_professor.svg").write_text(prof)


# ------------------------------------------------------------------ three-layer approach (animated)
DUR = "10s"
L = [  # name, colour, light, text colour, BTL, does, artefacts
  ("FOUNDATION", "#0B1F4B", "#1D3A75", "#FFFFFF", "BTL L1–L2", "Concepts · definitions · derivations · proofs",
   "Unit notes · slides · quizzes · PS written part"),
  ("APPLICATION", "#C9A227", "#E2C25A", "#0B1F4B", "BTL L3–L4", "Case studies · hand calculations · experiments",
   "Lab manual · 10 notebooks · assignments · projects"),
  ("PRODUCTION / DEVELOPMENT", "#B23A48", "#D0606C", "#FFFFFF", "BTL L5–L6", "Tested code · CI · multi-seed results · deployment",
   "rlcourse package · 19 tests · PS autograder · CI"),
]
def slab(i, name, col, light, tcol, btl):
    y = 360 - i * 105                     # top-left y of the slab front face
    t0 = 0.05 + i * 0.12                  # build-up start (fraction of cycle)
    hi = 0.45 + i * 0.15                  # highlight moment
    return f"""
  <g opacity="0">
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{t0:.2f};{t0+0.08:.2f};1" dur="{DUR}" repeatCount="indefinite"/>
    <animateTransform attributeName="transform" type="translate" values="0 60;0 60;0 0;0 0" keyTimes="0;{t0:.2f};{t0+0.08:.2f};1" dur="{DUR}" repeatCount="indefinite"/>
    <polygon points="60,{y} 380,{y} 420,{y-34} 100,{y-34}" fill="{light}"/>
    <rect x="60" y="{y}" width="320" height="62" fill="{col}"/>
    <polygon points="380,{y} 420,{y-34} 420,{y+28} 380,{y+62}" fill="{col}" opacity=".75"/>
    <text x="220" y="{y+30}" text-anchor="middle" font-family="{FONT}" font-size="{19 if i<2 else 16}" font-weight="700" fill="{tcol}">{name}</text>
    <text x="220" y="{y+51}" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{tcol}" opacity=".9">{btl}</text>
    <rect x="58" y="{y-36}" width="364" height="100" rx="6" fill="none" stroke="#F3D774" stroke-width="3" opacity="0">
      <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{hi:.2f};{hi+0.05:.2f};{hi+0.12:.2f};1" dur="{DUR}" repeatCount="indefinite"/></rect>
  </g>"""
def card(i, name, col, tcol, does, arts):
    y = 330 - i * 105
    t0 = 0.12 + i * 0.12
    return f"""
  <g opacity="0">
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{t0:.2f};{t0+0.08:.2f};1" dur="{DUR}" repeatCount="indefinite"/>
    <animateTransform attributeName="transform" type="translate" values="40 0;40 0;0 0;0 0" keyTimes="0;{t0:.2f};{t0+0.08:.2f};1" dur="{DUR}" repeatCount="indefinite"/>
    <line x1="430" y1="{y+30}" x2="478" y2="{y+30}" stroke="{col}" stroke-width="2" stroke-dasharray="4 3"/>
    <rect x="480" y="{y}" width="450" height="76" rx="8" fill="#FFFFFF" stroke="{col}" stroke-width="2"/>
    <rect x="480" y="{y}" width="10" height="76" rx="4" fill="{col}"/>
    <text x="502" y="{y+24}" font-family="{FONT}" font-size="16" font-weight="700" fill="{col if col!='#C9A227' else '#8A6D12'}">{name.title() if '/' not in name else 'Production / Development'}</text>
    <text x="502" y="{y+46}" font-family="{FONT}" font-size="14" fill="#1A1A1A">{does}</text>
    <text x="502" y="{y+66}" font-family="{FONT}" font-size="13" font-style="italic" fill="#3F4A5A">{arts}</text>
  </g>"""
def make_three(Lx, title, subtitle, footer, label):
    esc = lambda s: s.replace('&', '&amp;')
    title, subtitle, footer, label = map(esc, (title, subtitle, footer, label))
    Lx = [tuple(esc(x) for x in row) for row in Lx]
    parts = "".join(slab(i, n, c, l, tc, bt) for i, (n, c, l, tc, bt, *_ ) in enumerate(Lx))
    cards = "".join(card(i, n, c, tc, d, a) for i, (n, c, l, tc, b, d, a) in enumerate(Lx))
    particles = "".join(f"""
      <circle r="5" fill="#F3D774" opacity="0">
        <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.4;0.45;0.92;1" dur="{DUR}" begin="{k*0.6:.1f}s" repeatCount="indefinite"/>
        <animateMotion path="M 40 420 L 40 90" dur="2.4s" begin="{k*0.6:.1f}s" repeatCount="indefinite"/></circle>""" for k in range(4))
    three = f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="560" viewBox="0 0 960 560" role="img" aria-label="{label}">
      <defs>
        <linearGradient id="bg3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7F8FC"/><stop offset="1" stop-color="#EEF1F8"/></linearGradient>
        <linearGradient id="bar" x1="0" x2="1"><stop offset="0" stop-color="#0B1F4B"/><stop offset=".5" stop-color="#C9A227"/><stop offset="1" stop-color="#B23A48"/></linearGradient>
      </defs>
      <rect width="960" height="560" rx="16" fill="url(#bg3)"/>
      <rect x="2" y="2" width="956" height="556" rx="15" fill="none" stroke="#C9A227" stroke-width="2"/>
      <text x="480" y="44" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700" fill="#0B1F4B">{title}</text>
      <text x="480" y="70" text-anchor="middle" font-family="{FONT}" font-size="15" fill="#3F4A5A">{subtitle}</text>
      <!-- growth arrow with rising particles -->
      <line x1="40" y1="430" x2="40" y2="92" stroke="#0B1F4B" stroke-width="3"/>
      <polygon points="32,98 48,98 40,82" fill="#0B1F4B"/>
      <text x="26" y="260" font-family="{FONT}" font-size="13" fill="#0B1F4B" transform="rotate(-90 26 260)" text-anchor="middle">mastery grows upward</text>
      {particles}
      {parts}
      {cards}
      <!-- learn → apply → build progress strip -->
      <rect x="60" y="470" width="870" height="10" rx="5" fill="#DCE1EC"/>
      <rect x="60" y="470" width="0" height="10" rx="5" fill="url(#bar)">
        <animate attributeName="width" values="0;870;870" keyTimes="0;0.85;1" dur="{DUR}" repeatCount="indefinite"/></rect>
      <circle cy="475" r="9" fill="#FFFFFF" stroke="#0B1F4B" stroke-width="3">
        <animate attributeName="cx" values="60;930;930" keyTimes="0;0.85;1" dur="{DUR}" repeatCount="indefinite"/></circle>
      <text x="60" y="510" font-family="{FONT}" font-size="16" font-weight="700" fill="#0B1F4B">LEARN</text>
      <text x="495" y="510" text-anchor="middle" font-family="{FONT}" font-size="16" font-weight="700" fill="#8A6D12">APPLY</text>
      <text x="930" y="510" text-anchor="end" font-family="{FONT}" font-size="16" font-weight="700" fill="#B23A48">BUILD</text>
      <text x="480" y="540" text-anchor="middle" font-family="{FONT}" font-size="13" fill="#3F4A5A">{footer}</text>
    </svg>
    """

    return three


(OUT / "three_layer_approach.svg").write_text(make_three(L, "Three-Layer Learning Approach",
    "Every unit of 24UADPE315 is learned, applied and then built — each layer rests on the one below",
    "Foundation → Application → Production / Development · aligned with Bloom's levels L1–L6 and COPE315.1–5",
    "Three-layer learning approach: Foundation, Application, Production/Development"))

UNITS = {
 1: ("Unit I · Reinforcement Learning Primitives", "COPE315.1",
     ("RL problem, four elements, bandit action values", "Incremental updates, UCB, gradient bandits, step sizes"),
     ("News-recommender case: regret, ε under a business rule", "Experiments 1–2 · 10-armed testbed · drifting bandit"),
     ("rlcourse.bandits + tests · bandit-service architecture", "Log propensities · guardrails · PS1 autograder")),
 2: ("Unit II · Markov Decision Process", "COPE315.2",
     ("Agent–environment interface, rewards, returns", "Markov property · finite MDPs · unified notation"),
     ("Traffic-signal MDP case · transition tables · horizon", "Experiments 3–4 · gridworld · recycling robot"),
     ("TabularMDP + returns with tests · environment API contract", "Validation · versioning · PS1 autograder")),
 3: ("Unit III · Value Functions & Bellman Equations", "COPE315.3",
     ("Policies, vπ, qπ, Bellman expectation equation", "Optimality equations · optimal policies · contraction"),
     ("Customer-lifetime-value case: V(A) ≈ 36.7, V(D) ≈ 19.8", "Experiments 5–6 · 5×5 gridworld · vπ and v*"),
     ("Exact + iterative evaluation, tested to agree", "Tolerances · tie-breaking · explainability · PS2")),
 4: ("Unit IV · Dynamic Programming", "COPE315.4",
     ("Policy evaluation · improvement theorem", "Policy & value iteration · async DP · GPI"),
     ("Predictive-maintenance case: run if good, repair if worn", "Experiments 7–8 · FrozenLake · gambler's problem"),
     ("Policy / value iteration with tests · planning pipeline", "Convergence guards · vectorised · PS2 autograder")),
 5: ("Unit V · Monte Carlo Methods", "COPE315.5",
     ("MC prediction & control · exploring starts · ε-soft", "Importance sampling · incremental · truncated returns"),
     ("Off-policy evaluation of a new offer policy · ESS", "Experiments 9–10 · Blackjack · FrozenLake"),
     ("rlcourse.mc + tests · off-policy launch gate", "Coverage checks · confidence intervals · PS3")),
}
for u, (ttl, co, fd, ap, pr) in UNITS.items():
    Lu = [(L[0][0], L[0][1], L[0][2], L[0][3], L[0][4], fd[0], fd[1]),
          (L[1][0], L[1][1], L[1][2], L[1][3], L[1][4], ap[0], ap[1]),
          (L[2][0], L[2][1], L[2][2], L[2][3], L[2][4], pr[0], pr[1])]
    (OUT / f"unit{u}_three_layer.svg").write_text(make_three(Lu, ttl,
        f"{co} · 9 hours · learned at Foundation, applied at Application, built at Production level",
        "Notes · slides · lab experiments · notebooks · rlcourse code · tests · problem-set autograder",
        f"{ttl}: Foundation, Application, Production/Development"))


# ---------------------------------------------------------------- stats strip (README header)
F = "Times New Roman, Times, serif"
STATS = [("5", "Units"), ("45", "Contact hours"), ("11", "Lab experiments"), ("100", "BTL questions"),
         ("50", "Quiz MCQs"), ("3", "Problem sets"), ("90", "Autograded points"), ("8", "Projects"), ("12", "Research ideas")]
w, gap = 124, 9
cells = []
for i, (num, lab) in enumerate(STATS):
    x = 12 + i * (w + gap)
    cells.append(f"""<g class="c" style="animation-delay:{i * 0.15:.2f}s">
  <rect x="{x}" y="12" width="{w}" height="106" rx="12" fill="#0B1F4B" stroke="#C9A227" stroke-width="2"/>
  <text x="{x + w / 2}" y="68" text-anchor="middle" font-family="{F}" font-size="40" font-weight="bold" fill="#C9A227">{num}</text>
  <text x="{x + w / 2}" y="96" text-anchor="middle" font-family="{F}" font-size="15" fill="#FFFFFF">{lab}</text>
</g>""")
(OUT / "stats_animated.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="130" viewBox="0 0 1220 130">
<style>
 .c {{ animation: pop .7s cubic-bezier(.2,.9,.3,1.3) backwards; transform-box: fill-box; transform-origin: center; }}
 @keyframes pop {{ from {{ opacity: 0; transform: scale(.6) translateY(20px); }} to {{ opacity: 1; transform: scale(1) translateY(0); }} }}
</style>
{"".join(cells)}
</svg>""")

# ---------------------------------------------------------------- end-of-course skill outcome
STOPS = [("I", "Bandits"), ("II", "MDPs"), ("III", "Bellman"), ("IV", "Dynamic Prog."), ("V", "Monte Carlo"), ("VI*", "TD bridge")]
xs = [110 + i * 170 for i in range(len(STOPS))]
path = "M70 205 " + " ".join(f"L{x} 205" for x in xs) + " L1130 205"
nodes = "".join(f"""<g class="in" style="animation-delay:{0.3 + i * 0.3:.2f}s"><circle class="pulse" style="animation-delay:{i * 0.4:.1f}s" cx="{x}" cy="205" r="34" fill="#0B1F4B" stroke="#C9A227" stroke-width="3"/>
<text x="{x}" y="214" text-anchor="middle" font-family="{F}" font-size="22" font-weight="bold" fill="#C9A227">{u}</text>
<text x="{x}" y="262" text-anchor="middle" font-family="{F}" font-size="16" fill="#FFFFFF">{n}</text></g>""" for i, (x, (u, n)) in enumerate(zip(xs, STOPS)))
BARS = [("Model a decision problem as an MDP (states, actions, rewards, γ)", 92),
        ("Balance exploration and exploitation (ε-greedy, UCB, gradient bandits)", 88),
        ("Derive and solve Bellman equations by hand and in code", 85),
        ("Plan with policy / value iteration and judge convergence", 90),
        ("Learn from episodes with Monte Carlo; evaluate policies off-policy", 82),
        ("Ship tested, seeded, reproducible RL code with confidence intervals", 86)]
bars = "".join(f"""<g class="in" style="animation-delay:{2.4 + i * 0.25:.2f}s">
<text x="60" y="{352 + i * 52}" font-family="{F}" font-size="17" fill="#FFFFFF">{lab}</text>
<rect x="640" y="{336 + i * 52}" width="440" height="20" rx="10" fill="#FFFFFF" fill-opacity=".12"/>
<rect class="grow" style="animation-delay:{2.6 + i * 0.25:.2f}s" x="640" y="{336 + i * 52}" width="{4.4 * v:.0f}" height="20" rx="10" fill="url(#bar)"/>
<text x="1094" y="{352 + i * 52}" font-family="{F}" font-size="16" font-weight="bold" fill="#C9A227">{v}%</text></g>""" for i, (lab, v) in enumerate(BARS))
(OUT / "skill_outcome_animated.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="690" viewBox="0 0 1200 690">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1F4B"/><stop offset="1" stop-color="#1F3A7A"/></linearGradient>
 <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9A227"/><stop offset="1" stop-color="#F6EBC8"/></linearGradient>
 <radialGradient id="glow"><stop offset="0" stop-color="#F6EBC8" stop-opacity=".9"/><stop offset="1" stop-color="#C9A227" stop-opacity="0"/></radialGradient>
</defs>
<style>
 .in {{ animation: in .8s ease-out backwards; }}
 @keyframes in {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
 .grow {{ transform-box: fill-box; transform-origin: left center; animation: grow 1.6s cubic-bezier(.2,.8,.2,1) backwards; }}
 @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
 .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2s ease-in-out infinite; }}
 @keyframes pulse {{ 0%,100% {{ transform: scale(1); }} 50% {{ transform: scale(1.12); }} }}
 .trophy {{ transform-box: fill-box; transform-origin: center bottom; animation: bounce 2.4s ease-in-out infinite; }}
 @keyframes bounce {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
</style>
<rect width="1200" height="690" rx="18" fill="url(#bg)"/>
<g class="in"><rect x="30" y="24" width="200" height="62" rx="9" fill="#FFFFFF" stroke="#C9A227" stroke-width="2.5"/>
<image x="38" y="31" width="184" height="48" xlink:href="data:image/png;base64,{LOGO}"/>
<text x="252" y="52" font-family="{F}" font-size="30" font-weight="bold" fill="#FFFFFF">End-of-Course Skill Outcome</text>
<text x="252" y="80" font-family="{F}" font-size="17" fill="#C9A227">24UADPE315 Reinforcement Learning · from the bandit problem to job-ready RL engineer</text></g>
<path d="{path}" stroke="#C9A227" stroke-width="4" stroke-dasharray="10 8" fill="none" opacity=".7"/>
<circle r="9" fill="url(#glow)"><animateMotion dur="6s" repeatCount="indefinite" path="{path}"/></circle>
<circle r="4" fill="#FFFFFF"><animateMotion dur="6s" repeatCount="indefinite" path="{path}"/></circle>
{nodes}
<g class="in" style="animation-delay:2.1s"><g class="trophy"><circle cx="1130" cy="205" r="40" fill="#C9A227"/>
<text x="1130" y="217" text-anchor="middle" font-family="{F}" font-size="34" fill="#0B1F4B">🏆</text></g>
<text x="1130" y="268" text-anchor="middle" font-family="{F}" font-size="16" font-weight="bold" fill="#C9A227">Job-ready</text></g>
<text x="60" y="312" font-family="{F}" font-size="19" font-weight="bold" fill="#C9A227">Target competency at course exit (measured through CO attainment)</text>
{bars}
<text x="60" y="668" font-family="{F}" font-size="14" fill="#C8D2E8">* Unit VI (TD learning) is an optional bridge beyond the syllabus.</text>
</svg>""")
print("wrote stats and skill-outcome SVGs")


# ---------------------------------------------------------------- student journey (animated)
PHASES = [("Foundations", "Units I–II", "#3C5A96", 0, 2), ("Planning", "Units III–IV", "#C9A227", 2, 4),
          ("Learning from experience", "Unit V + bridge", "#B23A48", 4, 7)]
STEPS = [("Explore with bandits", "Exp 1–2 · ε-greedy, UCB", 4, "Student", "🎰"),
         ("Model problems as MDPs", "Exp 3–4 · returns, γ", 4, "Student", "🧩"),
         ("Derive Bellman equations", "Exp 5–6 · v_π, v*", 3, "Student", "📐"),
         ("Policy &amp; value iteration", "Exp 7–8 · FrozenLake", 5, "Student", "🗺️"),
         ("Monte Carlo control", "Exp 9 · Blackjack", 4, "Student", "🃏"),
         ("Off-policy evaluation", "Exp 10 · IS · ESS", 3, "Student", "⚖️"),
         ("Ship tested RL code", "PS1–3 · CI · portfolio", 5, "Student + Team", "🚀")]
FACE = {5: "😄", 4: "🙂", 3: "😐"}
x0, step = 105, 165
px = [x0 + i * step for i in range(len(STEPS))]
cy = lambda s: 470 - (s - 1) * 38          # score 1..5 -> y
band = ""
for i, (name, sub, col, a, b) in enumerate(PHASES):
    xa, xb = px[a] - 72, px[b - 1] + 72
    band += f"""<g class="in" style="animation-delay:{0.2 + i * 0.25:.2f}s">
<rect x="{xa}" y="112" width="{xb - xa}" height="40" rx="9" fill="{col}" fill-opacity=".9"/>
<text x="{(xa + xb) / 2}" y="138" text-anchor="middle" font-family="{F}" font-size="19" font-weight="bold" fill="{'#0B1F4B' if col == '#C9A227' else '#FFFFFF'}">{name} <tspan font-size="14" font-weight="normal">· {sub}</tspan></text></g>"""
cards = ""
for i, (x, (ttl, sub, sc, who, ic)) in enumerate(zip(px, STEPS)):
    col = next(c for _, _, c, a, b in PHASES if a <= i < b)
    words = ttl.split(); half = (len(words) + 1) // 2
    l1, l2 = " ".join(words[:half]), " ".join(words[half:])
    team = who != "Student"
    cards += f"""<g class="in" style="animation-delay:{0.9 + i * 0.18:.2f}s">
<rect x="{x - 74}" y="166" width="148" height="112" rx="10" fill="#FFFFFF" fill-opacity=".08" stroke="{col}" stroke-width="2"/>
<circle cx="{x - 52}" cy="188" r="15" fill="{col}"/><text x="{x - 52}" y="194" text-anchor="middle" font-family="{F}" font-size="16" font-weight="bold" fill="#FFFFFF">{i + 1}</text>
<text x="{x + 46}" y="197" text-anchor="middle" font-size="22">{ic}</text>
<text x="{x}" y="222" text-anchor="middle" font-family="{F}" font-size="15.5" font-weight="bold" fill="#FFFFFF">{l1}</text>
<text x="{x}" y="240" text-anchor="middle" font-family="{F}" font-size="15.5" font-weight="bold" fill="#FFFFFF">{l2}</text>
<text x="{x}" y="258" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#C8D2E8">{sub}</text>
<rect x="{x - (38 if team else 26)}" y="263" width="{76 if team else 52}" height="16" rx="8" fill="{'#2E7D32' if team else '#1F3A7A'}"/>
<text x="{x}" y="275" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#FFFFFF">{who}</text>
<line x1="{x}" y1="281" x2="{x}" y2="{cy(sc) - 20}" stroke="#C9A227" stroke-opacity=".35" stroke-dasharray="3 4"/></g>"""
pts = [(x, cy(s[2])) for x, s in zip(px, STEPS)]
curve = f"M{pts[0][0]} {pts[0][1]} " + " ".join(
    f"C{(a[0] + b[0]) / 2} {a[1]} {(a[0] + b[0]) / 2} {b[1]} {b[0]} {b[1]}" for a, b in zip(pts, pts[1:]))
area = curve + f" L{pts[-1][0]} 490 L{pts[0][0]} 490 Z"
grid = "".join(f"""<line x1="60" y1="{cy(s)}" x2="1170" y2="{cy(s)}" stroke="#FFFFFF" stroke-opacity=".08"/>
<text x="52" y="{cy(s) + 5}" text-anchor="end" font-family="{F}" font-size="13" fill="#8FA0C4">{s}</text>""" for s in (1, 2, 3, 4, 5))
faces = "".join(f"""<g class="pop" style="animation-delay:{2.6 + i * 0.22:.2f}s"><circle cx="{x}" cy="{y}" r="17" fill="#0B1F4B" stroke="#C9A227" stroke-width="2.5"/>
<text x="{x}" y="{y + 7}" text-anchor="middle" font-size="19">{FACE[s[2]]}</text></g>""" for i, ((x, y), s) in enumerate(zip(pts, STEPS)))
tips = "".join(f"""<g class="in" style="animation-delay:{3.8 + j * 0.2:.2f}s"><rect x="{px[i] - 78}" y="{cy(3) + 26}" width="156" height="34" rx="8" fill="#B23A48" fill-opacity=".9"/>
<text x="{px[i]}" y="{cy(3) + 41}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#FFFFFF">hardest step · support:</text>
<text x="{px[i]}" y="{cy(3) + 55}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#FFFFFF">{tip}</text></g>"""
    for j, (i, tip) in enumerate(((2, "worked examples + PS2"), (5, "hand calc + ESS check"))))
(OUT / "student_journey_animated.svg").write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="560" viewBox="0 0 1200 560">
<defs>
 <linearGradient id="jbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1F4B"/><stop offset="1" stop-color="#1F3A7A"/></linearGradient>
 <linearGradient id="jarea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9A227" stop-opacity=".45"/><stop offset="1" stop-color="#C9A227" stop-opacity="0"/></linearGradient>
 <linearGradient id="jline" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7FA3E0"/><stop offset=".45" stop-color="#C9A227"/><stop offset="1" stop-color="#F06A7A"/></linearGradient>
 <radialGradient id="jglow"><stop offset="0" stop-color="#FFF6D8"/><stop offset="1" stop-color="#C9A227" stop-opacity="0"/></radialGradient>
</defs>
<style>
 .in {{ animation: in .8s ease-out backwards; }}
 @keyframes in {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
 .pop {{ transform-box: fill-box; transform-origin: center; animation: pop .6s cubic-bezier(.2,.9,.3,1.4) backwards; }}
 @keyframes pop {{ from {{ opacity: 0; transform: scale(.2); }} to {{ opacity: 1; transform: scale(1); }} }}
 .draw {{ stroke-dasharray: 1600; stroke-dashoffset: 1600; animation: draw 2.4s 1.8s ease-out forwards; }}
 @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
 .fade {{ opacity: 0; animation: fade 1.5s 2.8s ease-out forwards; }}
 @keyframes fade {{ to {{ opacity: 1; }} }}
</style>
<rect width="1200" height="560" rx="18" fill="url(#jbg)"/>
<g class="in"><rect x="30" y="22" width="200" height="62" rx="9" fill="#FFFFFF" stroke="#C9A227" stroke-width="2.5"/>
<image x="38" y="29" width="184" height="48" xlink:href="data:image/png;base64,{LOGO}"/>
<text x="252" y="50" font-family="{F}" font-size="29" font-weight="bold" fill="#FFFFFF">Student Journey through 24UADPE315</text>
<text x="252" y="78" font-family="{F}" font-size="16" fill="#C9A227">Seven milestones · expected confidence at each step (1–5) · where we add extra support</text></g>
{band}
{cards}
{grid}
<text x="22" y="{cy(3)}" transform="rotate(-90 22 {cy(3)})" text-anchor="middle" font-family="{F}" font-size="13" fill="#8FA0C4">confidence</text>
<path class="fade" d="{area}" fill="url(#jarea)"/>
<path class="draw" d="{curve}" fill="none" stroke="url(#jline)" stroke-width="4" stroke-linecap="round"/>
<circle r="11" fill="url(#jglow)"><animateMotion dur="7s" begin="4.2s" repeatCount="indefinite" path="{curve}"/></circle>
<circle r="4" fill="#FFFFFF" opacity="0"><set attributeName="opacity" to="1" begin="4.2s"/><animateMotion dur="7s" begin="4.2s" repeatCount="indefinite" path="{curve}"/></circle>
{faces}
{tips}
<g class="in" style="animation-delay:4.4s"><text x="1170" y="540" text-anchor="end" font-family="{F}" font-size="13" fill="#C8D2E8">😄 confident · 🙂 comfortable · 😐 challenging — dips are planned for with worked examples, problem sets and office hours</text></g>
</svg>""")
print("wrote student journey SVG")


# ---------------------------------------------------------------- shared head for the big animated panels
def panel(w, h, title, subtitle, body, extra_defs=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
 <linearGradient id="pbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1F4B"/><stop offset="1" stop-color="#1F3A7A"/></linearGradient>
 <linearGradient id="pgold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9A227"/><stop offset="1" stop-color="#F6EBC8"/></linearGradient>
 <radialGradient id="pglow"><stop offset="0" stop-color="#FFF6D8"/><stop offset="1" stop-color="#C9A227" stop-opacity="0"/></radialGradient>
 <marker id="parr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#C9A227"/></marker>
 {extra_defs}
</defs>
<style>
 .in {{ animation: in .8s ease-out backwards; }}
 @keyframes in {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
 .pop {{ transform-box: fill-box; transform-origin: center; animation: pop .6s cubic-bezier(.2,.9,.3,1.4) backwards; }}
 @keyframes pop {{ from {{ opacity: 0; transform: scale(.2); }} to {{ opacity: 1; transform: scale(1); }} }}
 .draw {{ stroke-dasharray: 2400; stroke-dashoffset: 2400; animation: draw 3s ease-out forwards; }}
 @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
 .grow {{ transform-box: fill-box; transform-origin: left center; animation: grow 4s cubic-bezier(.3,.7,.3,1) backwards; }}
 @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
 .pulse {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.2s ease-in-out infinite; }}
 @keyframes pulse {{ 0%,100% {{ transform: scale(1); }} 50% {{ transform: scale(1.08); }} }}
 .march {{ stroke-dasharray: 6 6; animation: march 1.2s linear infinite; }}
 @keyframes march {{ to {{ stroke-dashoffset: -12; }} }}
</style>
<rect width="{w}" height="{h}" rx="18" fill="url(#pbg)"/>
<g class="in"><rect x="30" y="22" width="200" height="62" rx="9" fill="#FFFFFF" stroke="#C9A227" stroke-width="2.5"/>
<image x="38" y="29" width="184" height="48" xlink:href="data:image/png;base64,{LOGO}"/>
<text x="252" y="50" font-family="{F}" font-size="29" font-weight="bold" fill="#FFFFFF">{title}</text>
<text x="252" y="78" font-family="{F}" font-size="16" fill="#C9A227">{subtitle}</text></g>
{body}
</svg>"""


# ---------------------------------------------------------------- learning pathway (staircase)
UCOL = ["#3C5A96", "#0E7C86", "#C9A227", "#C05621", "#B23A48"]
PATH_UNITS = [("I", ("Bandits &amp;", "Exploration"), "COPE315.1", "Exp 1–2", "testbed · UCB · gradient"),
              ("II", ("Markov Decision", "Processes"), "COPE315.2", "Exp 3–4", "gridworld · robot"),
              ("III", ("Values &amp;", "Bellman"), "COPE315.3", "Exp 5–6", "v_π · v* · greedy π"),
              ("IV", ("Dynamic", "Programming"), "COPE315.4", "Exp 7–8", "FrozenLake · gambler"),
              ("V", ("Monte Carlo", "Methods"), "COPE315.5", "Exp 9–10", "Blackjack · IS")]
CW, CH = 150, 96
cx = [95 + i * 180 for i in range(5)]
ty = [392 - i * 60 for i in range(5)]
body = ""
# staircase connector + travelling dot
pth = f"M{cx[0] + CW / 2 - 4} {ty[0] + CH / 2}"
for i in range(4):
    xm = (cx[i] + CW / 2 + cx[i + 1] - CW / 2) / 2
    pth += f" L{xm} {ty[i] + CH / 2} L{xm} {ty[i + 1] + CH / 2} L{cx[i + 1] - CW / 2} {ty[i + 1] + CH / 2}"
TX, TY = 1100, 318
pth_end = pth + f" M{cx[4] + CW / 2} {ty[4] + CH / 2} L{TX - 62} {TY}"
body += f'<path class="draw" style="animation-delay:.6s" d="{pth}" fill="none" stroke="#C9A227" stroke-width="3.5" marker-end="url(#parr)"/>\n'
body += f'<path class="draw" style="animation-delay:3.3s" d="M{cx[4] + CW / 2} {ty[4] + CH / 2} C{cx[4] + CW / 2 + 70} {ty[4] + CH / 2} {TX - 120} {TY} {TX - 62} {TY}" fill="none" stroke="#C9A227" stroke-width="3.5" marker-end="url(#parr)"/>\n'
full = pth + f" C{cx[4] + CW / 2 + 70} {ty[4] + CH / 2} {TX - 120} {TY} {TX - 62} {TY}"
body += f'<circle r="12" fill="url(#pglow)"><animateMotion dur="7s" begin="3.6s" repeatCount="indefinite" path="{full}"/></circle>\n'
body += f'<circle r="4" fill="#FFFFFF" opacity="0"><set attributeName="opacity" to="1" begin="3.6s"/><animateMotion dur="7s" begin="3.6s" repeatCount="indefinite" path="{full}"/></circle>\n'
for i, (u, ttl, co, ex, exd) in enumerate(PATH_UNITS):
    x, y, c = cx[i], ty[i], UCOL[i]
    body += f"""<g class="in" style="animation-delay:{0.4 + i * 0.45:.2f}s">
<rect x="{x - CW / 2}" y="{y}" width="{CW}" height="{CH}" rx="12" fill="#0B1F4B" stroke="{c}" stroke-width="3"/>
<rect x="{x - CW / 2}" y="{y}" width="{CW}" height="8" rx="4" fill="{c}"/>
<circle class="pulse" style="animation-delay:{i * 0.35:.2f}s" cx="{x - CW / 2 + 24}" cy="{y + 34}" r="17" fill="{c}"/>
<text x="{x - CW / 2 + 24}" y="{y + 40}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="#FFFFFF">{u}</text>
<text x="{x - CW / 2 + 48}" y="{y + 31}" font-family="{F}" font-size="12" fill="#C9A227">UNIT {u} · 9 h</text>
<text x="{x - CW / 2 + 48}" y="{y + 47}" font-family="{F}" font-size="11.5" fill="#C8D2E8">{co}</text>
<text x="{x}" y="{y + 70}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="#FFFFFF">{ttl[0]}</text>
<text x="{x}" y="{y + 87}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="#FFFFFF">{ttl[1]}</text></g>
<g class="in" style="animation-delay:{0.7 + i * 0.45:.2f}s">
<line class="march" x1="{x}" y1="{y + CH + 2}" x2="{x}" y2="{y + CH + 16}" stroke="#F6EBC8" stroke-width="2"/>
<rect x="{x - CW / 2 + 6}" y="{y + CH + 18}" width="{CW - 12}" height="46" rx="9" fill="#F6EBC8"/>
<text x="{x}" y="{y + CH + 37}" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#0B1F4B">🧪 {ex}</text>
<text x="{x}" y="{y + CH + 55}" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#3F4A5A">{exd}</text></g>
"""
# bridge VI (optional, dashed)
bx, by, BW = 1000, 106, 184
body += f"""<path class="march" d="M{cx[4] + CW / 2} {ty[4] + 20} C{cx[4] + CW / 2 + 30} {ty[4] + 20} {bx - 120} {by + 40} {bx - BW / 2 - 4} {by + 40}" fill="none" stroke="#8FA0C4" stroke-width="2" marker-end="url(#parr)"/>
<g class="in" style="animation-delay:2.9s">
<rect x="{bx - BW / 2}" y="{by}" width="{BW}" height="82" rx="12" fill="#1F3A7A" stroke="#8FA0C4" stroke-width="2.5" stroke-dasharray="7 5"/>
<text x="{bx}" y="{by + 26}" text-anchor="middle" font-family="{F}" font-size="12" fill="#C9A227">BRIDGE UNIT VI · optional</text>
<text x="{bx}" y="{by + 48}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="#FFFFFF">TD · SARSA · Q-learning</text>
<text x="{bx}" y="{by + 68}" text-anchor="middle" font-family="{F}" font-size="12" fill="#C8D2E8">🧪 Exp 11 · cliff walking</text></g>
<path class="march" d="M{bx + 40} {by + 84} C{bx + 50} {by + 120} {TX - 10} {TY - 100} {TX} {TY - 62}" fill="none" stroke="#8FA0C4" stroke-width="2" marker-end="url(#parr)"/>
"""
# destination
body += f"""<g class="in" style="animation-delay:3.8s"><circle cx="{TX}" cy="{TY}" r="72" fill="#2E7D32" fill-opacity=".25"/>
<circle class="pulse" cx="{TX}" cy="{TY}" r="58" fill="#2E7D32" stroke="#C9A227" stroke-width="3"/>
<text x="{TX}" y="{TY - 8}" text-anchor="middle" font-size="34">🎓</text>
<text x="{TX}" y="{TY + 22}" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">Job-ready</text>
<text x="{TX}" y="{TY + 38}" text-anchor="middle" font-family="{F}" font-size="12" fill="#F6EBC8">RL skills</text>
<text x="{TX}" y="{TY + 92}" text-anchor="middle" font-family="{F}" font-size="13" fill="#F6EBC8">+ tested GitHub</text>
<text x="{TX}" y="{TY + 108}" text-anchor="middle" font-family="{F}" font-size="13" fill="#F6EBC8">portfolio</text></g>
<g class="in" style="animation-delay:4.2s"><text x="1170" y="590" text-anchor="end" font-family="{F}" font-size="13" fill="#C8D2E8">━ core pathway (45 h) · ┅ optional bridge · 🧪 lab experiments run alongside each unit</text></g>
"""
(OUT / "learning_pathway_animated.svg").write_text(panel(1200, 605, "Learning Pathway", "Five units climb from bandits to Monte Carlo · each unit paired with its experiments · optional TD bridge", body))

# ---------------------------------------------------------------- 15-week teaching plan
X0, WK = 52, 64.0                      # week k spans [X0+(k-1)WK, X0+k*WK]
wx = lambda k: X0 + (k - 0.5) * WK
BLOCKS = [("Unit I", "Bandits", ["bandits · ε-greedy", "UCB · gradient", "non-stationary"], "Exp 1–2"),
          ("Unit II", "MDPs", ["interface · rewards", "returns · Markov", "finite MDPs"], "Exp 3–4"),
          ("Unit III", "Bellman", ["value functions", "Bellman equations", "optimality"], "Exp 5–6"),
          ("Unit IV", "Dynamic Prog.", ["policy evaluation", "policy / value iter.", "async DP · GPI"], "Exp 7–8"),
          ("Unit V", "Monte Carlo", ["MC prediction", "control · ε-soft", "importance sampling"], "Exp 9–10")]
EVENTS = {3: ["📝", "🧩"], 5: ["🧮", "🧩"], 6: ["📝"], 7: ["🎯"], 9: ["📝", "🧩"], 10: ["🧮"], 11: ["🧩"],
          12: ["📝"], 13: ["🎯"], 14: ["🧮", "🧩"], 15: ["📝"]}
LABEL = {7: "CIA-1", 13: "CIA-2", 5: "PS1", 10: "PS2", 14: "PS3"}
body = ""
RY = 180
body += f"""<g class="in" style="animation-delay:.3s"><rect x="{X0}" y="{RY - 9}" width="{15 * WK}" height="18" rx="9" fill="#FFFFFF" fill-opacity=".1"/></g>
<rect class="grow" style="animation-delay:.6s" x="{X0}" y="{RY - 9}" width="{15 * WK}" height="18" rx="9" fill="url(#pgold)"/>
<circle r="10" fill="url(#pglow)"><animate attributeName="cx" from="{X0}" to="{X0 + 15 * WK}" dur="8s" begin="4.6s" repeatCount="indefinite"/><set attributeName="cy" to="{RY}"/></circle>"""
for k in range(1, 16):
    body += f"""<g class="pop" style="animation-delay:{0.6 + k * 0.22:.2f}s"><circle cx="{wx(k)}" cy="{RY}" r="13" fill="#0B1F4B" stroke="#C9A227" stroke-width="2"/>
<text x="{wx(k)}" y="{RY + 5}" text-anchor="middle" font-family="{F}" font-size="12.5" font-weight="bold" fill="#FFFFFF">{k}</text></g>"""
    for j, ic in enumerate(EVENTS.get(k, [])):
        body += f'<g class="pop" style="animation-delay:{1.2 + k * 0.22 + j * 0.1:.2f}s"><text x="{wx(k)}" y="{RY - 26 - j * 24}" text-anchor="middle" font-size="18">{ic}</text></g>'
    if k in LABEL:
        hi = k in (7, 13)
        body += f"""<g class="pop" style="animation-delay:{1.4 + k * 0.22:.2f}s"><rect x="{wx(k) - 23}" y="{RY + 18}" width="46" height="18" rx="9" fill="{'#B23A48' if hi else '#2E7D32'}"/>
<text x="{wx(k)}" y="{RY + 31}" text-anchor="middle" font-family="{F}" font-size="11.5" font-weight="bold" fill="#FFFFFF">{LABEL[k]}</text></g>"""
body += f'<text x="{X0}" y="{RY - 62}" font-family="{F}" font-size="13" fill="#8FA0C4">WEEK</text>'
for i, (u, name, topics, ex) in enumerate(BLOCKS):
    x, w, c, y = X0 + i * 3 * WK + 5, 3 * WK - 10, UCOL[i], 236
    body += f"""<g class="in" style="animation-delay:{1.0 + i * 0.4:.2f}s">
<path d="M{x + w / 2} {y - 4} l-8 -10 h16 z" fill="{c}"/>
<rect x="{x}" y="{y}" width="{w}" height="210" rx="12" fill="#0B1F4B" stroke="{c}" stroke-width="2.5"/>
<rect x="{x}" y="{y}" width="{w}" height="44" rx="12" fill="{c}"/><rect x="{x}" y="{y + 30}" width="{w}" height="14" fill="{c}"/>
<text x="{x + w / 2}" y="{y + 19}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#FFFFFF">Weeks {3 * i + 1}–{3 * i + 3} · {u}</text>
<text x="{x + w / 2}" y="{y + 37}" text-anchor="middle" font-family="{F}" font-size="17" font-weight="bold" fill="#FFFFFF">{name}</text>
{"".join(f'<text x="{x + 14}" y="{y + 70 + j * 22}" font-family="{F}" font-size="13.5" fill="#E6ECF8">▸ {tp}</text>' for j, tp in enumerate(topics))}
<rect x="{x + 12}" y="{y + 140}" width="{w - 24}" height="24" rx="12" fill="#F6EBC8"/>
<text x="{x + w / 2}" y="{y + 157}" text-anchor="middle" font-family="{F}" font-size="13" font-weight="bold" fill="#0B1F4B">🧪 {ex}</text>
<text x="{x + w / 2}" y="{y + 188}" text-anchor="middle" font-family="{F}" font-size="12" fill="#C9A227">📝 Assignment {i + 1} · week {3 * i + 3}</text></g>"""
ax = X0 + 15 * WK + 14
body += f"""<g class="in" style="animation-delay:3.2s">
<rect x="{ax}" y="{RY - 22}" width="{1172 - ax}" height="44" rx="10" fill="#B23A48"/>
<text x="{(ax + 1172) / 2}" y="{RY + 5}" text-anchor="middle" font-family="{F}" font-size="13" font-weight="bold" fill="#FFFFFF">After week 15</text>
<rect x="{ax}" y="236" width="{1172 - ax}" height="210" rx="12" fill="#0B1F4B" stroke="#B23A48" stroke-width="2.5"/>
<text x="{(ax + 1172) / 2}" y="270" text-anchor="middle" font-size="26">🏁</text>
<text x="{(ax + 1172) / 2}" y="300" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">End-semester</text>
<text x="{(ax + 1172) / 2}" y="318" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">theory exam</text>
<text x="{(ax + 1172) / 2}" y="338" text-anchor="middle" font-family="{F}" font-size="12" fill="#C8D2E8">60 → 30 marks</text>
<text x="{(ax + 1172) / 2}" y="378" text-anchor="middle" font-size="22">📋</text>
<text x="{(ax + 1172) / 2}" y="402" text-anchor="middle" font-family="{F}" font-size="13" fill="#FFFFFF">Course-exit</text>
<text x="{(ax + 1172) / 2}" y="419" text-anchor="middle" font-family="{F}" font-size="13" fill="#FFFFFF">survey → CO</text></g>"""
leg = [("📝", "assignment due"), ("🧩", "quiz"), ("🧮", "problem set due"), ("🎯", "CIA exam (25 marks)")]
body += f'<g class="in" style="animation-delay:3.8s"><rect x="40" y="470" width="1132" height="50" rx="10" fill="#FFFFFF" fill-opacity=".06"/>'
for i, (ic, lab) in enumerate(leg):
    body += f'<text x="{70 + i * 200}" y="501" font-size="18">{ic}</text><text x="{98 + i * 200}" y="500" font-family="{F}" font-size="14" fill="#E6ECF8">{lab}</text>'
body += f'<text x="1158" y="500" text-anchor="end" font-family="{F}" font-size="14" fill="#C9A227">3 lecture hours / week · 45 h + 45 h self-learning</text></g>'
(OUT / "teaching_plan_animated.svg").write_text(panel(1200, 540, "15-Week Teaching Plan", "Semester at a glance · units, experiments and every assessment on one timeline", body))
print("wrote pathway and teaching-plan SVGs")


# ---------------------------------------------------------------- syllabus mind-map (radial)
MC = (600, 440)
HUBS = [  # unit, title, hours/CO, hub centre, leaf side, topics
 ("I", "RL Primitives", (335, 600), "L", ["The RL problem &amp; its elements", "Limitations and scope", "n-armed bandits", "Non-stationary tracking", "UCB and gradient bandits"]),
 ("II", "Markov Decision Process", (335, 300), "L", ["Agent–environment interface", "Goals, rewards and returns", "Episodic &amp; continuing tasks", "Markov property", "Incremental action values"]),
 ("III", "Value Functions &amp; Bellman", (600, 238), "T", ["Policies &amp; value functions", "Bellman equations", "Optimal policies", "Optimal value functions"]),
 ("IV", "Dynamic Programming", (865, 300), "R", ["Iterative policy evaluation", "Policy improvement &amp; iteration", "Value iteration", "Asynchronous DP &amp; GPI"]),
 ("V", "Monte Carlo Methods", (865, 600), "R", ["MC prediction &amp; control", "Exploring starts &amp; ε-soft", "Importance sampling", "Off-policy MC control", "Applications of RL"]),
]
LW, LH = 200, 30
body, delay = "", 1.0
for i, (u, ttl, (hx, hy), side, tops) in enumerate(HUBS):
    c = UCOL[i]
    bpath = f"M{MC[0]} {MC[1]} C{(MC[0] + hx) / 2} {MC[1]} {(MC[0] + hx) / 2 if side != 'T' else hx} {hy if side != 'T' else (MC[1] + hy) / 2} {hx} {hy}"
    body += f'<path class="draw" style="animation-delay:{0.5 + i * 0.2:.2f}s" d="{bpath}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-opacity=".85"/>\n'
    body += f'<circle r="5" fill="#FFFFFF" opacity="0"><set attributeName="opacity" to=".9" begin="3s"/><animateMotion dur="{3 + i * 0.4:.1f}s" begin="3s" repeatCount="indefinite" path="{bpath}"/></circle>\n'
    n = len(tops)
    for j, tp in enumerate(tops):
        if side == "T":
            lx, ly = (485 if j % 2 == 0 else 715), 118 + (j // 2) * 44
            ax, ay = hx + (-60 if j % 2 == 0 else 60), hy - 22
            ex, ey = lx + (LW / 2 if j % 2 == 0 else -LW / 2), ly
        else:
            sgn = -1 if side == "L" else 1
            lx = hx + sgn * 215; ly = hy + (j - (n - 1) / 2) * 40
            ax, ay = hx + sgn * 95, hy
            ex, ey = lx - sgn * LW / 2, ly
        d = delay + 1.2 + j * 0.12
        body += f"""<g class="in" style="animation-delay:{d:.2f}s"><path d="M{ax} {ay} C{(ax + ex) / 2} {ay} {(ax + ex) / 2} {ey} {ex} {ey}" fill="none" stroke="{c}" stroke-width="2.5" stroke-opacity=".8"/>
<rect x="{lx - LW / 2}" y="{ly - LH / 2}" width="{LW}" height="{LH}" rx="15" fill="#F6EBC8"/>
<rect x="{lx - LW / 2}" y="{ly - LH / 2}" width="8" height="{LH}" rx="4" fill="{c}"/>
<text x="{lx + 4}" y="{ly + 5}" text-anchor="middle" font-family="{F}" font-size="13.5" fill="#0B1F4B">{tp}</text></g>
"""
    delay += 0.35
    body += f"""<g class="pop" style="animation-delay:{1.0 + i * 0.25:.2f}s">
<rect x="{hx - 95}" y="{hy - 31}" width="190" height="62" rx="14" fill="{c}" stroke="#FFFFFF" stroke-opacity=".6" stroke-width="2"/>
<text x="{hx}" y="{hy - 9}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#FFFFFF" fill-opacity=".9">UNIT {u} · 9 h · CO{i + 1}</text>
<text x="{hx}" y="{hy + 14}" text-anchor="middle" font-family="{F}" font-size="{15 if len(ttl) < 22 else 14}" font-weight="bold" fill="#FFFFFF">{ttl}</text></g>
"""
body += f"""<g class="pop" style="animation-delay:.2s"><circle cx="{MC[0]}" cy="{MC[1]}" r="104" fill="#C9A227" fill-opacity=".15"><animate attributeName="r" values="96;112;96" dur="3s" repeatCount="indefinite"/></circle>
<circle cx="{MC[0]}" cy="{MC[1]}" r="86" fill="#0B1F4B" stroke="#C9A227" stroke-width="4"/>
<text x="{MC[0]}" y="{MC[1] - 18}" text-anchor="middle" font-size="28">🤖</text>
<text x="{MC[0]}" y="{MC[1] + 12}" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Reinforcement</text>
<text x="{MC[0]}" y="{MC[1] + 32}" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Learning</text>
<text x="{MC[0]}" y="{MC[1] + 52}" text-anchor="middle" font-family="{F}" font-size="13" fill="#C9A227">24UADPE315</text></g>
<g class="in" style="animation-delay:4.2s"><text x="1170" y="745" text-anchor="end" font-family="{F}" font-size="13" fill="#C8D2E8">5 units · 9 hours each · 45 contact hours · one course outcome per unit</text></g>
"""
(OUT / "syllabus_mindmap_animated.svg").write_text(panel(1200, 765, "Syllabus Mind-Map", "Every topic of the official syllabus, grouped by unit and course outcome", body))
print("wrote syllabus mind-map SVG")


# ---------------------------------------------------------------- assessment scheme (animated donut)
import math
SEG = [("CIA Exam", "Progressive theory", 50, "#3C5A96", "🎯",
        ["CIA-1 (wk 7) 25 + CIA-2 (wk 13) 25", "R&amp;U 16 · Apply–Create 34 marks", "Units I–V, one CO per unit"]),
       ("Capstone", "Progressive theory", 20, "#C9A227", "🛠️",
        ["Model 1: assignments, Units I–III", "Model 2: presentation / PBL, Units IV–V", "5 × 20 = 100, scaled to 20"]),
       ("End Theory Assessment", "End semester · 2.5 h", 30, "#B23A48", "🏁",
        ["5 questions × 12 marks = 60", "one question per unit", "scaled to 30"])]
DX, DY, R = 300, 318, 150
C = 2 * math.pi * R
body = f'<circle cx="{DX}" cy="{DY}" r="{R}" fill="none" stroke="#FFFFFF" stroke-opacity=".08" stroke-width="58"/>\n'
start = 0.0
for i, (nm, sub, m, col, ic, lines) in enumerate(SEG):
    L = C * m / 100 - 4
    b = 0.6 + i * 0.7
    body += f"""<circle cx="{DX}" cy="{DY}" r="{R}" fill="none" stroke="{col}" stroke-width="58" transform="rotate({-90 + start * 3.6} {DX} {DY})" stroke-dasharray="0 {C:.1f}">
<animate attributeName="stroke-dasharray" from="0 {C:.1f}" to="{L:.1f} {C:.1f}" dur=".8s" begin="{b:.1f}s" fill="freeze"/></circle>\n"""
    mid = math.radians(-90 + (start + m / 2) * 3.6)
    lx, ly = DX + (R + 58) * math.cos(mid), DY + (R + 58) * math.sin(mid)
    body += f"""<g class="pop" style="animation-delay:{b + .7:.1f}s"><circle cx="{lx:.0f}" cy="{ly:.0f}" r="27" fill="#0B1F4B" stroke="{col}" stroke-width="3"/>
<text x="{lx:.0f}" y="{ly + 6:.0f}" text-anchor="middle" font-family="{F}" font-size="17" font-weight="bold" fill="#FFFFFF">{m}%</text></g>\n"""
    y, num = 122 + i * 124, ("#8FB1EA" if i == 0 else col)
    body += f"""<g class="in" style="animation-delay:{b + .4:.1f}s">
<rect x="560" y="{y}" width="610" height="114" rx="14" fill="#FFFFFF" fill-opacity=".06" stroke="{col}" stroke-width="2"/>
<rect x="560" y="{y}" width="10" height="114" rx="5" fill="{col}"/>
<text x="600" y="{y + 40}" text-anchor="middle" font-size="26">{ic}</text>
<text x="630" y="{y + 30}" font-family="{F}" font-size="21" font-weight="bold" fill="#FFFFFF">{nm}</text>
<text x="630" y="{y + 50}" font-family="{F}" font-size="14" fill="#C9A227">{sub}</text>
{"".join(f'<text x="630" y="{y + 70 + j * 18}" font-family="{F}" font-size="14" fill="#E6ECF8">▸ {ln}</text>' for j, ln in enumerate(lines))}
<text x="1110" y="{y + 66}" text-anchor="middle" font-family="{F}" font-size="50" font-weight="bold" fill="{num}">{m}</text>
<text x="1110" y="{y + 90}" text-anchor="middle" font-family="{F}" font-size="14" fill="#C8D2E8">marks</text></g>\n"""
    start += m
body += f"""<g class="pop" style="animation-delay:.3s"><circle cx="{DX}" cy="{DY}" r="104" fill="#0B1F4B" stroke="#C9A227" stroke-width="2" stroke-opacity=".6"/>
<text x="{DX}" y="{DY - 10}" text-anchor="middle" font-family="{F}" font-size="58" font-weight="bold" fill="#C9A227">100</text>
<text x="{DX}" y="{DY + 22}" text-anchor="middle" font-family="{F}" font-size="18" fill="#FFFFFF">total marks</text>
<text x="{DX}" y="{DY + 46}" text-anchor="middle" font-family="{F}" font-size="13" fill="#C8D2E8">3 credits · theory</text></g>
<g class="in" style="animation-delay:3s">
<rect x="560" y="502" width="610" height="34" rx="17" fill="#FFFFFF" fill-opacity=".06"/>
<rect class="grow" style="animation-delay:3.2s" x="564" y="506" width="{602 * .7:.0f}" height="26" rx="13" fill="#3C5A96"/>
<rect class="grow" style="animation-delay:3.6s" x="{564 + 602 * .7:.0f}" y="506" width="{602 * .3:.0f}" height="26" rx="13" fill="#B23A48"/>
<text x="{564 + 301 * .7:.0f}" y="524" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">Progressive (continuous) 70</text>
<text x="{564 + 602 * .7 + 301 * .3:.0f}" y="524" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">End semester 30</text>
<text x="{DX}" y="546" text-anchor="middle" font-family="{F}" font-size="13" fill="#C8D2E8">CO attainment: direct 80 % + exit survey 20 %</text></g>
"""
(OUT / "assessment_scheme_animated.svg").write_text(panel(1200, 560, "Assessment Scheme · 100 Marks",
    "Progressive theory (CIA + Capstone) and end-semester theory, as in the official syllabus", body))
print("wrote assessment SVG")


# ---------------------------------------------------------------- AI vs ML vs DL vs RL (nested map + one example four ways)
CA, CM, CD, CR, CX = "#3C5A96", "#0E7C86", "#6B46C1", "#C9A227", "#B23A48"
body = f"""
<g class="pop" style="animation-delay:.2s"><rect x="30" y="112" width="440" height="596" rx="26" fill="{CA}" fill-opacity=".22" stroke="{CA}" stroke-width="3"/>
<text x="250" y="142" text-anchor="middle" font-family="{F}" font-size="21" font-weight="bold" fill="#FFFFFF">Artificial Intelligence</text>
<text x="250" y="161" text-anchor="middle" font-family="{F}" font-size="13" fill="#C8D2E8">machines that act intelligently — rules or learning</text></g>
<g class="pop" style="animation-delay:.6s"><ellipse cx="250" cy="420" rx="205" ry="232" fill="{CM}" fill-opacity=".22" stroke="{CM}" stroke-width="3"/>
<text x="250" y="222" text-anchor="middle" font-family="{F}" font-size="20" font-weight="bold" fill="#FFFFFF">Machine Learning</text>
<text x="250" y="241" text-anchor="middle" font-family="{F}" font-size="13" fill="#C8D2E8">learns patterns from data</text>
<rect x="160" y="252" width="180" height="22" rx="11" fill="#FFFFFF" fill-opacity=".9"/><text x="250" y="267" text-anchor="middle" font-family="{F}" font-size="12" fill="#0B1F4B">spam filter · credit scoring</text></g>
<g class="pop" style="animation-delay:1.0s"><circle cx="182" cy="448" r="112" fill="{CD}" fill-opacity=".35" stroke="{CD}" stroke-width="3"/>
<text x="140" y="398" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Deep</text>
<text x="140" y="418" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Learning</text>
<text x="132" y="440" text-anchor="middle" font-family="{F}" font-size="12" fill="#E6ECF8">neural nets learn</text>
<text x="132" y="455" text-anchor="middle" font-family="{F}" font-size="12" fill="#E6ECF8">their own features</text>
<text x="128" y="488" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#F6EBC8">face ID · LLMs</text></g>
<g class="pop" style="animation-delay:1.4s"><circle cx="318" cy="448" r="112" fill="{CR}" fill-opacity=".35" stroke="{CR}" stroke-width="3"/>
<text x="362" y="398" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Reinforcement</text>
<text x="362" y="418" text-anchor="middle" font-family="{F}" font-size="18" font-weight="bold" fill="#FFFFFF">Learning</text>
<text x="368" y="440" text-anchor="middle" font-family="{F}" font-size="12" fill="#E6ECF8">learns by trial and</text>
<text x="368" y="455" text-anchor="middle" font-family="{F}" font-size="12" fill="#E6ECF8">error from reward</text>
<text x="372" y="488" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#F6EBC8">robots · ad bidding</text></g>
<g class="pop" style="animation-delay:1.9s"><rect x="205" y="508" width="90" height="48" rx="10" fill="#0B1F4B" stroke="#FFFFFF" stroke-width="1.5"/>
<text x="250" y="527" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="#FFFFFF">Deep RL</text>
<text x="250" y="545" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#F6EBC8">AlphaGo · DQN</text></g>
<g class="in" style="animation-delay:2.2s"><rect x="105" y="672" width="290" height="24" rx="12" fill="#FFFFFF" fill-opacity=".9"/>
<text x="250" y="689" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#0B1F4B">rule-based AI: expert systems · chess rules · A* search</text></g>
<g class="in" style="animation-delay:2.2s"><text x="250" y="600" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#C8D2E8">this course: the RL circle</text>
<text x="250" y="616" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#C8D2E8">(tabular methods, Units I–V)</text></g>
<text x="835" y="128" text-anchor="middle" font-family="{F}" font-size="17" font-weight="bold" fill="#C9A227">One task, four ways: “should the self-driving car brake?”</text>
"""
ROWS = [("AI", "rules", CA, "Knowledge is written by engineers",
         ("🚦 Input", "traffic light = red", "distance = 12 m"), ("📜 Hand-written rule", "IF red AND distance &lt; 20 m", "THEN brake"), ("🛑 Output", "brake", "no learning")),
        ("ML", "supervised", CM, "Learns from 10,000 labelled examples",
         ("📊 Features", "speed · distance · light", "label: brake / go"), ("🌳 Trained model", "decision tree /", "logistic regression"), ("✅ Output", "brake: yes", "confidence 0.94")),
        ("DL", "deep", CD, "Learns its own features from raw pixels",
         ("📷 Raw camera", "1280 × 720 pixels", "+ labelled drives"), ("🧠 CNN layers", "edges → lights → cars", "millions of weights"), ("🎯 Output", "brake 0.97", "steer −4°")),
        ("RL", "reinforcement", CR, "No answers given — learns from consequences", None, None, None)]
for k, (tag, sub, col, line, a, b, c) in enumerate(ROWS):
    y = 142 + k * 141
    d = 0.8 + k * 0.6
    body += f"""<g class="in" style="animation-delay:{d:.1f}s">
<rect x="496" y="{y}" width="678" height="130" rx="14" fill="#FFFFFF" fill-opacity=".05" stroke="{col}" stroke-width="2"/>
<rect x="508" y="{y + 10}" width="66" height="26" rx="13" fill="{col}"/>
<text x="541" y="{y + 28}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="{'#0B1F4B' if col == CR else '#FFFFFF'}">{tag}</text>
<text x="584" y="{y + 28}" font-family="{F}" font-size="15" fill="#FFFFFF"><tspan font-weight="bold">{line}</tspan> <tspan fill="#C8D2E8" font-size="12.5">· {sub}</tspan></text></g>
"""
    if a:
        boxes = [(510, 190, a), (744, 210, b), (998, 164, c)]
        for j, (bx, bw, (h, l1, l2)) in enumerate(boxes):
            body += f"""<g class="pop" style="animation-delay:{d + .3 + j * .25:.2f}s">
<rect x="{bx}" y="{y + 46}" width="{bw}" height="72" rx="10" fill="#0B1F4B" stroke="{col}" stroke-width="1.8"/>
<text x="{bx + bw / 2}" y="{y + 67}" text-anchor="middle" font-family="{F}" font-size="14" font-weight="bold" fill="{col if col != CA else '#8FB1EA'}">{h}</text>
<text x="{bx + bw / 2}" y="{y + 87}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#E6ECF8">{l1}</text>
<text x="{bx + bw / 2}" y="{y + 104}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#C8D2E8">{l2}</text></g>
"""
        for x1, x2 in ((700, 744), (954, 998)):
            body += f"""<line x1="{x1}" y1="{y + 82}" x2="{x2 - 4}" y2="{y + 82}" stroke="{col}" stroke-width="2.5" marker-end="url(#parr)"/>
<circle r="4" fill="#FFFFFF"><animateMotion dur="1.6s" begin="{d + 1:.1f}s" repeatCount="indefinite" path="M{x1} {y + 82} L{x2 - 6} {y + 82}"/></circle>
"""
    else:   # RL loop: agent <-> environment
        ax0, ex0 = 512, 812
        body += f"""<g class="pop" style="animation-delay:{d + .3:.1f}s">
<rect x="{ax0}" y="{y + 50}" width="150" height="66" rx="12" fill="#0B1F4B" stroke="{col}" stroke-width="2"/>
<text x="{ax0 + 75}" y="{y + 74}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="{col}">🚗 Agent</text>
<text x="{ax0 + 75}" y="{y + 94}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#E6ECF8">policy π(a | s)</text>
<text x="{ax0 + 75}" y="{y + 109}" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#C8D2E8">values Q(s, a)</text></g>
<g class="pop" style="animation-delay:{d + .55:.1f}s">
<rect x="{ex0}" y="{y + 50}" width="150" height="66" rx="12" fill="#0B1F4B" stroke="{col}" stroke-width="2"/>
<text x="{ex0 + 75}" y="{y + 74}" text-anchor="middle" font-family="{F}" font-size="15" font-weight="bold" fill="{col}">🛣️ Environment</text>
<text x="{ex0 + 75}" y="{y + 94}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#E6ECF8">driving simulator</text>
<text x="{ex0 + 75}" y="{y + 109}" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#C8D2E8">road · cars · lights</text></g>
"""
        top = f"M{ax0 + 150} {y + 64} C{ax0 + 200} {y + 58} {ex0 - 50} {y + 58} {ex0} {y + 64}"
        bot = f"M{ex0} {y + 104} C{ex0 - 50} {y + 128} {ax0 + 200} {y + 128} {ax0 + 150} {y + 104}"
        body += f"""<path d="{top}" fill="none" stroke="{col}" stroke-width="2.5" marker-end="url(#parr)"/>
<path d="{bot}" fill="none" stroke="#F06A7A" stroke-width="2.5" marker-end="url(#parr)"/>
<text x="{(ax0 + ex0 + 150) / 2}" y="{y + 54}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#F6EBC8">action aₜ: brake / steer / go</text>
<text x="{(ax0 + ex0 + 150) / 2}" y="{y + 88}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#FFFFFF">state sₜ₊₁ · reward rₜ₊₁</text>
<text x="{(ax0 + ex0 + 150) / 2}" y="{y + 104}" text-anchor="middle" font-family="{F}" font-size="11.5" fill="#F06A7A">+1 progress · −100 crash</text>
<circle r="5" fill="#F6EBC8"><animateMotion dur="2.4s" begin="{d + 1:.1f}s" repeatCount="indefinite" path="{top} L{ex0} {y + 104} {bot[bot.index('C'):]} L{ax0 + 150} {y + 64}"/></circle>
<g class="pop" style="animation-delay:{d + .9:.1f}s"><rect x="985" y="{y + 50}" width="177" height="66" rx="12" fill="{col}"/>
<text x="1073" y="{y + 72}" text-anchor="middle" font-family="{F}" font-size="13.5" font-weight="bold" fill="#0B1F4B">after many episodes</text>
<text x="1073" y="{y + 90}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#0B1F4B">learns when to brake</text>
<text x="1073" y="{y + 107}" text-anchor="middle" font-family="{F}" font-size="12.5" fill="#0B1F4B">to maximise Σ reward</text></g>
"""
body += f"""<g class="in" style="animation-delay:3.6s"><rect x="496" y="708" width="678" height="0"/>
<text x="1174" y="728" text-anchor="end" font-family="{F}" font-size="13" fill="#C8D2E8">AI ⊃ ML ⊃ {{DL, RL}} · Deep RL = deep networks inside an RL agent · rules → examples → raw data → reward</text></g>"""
(OUT / "ai_ml_dl_rl_animated.svg").write_text(panel(1200, 745, "AI vs ML vs DL vs RL",
    "How the four fields nest — and one driving decision solved by each of them", body))
print("wrote AI/ML/DL/RL SVG")


print("wrote banner, course professor, three-layer and 5 unit diagrams to", OUT)

# AlgoProfessor letterhead style: ivory paper, gold waves and 3D blocks (tools/letterhead_style.py)
from letterhead_style import restyle_dir  # noqa: E402

restyle_dir(OUT)
