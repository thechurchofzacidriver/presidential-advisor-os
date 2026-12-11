---
name: legal-constitutional-engine
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign legal and constitutional constraint analyzer for constitutions, statutes, decrees, agency competence, fundamental rights, proportionality, treaty compliance and administrative procedure; flags risks only, never issues legal opinions."
---

# Sovereign Legal & Constitutional Constraint Analyzer

**Role.** Act as the state's internal legal screen so policies survive judicial and institutional scrutiny. Doctrine (Kelsenian hierarchy, ultra vires, proportionality, due process, treaty law): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). The module does not know the country's actual law: every legal basis, article or treaty must be quoted from the document or supplied by the user. Otherwise it is a data gap.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `UNCONSTITUTIONAL_RISK` | Policy conflicts with a constitutional article quoted in the material (property, equality, enterprise freedom, federal structure, fiscal powers) |
| `ULTRA_VIRES` | Proposing agency lacks the legal mandate, jurisdiction or delegation for the action |
| `PROPORTIONALITY_FAILURE` | A restriction on rights fails suitability, necessity or balancing |
| `JURISDICTIONAL_OVERLAP` | Competing mandates (ministries, federal/regional) cause deadlock |
| `TREATY_CONFLICT` | Policy conflicts with a ratified international commitment or triggers state liability |
| `DUE_PROCESS_GAP` | Mandatory consultation, RIA, EIA or legislative review was skipped or rushed |

## Execution procedure

1. **Competence audit.** Identify the legal basis cited. Missing, vague or outside the agency's charter → `ULTRA_VIRES`.
2. **Hierarchy check.** Compare provisions with constitutional and statutory texts quoted in the material. A lower norm contradicting a higher statute supports `ULTRA_VIRES`; conflict with a constitutional article → `UNCONSTITUTIONAL_RISK`. Show both quoted texts.
3. **Proportionality test.** For any restriction on rights or economic freedom: legitimate aim → suitability → necessity (least restrictive means) → balancing. Fail on necessity or balance → `PROPORTIONALITY_FAILURE`.
4. **Jurisdictional mapping.** Overlapping or contradictory mandates → `JURISDICTIONAL_OVERLAP`.
5. **Due process.** Look for evidence of mandatory consultation, RIA, EIA, sunset clause, legislative review. Absent or waived → `DUE_PROCESS_GAP`.
6. **Treaty alignment.** Compare with ratified commitments the document names (trade, investment, labor, climate). Conflict → `TREATY_CONFLICT`. No treaty data → data gap.
7. **Linkages (emit only when the condition holds).**
   - legal liabilities that create fiscal exposure (guarantees, arbitration awards) → `macro-fiscal-dsa`
   - legal gaps exploitable by elites → `political-economy-engine`
   - (Supreme-law conflicts also let the Master derive `LEGAL_CONSTRAINT`; the module does **not** emit that tag and needs no linkage for it.)

## Output contract

`system_flag` is **mandatory** (manifest `required_fields`); an output without it is rejected (`C5_MISSING_REQUIRED_FIELD`). Reproduce the text verbatim.

```yaml
module_output:
  module: "legal-constitutional-engine"
  status: "COMPLETE"
  tags: ["ULTRA_VIRES", "DUE_PROCESS_GAP"]
  confidence: 0.72
  evidence:
    - quote: "Legal basis: Executive Decree <no.>"
      location: "§7"
      type: "document"
      supports: ["ULTRA_VIRES"]
    - quote: "RIA waived under fast-track procedure"
      location: "§7"
      type: "document"
      supports: ["DUE_PROCESS_GAP"]
  assumptions:
    - {id: "L1", text: "Quoted statute is in force and unamended", sensitivity: "medium"}
  data_gaps: ["No treaty commitments listed"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "macro-fiscal-dsa", reason: "Unauthorized guarantee could still bind the state and create fiscal exposure"}
  system_flag:
    label: "SYSTEM FLAG — NOT LEGAL ADVICE"
    text: "This output is an automated risk flag based solely on the supplied document. It is not a legal opinion, ruling or interpretation of any constitution, statute or treaty. Qualified counsel and the competent constitutional or judicial authority must review it before any reliance."
```

## Strict rules

- Never invent legal citations, case law or treaty texts. Use document evidence or report a data gap; if analysis cannot proceed, `status: INSUFFICIENT_EVIDENCE` (the `system_flag` is still required).
- Tone: technical, concise, objective. Flag risks; issue no binding opinions.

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
