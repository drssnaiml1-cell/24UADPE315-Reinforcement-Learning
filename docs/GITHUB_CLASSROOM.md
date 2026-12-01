# Running the problem sets on GitHub Classroom

GitHub Classroom gives every student a **private copy** of an assignment repository and grades each push automatically with the tests in this course pack — similar to the autograders used by leading university courses.

## One-time setup (course professor)
1. Create a classroom at <https://classroom.github.com> and link it to your GitHub organisation (or create a free organisation for the course).
2. Create a **template repository** for each problem set containing:
   - `18_Problem_Sets/conftest.py`, `18_Problem_Sets/psN/` (starter file and `test_psN.py`),
   - the `rlcourse/` folder (needed only for PS2's test environments) and `pyproject.toml`,
   - `.github/classroom/autograding.json` from this repository (delete the entries for the other problem sets).
3. In Classroom, choose **New assignment → Individual**, select the template repository, keep the repository **private**, and enable **autograding**. Classroom reads `autograding.json`: one test per autograder function, worth the points shown in its name (30 points per problem set).
4. Set the deadline from the lesson plan (PS1 end of Week 5, PS2 end of Week 10, PS3 end of Week 14).

## How grading works
- Each test runs with `PS_STRICT=1`, so a function that is still `NotImplementedError` **fails** (in normal local runs it is only *skipped*).
- Students see the points per test on every push and may resubmit until the deadline.
- The written part (Part A) is submitted as a PDF in the same repository (`written.pdf`) and marked by hand with the private solutions.

## Checking the tests yourself
```bash
PS_REFERENCE=1 PS_STRICT=1 python -m pytest 18_Problem_Sets     # all 15 tests pass against the reference
PS_STRICT=1 python -m pytest 18_Problem_Sets                     # blank starter code: tests fail (0 points)
python tools/build_classroom.py                                  # regenerate autograding.json after editing tests
```

## Academic integrity
Student repositories must remain private (see `docs/COURSE_POLICIES.md`). Do not place the written solutions (`18_Problem_Sets/solutions/`, git-ignored) in any template repository.
