# Contributing to the 24UADPE315 Reinforcement Learning course pack

Thank you for helping improve this course. Students, teaching assistants and colleagues at other institutions are all welcome.

## Reporting an error or suggesting an improvement
Use **Issues → New issue** and pick a form:

| Form | Use it for |
|---|---|
| 📄 **Content error** | A mistake in notes, slides, the lab manual, a worked example, quiz key or figure |
| 🐞 **Code bug** | A notebook, script, `rlcourse` function, test or autograder that fails or gives a wrong result |
| 💡 **Suggestion** | A new example, exercise, experiment, figure or explanation |

Please give the file, page or slide number, what is wrong, and what you expected. A first-time error report that is confirmed is acknowledged in the changelog.

> 🔒 **Never post** CIA or exam questions, answer keys or problem-set solutions in an issue or pull request. Send those privately to the course professor.

## Making a change yourself (pull requests)
1. Fork the repository and create a branch: `git checkout -b fix/unit3-bellman-typo`.
2. Edit the **source**, not the compiled output: LaTeX in `*/src/` or the generators in `tools/`, notebook scripts in `06_Notebooks/scripts/`, slides in `tools/build_ppts.js` and `tools/ppt_*.js`.
3. Rebuild what you changed (`./build.sh` rebuilds everything) and run the checks:
   ```bash
   pip install -e ".[dev]"
   python -m pytest                                  # reference code
   PS_REFERENCE=1 python -m pytest 18_Problem_Sets   # autograder tests
   python tools/validate.py                          # course-pack checks (must stay all-green)
   ```
4. Open a pull request using the template; CI must pass before it is merged.

## Style
- Documents: Times New Roman, navy-and-gold palette, the shared styles in `common/`. Every unit keeps the Foundation · Application · Production structure.
- Mathematics: the notation of Sutton & Barto (2nd ed.) — see the notation guide in `20_Cheat_Sheet/`.
- Code: Python 3.10+, NumPy, fixed random seeds, type hints and a test for every new function in `rlcourse/`.
- Write in your own words and cite sources; do not copy textbook passages.

## Licence of contributions
By contributing you agree that content is released under [CC BY 4.0](LICENSE-CONTENT.md) and code under the [MIT licence](LICENSE), as for the rest of the repository.
