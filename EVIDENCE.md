# Coursework evidence

## 1. Starting point and Git review

28eca727310f91404e749d4e356c41365f172c3e
- Reused lab files, tests and examples: `calculator.py`, `test_calculator.py`, `batch_calculator.py`, `batch_runner.py`, `data/normal.csv`, and `data/mixed.csv` from the lab/starter pack (`CircleArea` baseline fixed before starting coursework).
- Feature branch and PR: `coursework` branch; PR URL `[paste PR URL]` and saved file in `evidence/[your saved PR pdf/png filename]`.
- Self-review: Checked the branch diff across commits on `coursework` to confirm `calculator.py` imports cleanly without running an interactive prompt, no temporary/debug edits remain in source files, and expected outputs (`results.csv`, `mixed-results.csv`, and `evidence/` logs) are present.

## 2. Test failure, diagnosis and fix

- Requirement and retained test: Batch calculation contract (`R1`–`R3`), retained in `test_batch_calculator.py` (`test_process_calculation_valid_operations` and prior `test_process_calculation_add`).
- Expected result and actual failure: `process_calculation("add", "4", "6")` was expected to return `("OK", 10.0, "")` (or `10`), but initially raised `NotImplementedError: Complete process_calculation for the coursework` because the function body was unimplemented.
- Before/fix commits: Before commit `e538b3e`; fix commit `ead588c` (with expanded test/batch capture commit `fee3b57`).
- Failing/passing local runs: Failing run via `python3 -m pytest -v > evidence/local-before.txt 2>&1` (1 failed, 7 passed, saved in `evidence/local-before.txt`); passing runs via `python3 -m pytest -v > evidence/local-after.txt 2>&1` (8 passed initially, then 13 passed after expanding tests, saved in `evidence/local-after.txt`).
- Failing/passing CI runs: Failing run #20 on `e538b3e` (`https://github.com/jesusc08/calculator/actions/runs/47534198248`, saved in `evidence/ci-before.txt` and `evidence/ci-before.pdf` / `evidence/ci-before.png`); passing run #21 on `ead588c` (`[paste full run #21 URL]`, saved in `evidence/ci-after.txt` and `evidence/ci-after.pdf` / `evidence/ci-after.png`).
- CI diagnosis: Triggered by `push` on `coursework` running on `ubuntu-latest` in job `tests`; failed during the `pytest` step with exit code 1 and `NotImplementedError: Complete process_calculation for the coursework` in `batch_calculator.py`.
- Cause and implementation fix: Implemented `process_calculation(operation, a_text, b_text)` in `batch_calculator.py` to strip whitespace, validate operations (`add`, `subtract`, `multiply`, `divide` case-sensitively) and numeric inputs, enforce error priority (`UNKNOWN_OPERATION`, then `INVALID_NUMBER`, then `DIVISION_BY_ZERO`), and call the lab functions from `calculator.py`.

## 3. Repeatable checks and local hook

- Common check script: `./scripts/check.sh`, invoked locally (`./scripts/check.sh`) and in `.github/workflows/ci.yml` (`run: ./scripts/check.sh`).
- Prerequisites and hook installation: Make `scripts/check.sh` and `hooks/pre-commit` executable (`chmod +x`), copy `hooks/pre-commit` to `.git/hooks/pre-commit` (`chmod +x .git/hooks/pre-commit`), and ensure `pytest` is available in the Python environment (see `README.txt`).
- Blocked commit attempt: Base commit in `evidence/hook-base-commit.txt`; attempting `git commit -m "Test blocked commit"` with `test_batch_calculator.py` staged triggered `hooks/pre-commit` -> `./scripts/check.sh`, which exited with an error and aborted the commit without creating a new commit hash (recorded in `evidence/hook-blocked.txt`). Note: in the initial hook test, `PATH` in the hook environment resolved `/usr/bin/python3` (`No module named pytest`), so `scripts/check.sh` was updated to prefer `/opt/python-venv/sccm-4910/bin/python3` when present and fall back to `python3` on `PATH`.
- Permitted commit after the fix: After restoring passing tests and updating `scripts/check.sh`, `git commit` passed `./scripts/check.sh` and produced commit hash `[paste hash from evidence/hook-commit.txt]` (saved in `evidence/hook-commit.txt`).
- Hook limitations and independent CI checks: Local git hooks only run on the developer machine where `.git/hooks/pre-commit` is installed and can be bypassed with `git commit --no-verify` or environment differences, so `.github/workflows/ci.yml` independently runs `./scripts/check.sh` on `push` and `pull_request` events in a clean runner environment.

## 4. Native and container batch runs

- Native normal/mixed runs: `python3 batch_runner.py data/normal.csv results.csv` (`results.csv`) and `python3 batch_runner.py data/mixed.csv mixed-results.csv` (`mixed-results.csv`), plus `python3 batch_runner.py data/mixed.csv mixed-results.csv > evidence/summary.txt 2> evidence/errors.txt` (`evidence/summary.txt` and `evidence/errors.txt`).
- Container build/run commands and image tag: `[add Dockerfile/image tag and docker build / docker run commands once built, or reference README.txt]`.
- Input/output transfer: `[explain how CSV inputs enter the container and output CSVs/logs are written or mounted out]`.
- Mixed-run interpretation: On `data/mixed.csv` (8 records), 4 succeeded and 4 failed with `DIVISION_BY_ZERO` (Record 2), `UNKNOWN_OPERATION` (Record 4), and `INVALID_NUMBER` (Records 5 and 8), while valid records still completed and produced output rows.
- Python version and Docker environment: Python 3.12.3 in `/opt/python-venv/sccm-4910/bin/python3` on Linux VDI (`sccm-4910`), Python 3.11 in GitHub Actions (`ubuntu-latest`); Docker `[add Docker version/host details]`.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: `[add commit hash, CI run URL, and saved evidence file once Docker CI step is added and run]`.
- Test gate, image build and smoke-test outcomes: `[record test gate, docker build, and container CSV smoke-test results]`.
- Smoke fixture and expected-output check: `[list fixture path(s) and what the smoke check asserts]`.
- Failure handling: `[explain why a failing test gate prevents image build/smoke pass and how unexpected output or non-zero exit fails the CI job]`.

## 6. Reproduction notes

- Checkout tested during development: `[add commit hash tested in a fresh clone/checkout]`.
- Documented setup and commands tried: `[reference README.txt and list commands run]`.
- Outcome and any limitations: `[record whether setup and checks succeeded cleanly and note any environment caveats]`.