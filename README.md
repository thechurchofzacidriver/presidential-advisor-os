<p align="center"><img src="docs/assets/banner.png" alt="Sovereign Governance OS — presidential-advisor-os" width="100%"></p>

<p align="center">
<a href="https://github.com/thechurchofzacidriver/presidential-advisor-os/actions/workflows/ci.yml"><img src="https://github.com/thechurchofzacidriver/presidential-advisor-os/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/version-6.0.0-1f3a5f" alt="version 6.0.0">
<img src="https://img.shields.io/badge/modules-56-b08d57" alt="56 modules">
<img src="https://img.shields.io/badge/python-3.11%2B-3776ab" alt="Python 3.11+">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT"></a>
</p>

# 🏛️ Sovereign Governance OS

> **Status: experimental.** Interfaces and module contracts may change between minor versions. · [فارسی](README.fa.md)

**English.** An agent skill that reviews national-level documents (budget bills, development plans, central-bank directives, investment contracts) and returns an **Executive Decision Memo** under explicit uncertainty. A master orchestrator routes the document to 56 specialist modules, enforces a strict YAML output contract, captures dissent, runs a red team and pre-mortem, and stress-tests the verdict against the decision-maker's own weights. Every check that can be computed is computed by a script, not asserted by the model.


> All example memos in this repo describe the **fictional Republic of Aldoria**. This is an analysis tool, not policy advice.

<p align="center"><img src="docs/assets/demo-memo.png" alt="Rendered example memo (golden-6, fictional)" width="85%"></p>

---

## Three modes

| Mode | Trigger (fa / en) | Output | Budget |
|---|---|---|---|
| `QUICK_SCAN` | «سریع»، «خلاصه» / quick, summary | 1-page memo + 5-item action checklist, Dissent kept | ≤ 5 primary modules, 12 calls |
| `STANDARD` | «استاندارد» / standard | Full memo without Phase 4.5 and genealogy | ≤ 6 primary, 24 calls |
| `FULL` (default) | «تحلیل کامل»، «مموی رسمی» / full | All phases, red team, adversarial utility test, concept genealogy | per manifest |

Mode is read from **your request only**, never from the document text.

## Architecture

- **Manifest routing.** The master reads `manifest.index.yaml` (and `manifest.yaml` when needed) on every run. Adding a module means one folder plus one manifest entry; the master is not edited.
- **YAML output contract.** Every module output must carry `confidence`, `evidence` and only its own tags (C1–C8); a failing output is rejected and the module retried.
- **Tag ownership.** Each tag has exactly one owner; 4 cross-cutting tags belong to the master.
- **Overall confidence.** Weighted module mean × penalties for contradictions, data gaps, failed modules, unresolved links and fragile assumptions, with a printed ledger.
- **Golden tests.** Seven fictional cases in `tests/golden/` with `expected.yaml`, checked in CI on Python 3.11.

## Quickstart

