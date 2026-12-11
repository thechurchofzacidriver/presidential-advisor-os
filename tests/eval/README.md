# Manual evaluation protocol (not run in CI)

Model output cannot be graded by unit tests. To compare versions:
1. Run each `tests/golden/*/input.md` through the skill in the target runtime, once per mode the case declares in `expected.yaml`.
2. Save each memo as `results/<date>-<runtime>-<case>.md`.
3. Grade with `python tests/eval/grade.py results/<file>.md --case tests/golden/<case>` (structural checks: route, verdict, gate, tags).
4. Record anything the script cannot judge (accuracy of reasoning, tone) by hand in `results/<date>-notes.md`.
Without a `manual_checks.yaml` for the new memo, the gate reports DRAFT_INCOMPLETE for the MANUAL items (QG1, QG2, QG18, QG22); fill one before grading the gate.
No score is published from a single run.
