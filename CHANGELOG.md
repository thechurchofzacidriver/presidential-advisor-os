# Changelog

All notable changes to this project. Format: [Keep a Changelog](https://keepachangelog.com/); versions follow `manifest_version`.

## [Unreleased]

## [6.0.0] — 2026-12-11
### Added
- Third mode `STANDARD` (full memo without Phase 4.5 / genealogy); budgets: quick 12 calls / 5 primaries, standard 24 / 6. Default stays `full`.
- Executable checks: `route.py` (Persian-aware matching, aliases, `min_route_score`), `validate_output.py` (C1–C8, G1–G4, invariance), `confidence.py` (ledger), `utility_test.py` (λ*, k*), `quality_gate.py` (QG1–QG23, quick 12), `validate_manifest.py` (M1–M13), `build_manifest.py` (sha256, index, README table).
- `manifest.index.yaml` (≤ 8 KB) read first; `references/master/*` hold normative texts moved out of SKILL.md.
- `UNVERIFIED_BY_SCRIPT` fallback when scripts cannot run; QG23; anti-injection rule.
- Golden cases 0–6 with `expected.yaml`; `tests/unit` (151 tests); CI and Pages workflows (fictional memos only).
- `presets/objective_vectors/` (stability-, growth-, justice-first), empty `data_packs/wdi-mini` placeholder + `data_pack.py`, `fetch_wdi.py`.
- README bilingual rewrite, banner, demo, `CITATION.cff`, `docs/RUNTIMES.md`, manual eval protocol.
### Changed
- SKILL.md 44,486 → 28,578 bytes (−36%); confidence / utility constants moved verbatim into `manifest.settings` (values unchanged).
- `render_memo.py`: English memos render LTR with Latin digits (Persian memos unchanged).
- `docs/UPGRADE.md` → `docs/upgrades/v5.3.md`; tests moved under `tests/unit/` and `tests/golden/<case>/`.
### Unchanged (red lines)
- No module, library or `objective_vector.yaml` content; no tag renamed; no threshold value changed.
### Deviations from the upgrade spec
- Index has no `triggers_top` (would exceed 8 KB); routing uses the full manifest through `route.py`.
- A route score is 0 without at least one trigger hit (digest overlap alone was noise).
- `golden-1` keeps its v3 layout, so the v6 gate reports `DRAFT_INCOMPLETE` by design.
- `golden-0-edu` (real book memo) has no `run.yaml` and is not published on Pages.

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
