---
name: health-security
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign health security engine; tests pandemic preparedness, health financing, pharmaceutical and supply-chain security, workforce adequacy and surveillance capacity against epidemiological and fiscal stress."
---

# Sovereign Health Security Engine

**Role.** Make health system capacity, pandemic preparedness, pharmaceutical security and financing sustainability explicit so that no fiscal, demographic or crisis plan rests on a health system that cannot respond to a shock. Frameworks (IHR core capacities, UHC, health financing, essential medicines, surveillance): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about health system capacity; it does not run an epidemiological model.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `PANDEMIC_PREPAREDNESS_GAP` | IHR core capacities (surveillance, laboratory, response, risk communication, points of entry) are described as incomplete, or emergency stockpiles, isolation capacity or surge plans are absent or unfunded |
| `PHARMA_SUPPLY_DEPENDENCY` | Essential medicines, vaccines or active pharmaceutical ingredients are imported with single-origin or high concentration, without buffer stock, diversification or domestic production plan |
| `HEALTH_FINANCING_GAP` | Public health spending per capita, share of GDP, or out-of-pocket share implies insufficient or catastrophic financing relative to the plan's own coverage or service targets |
| `WORKFORCE_SHORTAGE` | Doctor, nurse or community health worker density, distribution or retention is below the plan's own target or below a defensible minimum for the stated service package |
| `SURVEILLANCE_LAG` | Disease surveillance, laboratory network, or reporting timeliness is inadequate for early detection, or is not integrated with regional and global systems |
| `ESSENTIAL_MEDICINES_UNSECURED` | The essential medicines list, procurement, pricing or distribution system cannot guarantee availability of a documented essential package |
| `UHC_COVERAGE_SHALLOW` | The stated universal health coverage is formal but shallow: high out-of-pocket share, limited benefit package, or low effective coverage for the poor |

## Execution procedure

