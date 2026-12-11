# Changelog

All notable changes to this project. Format: [Keep a Changelog](https://keepachangelog.com/); versions follow `manifest_version`.

## [Unreleased]

## [5.3.0] — 2026-12-11
### Added
- Mode Router (SKILL.md §0): `full` (default) and `quick` (`QUICK_SCAN`, ≤ 5 primary modules, no chaining, Quick Gate, band ≤ MEDIUM, Dissent mandatory).
- `manifest.yaml`: `mode_router`, `quick_mode`; Persian `user_description` and Persian triggers for all 56 modules and 1 library.
- `scripts/render_memo.py --format html|md|checklist|pdf|docx|pptx`; exit 3 with a Persian message when an optional dependency is missing.
- `scripts/select_mode.py`, `tests/test_os.py` (20 tests), `tests/golden/quick-mode-scenarios.md`, README Quick Start.
### Fixed (retroactively, recorded here)
- `docs/UPGRADE.md` of 5.3.0 said "55 modules"; the registry has **56 modules + 1 library**.

## Reconstructed history (from README; no git tags existed before 5.2.0)
- **5.2.0** — plain-language layer: Section 0 "In plain words", `plain_language.yaml`, glossary, QG21–QG22, `render_memo.py` HTML renderer (commit `d47e274`).
- **5.0.0** — epistemic architecture: `objective_vector.yaml`, `epistemic_priors` (C7), conditional recommendations (C8), falsification gate, Phase 2.5 genealogy, Phase 4.5 adversarial utility test.
- **3.1.0** — two annexed skills: `policy-space-auditor` module and `china-watershed-afforestation` benchmark library.
- **2.0.0** — manifest-driven router, strict module contract with reject/retry, linkage chaining, mathematical confidence aggregation.
