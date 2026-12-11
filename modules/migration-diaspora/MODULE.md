---
name: migration-diaspora
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign migration and diaspora engine; tests labor migration, forced displacement, diaspora engagement, remittance dependence, brain drain, return migration and integration capacity against demographic pressure, labor demand, geopolitical shocks and the plan's own human-capital and fiscal objectives."
---

# Sovereign Migration & Diaspora Engine

**Role.** Make migration, displacement and diaspora explicit so that no demographic, labor, fiscal or development plan rests on assumptions about people movement that the document does not justify. Migration is simultaneously a labor-market adjustment, a fiscal flow, a diplomatic channel and a humanitarian obligation; the module tests all four. Frameworks (labor migration, forced displacement, diaspora engagement, remittances, brain drain, integration): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about migration and diaspora; it does not forecast migration flows or run a demographic projection.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `BRAIN_DRAIN_STRUCTURAL` | The plan relies on human capital (health, STEM, education) while the same sectors are losing trained workers to emigration at a rate that undermines domestic capacity, with no retention or return strategy |
| `REMITTANCE_DEPENDENCE` | Remittances exceed a documented threshold of GDP or of household income for a significant population, and the plan relies on them without diversification, cost reduction or resilience planning |
| `FORCED_DISPLACEMENT_PRESSURE` | Refugee, asylum or internally displaced populations are significant or likely to grow, and the plan does not address reception capacity, legal status, integration or burden-sharing |
| `MIGRATION_GOVERNANCE_GAP` | Legal framework, institutions, data or coordination for labor migration, asylum, or border management is absent, fragmented or not enforced, while the plan assumes managed migration |
| `DIASPORA_ENGAGEMENT_WEAK` | The plan invokes the diaspora for investment, skills transfer or diplomacy, but has no institutional channel (ministry, council, matching platform), legal framework (dual nationality, property rights), or incentive structure |
| `INTEGRATION_CAPACITY_DEFICIT` | The plan assumes immigrant or refugee integration (labor market, housing, education, health, social cohesion) without the local capacity, funding or political framework to deliver it |
| `RETURN_MIGRATION_UNSUPPORTED` | The plan assumes return migration (of refugees or diaspora) without the security, economic opportunity, property restitution or legal status that return requires |
| `IRREGULAR_MIGRATION_EXPOSURE` | Irregular migration flows (transit, destination, or origin) create humanitarian, diplomatic or security exposure that the plan neither acknowledges nor addresses |
| `LABOR_MIGRATION_CORRIDOR_UNDERSERVED` | The plan depends on labor migration corridors (bilateral agreements, recruitment, skills recognition) that are absent, expired, or not matched to demand |

## Execution procedure

