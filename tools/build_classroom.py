"""Generate .github/classroom/autograding.json: one GitHub Classroom test per autograder test function,
with the points written in each test's name (e.g. test_ucb_worked_example_4pts -> 4 points)."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
tests = []
for n in (1, 2, 3):
    src = (ROOT / f"18_Problem_Sets/ps{n}/test_ps{n}.py").read_text()
    for name, pts in re.findall(r"^def (test_\w+?_(\d+)pts)\(", src, re.M):
        tests.append({"name": f"PS{n} · {name.replace('test_', '').rsplit('_', 1)[0].replace('_', ' ')}",
                      "setup": "pip install -q numpy pytest",
                      "run": f"PS_STRICT=1 python -m pytest -q 18_Problem_Sets/ps{n}/test_ps{n}.py::{name}",
                      "input": "", "output": "", "comparison": "included", "timeout": 5, "points": int(pts)})
out = ROOT / ".github/classroom/autograding.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({"tests": tests}, indent=2))
print(f"{len(tests)} tests, {sum(t['points'] for t in tests)} points ->", out)