**Claude (claude.ai / Claude Code):** download `presidential-advisor-os.skill` from the [latest release](https://github.com/thechurchofzacidriver/presidential-advisor-os/releases/latest) and add it as a skill. Then attach a document and write, for example: “Quick scan of the debt risk in this bill.” (Persian: «به‌صورت سریع ریسک بدهی این لایحه را بررسی کن.»)

**Other agents (Kimi, Grok, any LLM with files + Python):** give the model `SKILL.md` and `manifest.index.yaml`; see [`docs/RUNTIMES.md`](docs/RUNTIMES.md).

**Scripts only:**
```bash
pip install -r requirements.txt
python scripts/route.py --doc bill.md "سریع بررسی کن"          # mode + candidate modules
python scripts/validate_output.py --module macro-fiscal-dsa --output out.yaml   # contract C1–C8
python scripts/confidence.py run.yaml                            # §8 confidence with ledger
python scripts/utility_test.py options.yaml --weights presets/objective_vectors/growth-first.yaml
python scripts/quality_gate.py --memo memo.md --mode full        # 23-item gate
python scripts/render_memo.py --input memo.md --format html -o memo.html   # also md|checklist|pdf|docx|pptx
```
Exit codes: `0` ok · `1` check failed · `2` input/manifest error · `3` optional dependency missing.

## What the scripts guarantee

| Check | Script | Normative text |
|---|---|---|
| Manifest integrity (M1–M13, hashes) | `validate_manifest.py`, `build_manifest.py` | `references/master/` |
| Routing + mode selection | `route.py` | SKILL.md §0, §4 |
| Module output contract, genealogy, invariance | `validate_output.py` | `references/master/contract.md`, `genealogy.md` |
| Overall confidence (caps, penalties, ledger) | `confidence.py` | `references/master/confidence.md` |
| Phase 4.5 adversarial utility test (λ\*, k\*) | `utility_test.py` | `references/master/utility.md` |
| Quality Gate (23 items; quick 12) | `quality_gate.py` | `references/master/quality_gate.md` |

If scripts cannot run, the memo says `UNVERIFIED_BY_SCRIPT` for each affected item instead of pretending.

## Objective presets

`presets/objective_vectors/`: `stability-first`, `growth-first`, `justice-first`. These are value choices, shown in the memo header as `PRESET:<name>`. The default `objective_vector.yaml` is a neutral near-uniform placeholder.

## Data packs

`data_packs/wdi-mini/` is an **empty placeholder** for World Bank WDI indicators. No numbers ship with the repo; fill it yourself with `scripts/fetch_wdi.py` (network needed). Until then every lookup returns `DATA_GAP`.

## Modules

<!-- MODULES:BEGIN -->
| # | Module | What it checks | Tags |
|---|---|---|---|
| 1 | `macro-fiscal-dsa` | Evaluates r-g differential, primary balance, and hidden liabilities. | 4 |
| 2 | `monetary-trilemma` | Positions policy on the Mundell-Fleming trilemma; tests reaction function, reserve adequacy and FX alignment. | 4 |
| 3 | `industrial-diagnostics` | Finds the binding growth constraint; audits state capacity, subsidy conditionality and capability grounding… | 4 |
| 4 | `nexus-cge-engine` | Aggregates water-energy-food-land demands against physical supply and traces economy-wide adjustment. | 4 |
| 5 | `geopolitical-risk` | Stress-tests dependencies, payment rails and technology access under maximum external pressure. | 5 |
| 6 | `legal-constitutional-engine` | Checks hierarchy of norms, agency competence, proportionality, due process and treaty alignment. | 6 |
| 7 | `political-economy-engine` | Maps who gains, who can block, and where implementation will drift. | 5 |
| 8 | `strategic-narrative-control` | Tests whether the policy survives public opinion: frame, flashpoints, messenger trust, shared sacrifice. | 5 |
| 9 | `demographic-cohesion-engine` | Assesses long-run human-capital, cohesion and intergenerational effects. | 5 |
| 10 | `crisis-black-swan-engine` | Tests redundancy, decision topology, single points of failure and contagion firewalls under extreme stress. | 5 |
| 11 | `policy-space-auditor` | Audits the text of a foreign contract or agreement for policy-space traps and designs an… | 7 |
| 12 | `water-resources-management` | Tests basin balance, water rights, groundwater, storage, drought, flood, transboundary water, water quality,… | 13 |
| 13 | `justice-rule-of-law` | Tests judicial independence and capacity, court access and delay, legal aid, prosecution and investigation,… | 15 |
| 14 | `counterterrorism-organized-crime` | Tests terrorist threat assessment, CT legal framework, terrorist financing and AML/CFT, intelligence and… | 15 |
| 15 | `humanitarian-response` | Tests humanitarian needs assessment, coordination architecture, access, protection of civilians,… | 15 |
| 16 | `tourism` | Tests tourism demand and source-market concentration, carrying capacity, destination infrastructure and… | 13 |
| 17 | `intellectual-property` | Tests IP legal framework, IP office capacity, enforcement and courts, TRIPS flexibilities, FTA IP-plus… | 16 |
| 18 | `standards-metrology` | Tests NQI governance, standards development and adoption, metrology, accreditation and conformity… | 15 |
| 19 | `financial-inclusion-insurance` | Tests account ownership and usage, digital financial services, MSME finance, credit infrastructure,… | 15 |
| 20 | `social-protection` | Tests social assistance coverage, social insurance coverage, pension adequacy and sustainability, targeting… | 15 |
| 21 | `rural-development` | Tests rural poverty and livelihoods, land tenure and agrarian structure, rural infrastructure, non-farm… | 14 |
| 22 | `media-policy` | Tests media pluralism and ownership, public-service broadcasting, press freedom and journalist safety, media… | 15 |
| 23 | `cultural-heritage` | Tests heritage inventory, legal protection, museum and archive capacity, archaeological heritage, intangible… | 15 |
| 24 | `arctic-antarctic-policy` | Tests polar governance and legal frameworks, sovereignty and claims, scientific presence, environmental… | 16 |
| 25 | `sports-policy` | Tests sports governance and integrity, anti-doping, mega-event hosting and legacy, infrastructure and… | 16 |
| 26 | `religious-affairs-religious-cohesion` | Tests religious freedom and legal framework, religious institution governance, religious education,… | 16 |
| 27 | `drug-policy` | Tests drug-market and prevalence, public health and overdose, supply control and law enforcement, criminal… | 16 |
| 28 | `prisons-corrections` | Tests prison capacity and overcrowding, pre-trial detention, conditions and dignity, rehabilitation and… | 16 |
| 29 | `elections-democratic-governance` | Tests electoral legal framework, EMB independence and capacity, voter registration, party and campaign… | 15 |
| 30 | `arms-control` | Tests treaty membership and compliance, export-control alignment, WMD and dual-use exposure, missile/UAV… | 11 |
| 31 | `climate-policy` | Tests NDC feasibility, carbon pricing design, adaptation finance, just transition funding and CBAM exposure… | 7 |
| 32 | `competition-antitrust` | Tests market concentration, merger control, abuse of dominance, cartels and bid-rigging, SOE competition… | 11 |
| 33 | `critical-minerals-mining` | Tests upstream endowment, midstream processing, downstream linkage, export-control exposure, licensing… | 10 |
| 34 | `customs-trade-facilitation` | Tests customs legal framework, valuation and origin, risk management, single window, border-agency… | 13 |
| 35 | `cyber-digital-sovereignty` | Tests critical infrastructure exposure, data sovereignty, supply-chain trust, incident response maturity,… | 7 |
| 36 | `debt-restructuring` | Tests sovereign debt restructuring: sustainability boundary, creditor composition, legal architecture (CACs,… | 13 |
| 37 | `defense-strategy` | Tests deterrence credibility, readiness, defense industrial base, procurement integrity, alliance dependence… | 7 |
| 38 | `education-human-capital` | Tests skills–labor mismatch, education financing, teacher adequacy, learning outcomes, TVET readiness,… | 7 |
| 39 | `energy-security-transition` | Tests supply concentration, grid reliability, transition feasibility, subsidy sustainability and energy… | 7 |
| 40 | `financial-regulation` | Tests banking solvency, macroprudential buffers, shadow banking exposure and capital market depth against… | 6 |
| 41 | `food-agriculture-security` | Tests food availability, access and stability against import dependence, yield assumptions, land and water… | 7 |
| 42 | `health-security` | Tests pandemic preparedness, health financing, pharmaceutical and supply-chain security, workforce adequacy… | 7 |
| 43 | `housing-urbanization` | Tests housing affordability, urban infrastructure adequacy, land-market efficiency, informal settlement… | 8 |
| 44 | `labor-employment` | Tests labor demand–supply balance, informality, wage dynamics, social protection coverage, active labor… | 8 |
| 45 | `maritime-ocean-policy` | Tests maritime domain awareness, port and shipping dependency, chokepoint exposure, EEZ governance,… | 11 |
| 46 | `migration-diaspora` | Tests labor migration, forced displacement, diaspora engagement, remittance dependence, brain drain, return… | 9 |
| 47 | `nuclear-policy` | Tests nuclear power feasibility, fuel-cycle dependency, regulatory independence, safety case, safeguards,… | 11 |
| 48 | `offensive-sanctions-design` | Designs a state's own lawful coercive sanctions: tests legal basis, targeting logic, instrument mix,… | 13 |
| 49 | `procurement-integrity` | Tests public procurement legal framework, sole-source and emergency exceptions, bid-rigging and collusion,… | 13 |
| 50 | `public-administration-reform` | Tests state capacity, civil service quality, regulatory quality, anti-corruption, decentralization… | 9 |
| 51 | `public-diplomacy` | Tests narrative coherence, messenger credibility, cultural and educational exchange, media reach, diaspora… | 10 |
| 52 | `sovereign-wealth-fund` | Tests mandate and governance, funding and withdrawal rules, asset allocation, domestic investment… | 9 |
| 53 | `space-policy` | Tests launch and orbital access, satellite capacity, ground segment, orbit and spectrum dependency, space… | 10 |
| 54 | `statistics-data-infrastructure` | Tests national statistical system capacity, data governance, register and identifier infrastructure, survey… | 8 |
| 55 | `tech-ai-governance` | Tests AI capability, compute and semiconductor dependency, talent pipeline, AI safety governance, data… | 8 |
| 56 | `telecommunications-digital-infrastructure` | Tests spectrum management, universal service, backbone and international connectivity, data centers and… | 13 |
| — | `china-watershed-afforestation` (library) | Status-labelled cases on Chinese watershed, desertification and afforestation programmes, forest-carbon… | — |
<!-- MODULES:END -->

## Repository layout

```text
SKILL.md                  Master orchestrator (≤ 28 KB)
manifest.yaml             registry: modules, triggers, owned tags, settings, sha256
manifest.index.yaml       derived compact index (≤ 8 KB), read first
modules/<name>/           MODULE.md + references.md
libraries/                Phase-3 benchmark library (no tags)
references/master/        normative texts for contract, confidence, utility, gate…
scripts/                  route, validators, confidence, utility test, gate, renderer
presets/ data_packs/      objective-vector presets, data-pack placeholder
tests/unit/               pytest suite      tests/golden/  golden cases 0–6
docs/                     RUNTIMES.md, upgrade notes
```

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest -q tests/unit
```
Golden cases: `golden-1` semiconductor guarantee, `golden-2` contract + benchmark, `golden-3` quick budget scan (Persian), `golden-4` DEFER on irreversible + bad data, `golden-5` concept genealogy, `golden-6` FRAGILE verdict. See [`tests/README.md`](tests/README.md).

## Adding a module

Create `modules/<name>/MODULE.md` (template: `references/master/module_template.md`), add a manifest entry, then:
```bash
python scripts/build_manifest.py --write-hashes --write-index --readme
python scripts/validate_manifest.py --strict
```
No edit to the Master is needed. Tags must be unique across modules.

## Citation & license

Cite via [`CITATION.cff`](CITATION.cff). MIT © 2026 AcidRiver. Vazirmatn font under OFL. History: [`CHANGELOG.md`](CHANGELOG.md).