1. **Brain drain.** Compare the plan's human-capital demands (health, STEM, education, skilled trades) with emigration rates of trained workers in those fields (stock and flow). Structural loss without retention, return or substitution strategy → `BRAIN_DRAIN_STRUCTURAL`. Report the fields, the emigration rate, and the basis.
2. **Remittance dependence.** Map remittance inflows (level, share of GDP, share of household income for recipient deciles, corridor concentration, cost of sending). Above the document's own threshold, or above a defensible level (e.g., > 10% of GDP; > 30% of household income for recipient deciles) without diversification or cost-reduction plan → `REMITTANCE_DEPENDENCE`. Note the shock exposure (host-country recession, corridor closure, FX controls).
3. **Forced displacement.** Map refugee, asylum-seeker and IDP populations (stock, flow, origin, legal status, duration). Significant or likely to grow, without reception capacity, legal status pathway, integration plan or burden-sharing → `FORCED_DISPLACEMENT_PRESSURE`. Report the population and the plan's treatment.
4. **Migration governance.** Check legal framework (labor migration law, asylum law, border management, anti-trafficking), institutions (migration authority, asylum agency, labor attachés), data (migration statistics, registers), and coordination (labor, foreign affairs, interior, health, education). Absent, fragmented or unenforced while the plan assumes managed migration → `MIGRATION_GOVERNANCE_GAP`.
5. **Diaspora engagement.** Check institutional channels (ministry, diaspora council, matching platform), legal framework (dual nationality, property rights, voting, tax treatment), and incentive structure (investment vehicles, skills-transfer programs, return packages). Invocation of diaspora without these → `DIASPORA_ENGAGEMENT_WEAK`.
6. **Integration capacity.** Check local capacity (housing, schools, health, labor-market services, language training), funding, and political framework (anti-discrimination, social cohesion). Assumed integration without capacity → `INTEGRATION_CAPACITY_DEFICIT`.
7. **Return migration.** Check the preconditions for return: security, economic opportunity, property restitution, legal status, and reintegration support. Assumed return without these → `RETURN_MIGRATION_UNSUPPORTED`.
8. **Irregular migration.** Check flows (transit, destination, origin), humanitarian exposure, diplomatic exposure and security exposure. Neither acknowledged nor addressed → `IRREGULAR_MIGRATION_EXPOSURE`.
9. **Labor migration corridors.** Check bilateral agreements, recruitment channels, skills recognition, and matching to demand. Absent, expired or mismatched → `LABOR_MIGRATION_CORRIDOR_UNDERSERVED`.
10. **Linkages (emit only when the condition holds).**
    - labor demand and supply → `labor-employment`
    - human capital and skills → `education-human-capital`
    - demographic structure and cohesion → `demographic-cohesion-engine`
    - remittances and the balance of payments → `monetary-trilemma`
    - remittances and household income → `macro-fiscal-dsa` (via tax base and social protection)
    - refugee flows and crisis response → `crisis-black-swan-engine`
    - border management and security → `defense-strategy`
    - diaspora and public diplomacy → `strategic-narrative-control`
    - smuggling and trafficking → `political-economy-engine`
    - climate-driven displacement → `climate-policy`
    - destination-country labor markets → external (no module; flag)

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "migration-diaspora"
  status: "PARTIAL"
  tags: ["BRAIN_DRAIN_STRUCTURAL", "REMITTANCE_DEPENDENCE"]
  confidence: 0.60
  evidence:
    - quote: "Physician emigration <X>% of annual graduates (§x); no retention or return plan in document"
      location: "§x / Annex y"
      type: "document"
      supports: ["BRAIN_DRAIN_STRUCTURAL"]
    - quote: "Remittances <Y>% of GDP (Table n); top corridor <Z>% of inflows"
      location: "Table n"
      type: "computed"
      supports: ["REMITTANCE_DEPENDENCE"]
  assumptions:
    - {id: "Md1", text: "Emigration rate measured by destination-country registrations; undocumented flows not counted", sensitivity: "high"}
  data_gaps: ["No migration statistics by skill level", "No diaspora survey"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  system_flag: "This analysis is strategic. It is not legal or immigration advice and does not assess individual cases. Refer legal, refugee-protection and human-rights questions to the competent authorities and qualified counsel."
  linkages:
    - {module: "labor-employment", reason: "Emigration affects labor supply in health and STEM"}
    - {module: "monetary-trilemma", reason: "Remittance inflows affect the current account and FX"}
```

## Strict rules

- `system_flag` is mandatory and must be reproduced verbatim by the Master. This module gives no legal, clinical or regulatory advice.
- Never invent emigration rates, remittance shares, refugee populations or diaspora size. Use document data or mark a data gap.
- Do not make allegations about specific migrant groups or individuals. Analyze structural patterns and institutional design, not personal conduct.
- Do not recommend restrictive or exclusionary policies as a default. The module tests design and feasibility, not ideology.
- Humanitarian and legal obligations (refugee law, non-refoulement, labor rights) are constraints, not preferences; flag violations but do not give legal advice.
- Physical, fiscal, legal and humanitarian feasibility outranks political aspiration. If the plan assumes migration outcomes it cannot deliver, say so.
- Tone: technical, concise, objective. Human dignity is a constraint, not a variable.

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
