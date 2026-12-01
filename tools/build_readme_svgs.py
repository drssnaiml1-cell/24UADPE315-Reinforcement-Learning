"""Build the animated SVG cards used in README.md (self-hosted, so GitHub always renders them).
Usage (repo root): python tools/build_readme_svgs.py  ->  docs/assets/banner.svg, docs/assets/course_professor.svg"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "assets"
OUT.mkdir(parents=True, exist_ok=True)
LOGO = base64.b64encode((ROOT / "common" / "sanjivani_logo.png").read_bytes()).decode()
FONT = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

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
print("wrote", OUT / "banner.svg", OUT / "course_professor.svg")