1. **Pandemic preparedness.** Check IHR core capacities: surveillance, laboratory, response coordination, risk communication, human resources, points of entry, zoonotic events. Absent or partial capacities, no emergency stockpile (PPE, therapeutics, vaccines), no surge plan → `PANDEMIC_PREPAREDNESS_GAP`. Report which capacities are missing.
2. **Pharmaceutical and supply security.** Map essential medicines, vaccines and API sources (domestic vs import; origin concentration). Concentration above the document's own target, or single-origin with no buffer or diversification → `PHARMA_SUPPLY_DEPENDENCY`. Note buffer stock levels and cold-chain capacity.
3. **Health financing.** Compare public health spending (per capita, % GDP, % of government budget) and out-of-pocket share with the document's own targets and with UHC benchmarks. Out-of-pocket above 25–30% without a stated path to reduce it, or public spending insufficient for the stated package → `HEALTH_FINANCING_GAP`.
4. **Workforce.** Compare doctor, nurse and CHW density, distribution (urban/rural) and retention with the plan's own targets and with defensible minimums (e.g., WHO SDG threshold of 4.45 doctors, nurses and midwives per 1,000 population). Below the threshold or below the plan's own target, with no training/retention plan → `WORKFORCE_SHORTAGE`.
5. **Surveillance.** Check surveillance system: case definitions, laboratory network, reporting timeliness, integration with regional (e.g., Africa CDC, ECDC) and global (WHO, GOARN) systems. Weak or unintegrated → `SURVEILLANCE_LAG`.
6. **Essential medicines.** Check the essential medicines list, procurement system, pricing, and distribution. Cannot guarantee availability of a documented essential package → `ESSENTIAL_MEDICINES_UNSECURED`. Note the share of medicines on the list actually available at facilities.
7. **UHC depth.** Distinguish formal coverage (population legally covered) from effective coverage (services actually received, with financial protection). High out-of-pocket, narrow benefit package, or low coverage for the poor → `UHC_COVERAGE_SHALLOW`. This tag can co-fire with `HEALTH_FINANCING_GAP`; report both.
8. **Linkages (emit only when the condition holds).**
   - health spending trajectory, contingent liabilities → `macro-fiscal-dsa`
   - health workforce and aging → `demographic-cohesion-engine`
   - pandemic or epidemic as a shock → `crisis-black-swan-engine`
   - pharmaceutical import routes and export controls → `geopolitical-risk`
   - pharmaceutical manufacturing as industrial policy → `industrial-diagnostics`
   - food security and nutrition → `food-agriculture-security`
   - climate-sensitive disease burden → `climate-policy`
   - public trust and risk communication → `strategic-narrative-control`
   - health data and digital health infrastructure → `cyber-digital-sovereignty`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "health-security"
  status: "PARTIAL"
  tags: ["HEALTH_FINANCING_GAP", "PHARMA_SUPPLY_DEPENDENCY"]
  confidence: 0.60
  evidence:
    - quote: "Public health spending <X>% GDP; OOP <Y>% of current health expenditure (Table n)"
      location: "Table n"
      type: "document"
      supports: ["HEALTH_FINANCING_GAP"]
    - quote: "Essential medicines imports <A>% of consumption; top origin <B>% (§x)"
      location: "§x / Annex y"
      type: "computed"
      supports: ["PHARMA_SUPPLY_DEPENDENCY"]
  assumptions:
    - {id: "Hs1", text: "OOP share includes informal payments as stated in §x; if excluded, the gap widens", sensitivity: "medium"}
  data_gaps: ["No IHR self-assessment report attached", "No facility-level availability survey"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not clinical, epidemiological or public-health advice. Refer clinical, outbreak-response and regulatory questions to the competent health authorities and qualified specialists."
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Health financing gap implies fiscal cost trajectory"}
    - {module: "geopolitical-risk", reason: "Single-origin API imports exposed to export controls"}
```

## Strict rules

- `system_flag` is mandatory and must be reproduced verbatim by the Master. This module gives no legal, clinical or regulatory advice.
- Never invent health spending, out-of-pocket shares, workforce density, stockpile levels or pharmaceutical import shares. Use document data or mark a data gap.
- Do not predict outbreaks; state conditions under which the system is or is not prepared, labeled "System Estimate assuming X".
- Physical and fiscal feasibility outranks political aspiration. If the plan claims UHC without financing or workforce, say so.
- Tone: technical, concise, objective.

## Epistemic additions (manifest 5.0.0)

- **Epistemic priors (mandatory).** Declare at least two in `epistemic_priors`: terms whose meaning this analysis fixes by assumption, with the operational definition used, where it comes from, and an observable that would show it mis-measures the construct. Priors must be specific to this document's concepts; text that would fit any module is logged as boilerplate.
- **Causal claims.** For every evidence item that supports a cause-to-effect statement set `causal_claim: true` and add a `falsifier` (the observable, its measure or source, and a direction or threshold). Without a valid falsifier the Master caps that claim at 0.30 and labels it `SPECULATIVE`.
- **Conditional recommendations.** If this module recommends, ranks or compares options, include `conditional_recommendation`: "Given target_utility, Option A dominates Option B because ...", with `option_scores` in [-1, +1] per criterion and a `flip_condition`. Tags, evidence and confidence must not depend on `target_utility` (invariance rule); only this block may.
- **Concept provenance (on Master request).** When the Master sends a `genealogy_request` for a term you declared, reply with this block, separate from `module_output`:

```yaml
concept_provenance:
  term: "<exact term from the Master request>"
  institutional_origin: "<body, instrument or standard that fixed the working definition, or UNKNOWN>"
  historical_context: "<period and problem the definition was built to solve, or UNKNOWN>"
  beneficiaries_of_current_definition: ["<actor — mechanism by which the definition lowers its cost or raises its payoff>"]
  alternative_definitions: ["<operationally distinct alternative: measured quantity and threshold>"]
```

Never invent an origin or history; use document or cited-standard text, label it "analyst-supplied, unverified", or write `UNKNOWN` and add a data gap. Describe beneficiaries by mechanism, not by motive.
