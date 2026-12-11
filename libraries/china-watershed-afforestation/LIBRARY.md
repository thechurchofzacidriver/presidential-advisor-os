---
name: china-watershed-afforestation
description: "INTERNAL LIBRARY — do not auto-trigger; consult only via @presidential-advisor-os (Phase 3 benchmarking). Verified-status case library on China's watershed management, desertification control and afforestation: Three-North programme, forest-carbon revenue-sharing models, finance instruments and forest monitoring technology, each with institutional prerequisites and a shadow of success."
---

# Benchmark Library — China watershed, desertification and afforestation

**Role.** A **benchmark library**, not an analysis module: it emits no tags and no `module_output`. The Master consults it during **Phase 3** when a document proposes ecosystem restoration, afforestation, soil/watershed conservation, desertification control or forest-carbon revenue models, or copies a Chinese model. It supplies cases with their institutional prerequisites and hidden risks so the Master can score them against the five Phase 3 criteria.

The reference files (`references/`, Persian, verbatim from the standalone skill, last verified by that skill on 2026-11-06) are: `policy_and_law.md` (programme structure, targets, laws), `revenue_models.md` (five revenue-sharing models, finance instruments), `ai_and_tech.md` (monitoring technology and accuracy conditions), `case_studies.md` (three cases, each with a "shadow of success"). Each file is self-contained; read only the one the question needs.

## When to consult

- Document mentions afforestation, desertification, watershed or soil conservation, shelterbelts, forest carbon or carbon credits (CCER and similar), ecosystem-restoration finance, or forest monitoring by drone/AI.
- Document says it follows, copies or "learns from" the Chinese model.
- A chained module (typically `nexus-cge-engine` or `policy-space-auditor`) passes a focus question about restoration financing or revenue sharing.

Do **not** consult for commercial logging or the timber industry with no restoration element. "iForest" in a machine-learning context usually means Isolation Forest, not the forestry software described here.

## Output: library rows for the Phase 3 table

```yaml
library_output:
  library: "china-watershed-afforestation"
  as_of: "2026-11-06"          # last verification date stated in the library files
  cases:
    - id: "CN-REV-622"
      label: "<case or model, as in the reference file>"
      verification: "<confirmed|reported|needs-confirmation>"
      institutional_prerequisites: ["<from the file>"]
      shadow_of_success: ["<hidden risks from the file>"]
      source: "references/<file>.md §<n>"
```

The Master, not the library, scores the five criteria against the document, using these prerequisites.

## Verification-status gating

The library files carry three status labels. Map them as follows:

| Library label | Meaning | Use in the memo |
|---|---|---|
| `[تأییدشده]` → `confirmed` | Checked against an official or reliable source | May be cited as a benchmark item with `as_of`; still corroborating only (it supports no tag by itself) |
| `[گزارش‌شده]` → `reported` | Secondary or media report | Cite only as "reported, unconfirmed"; never as the sole basis of a verdict |
| `[نیاز به تأیید]` → `needs-confirmation` | Not verified | Treat as a hypothesis; list in the memo's information requests; never state as fact |

## Rules carried over from the standalone skill

1. **Never invent data.** If a figure is not in the files (deployment cost, collateral interest rate, text of GB/LY standards), say so and name the route to complete it (known gaps are listed in the files). The user may reuse the number in an official document.
2. **If web search is available** and the question hinges on an official number or date (programme targets, regulation status, carbon price), check an official source first (`gov.cn`, `forestry.gov.cn`, `mee.gov.cn`); the field changes fast.
3. **Worked calculations are didactic and hypothetical** — to understand structure, never to forecast income.
4. **Quote AI accuracy figures only with their test conditions** (region, species, scale). Accuracy in one climate does not transfer.
5. **Comparisons with other countries** compare only institutional prerequisites (land tenure, carbon broker, market). Give no legal ruling; compatibility with the other country's law is `needs legal confirmation`.
6. Always keep each case's **shadow of success** next to its benefits.

## Limits of this library

- It contains successes with shadows, **no documented failures**. For Phase 3 criterion 5 (survivorship) it can at best score `partial`; record that, and ask for failure cases from the document or the user.
- Known gaps (not to be filled by guessing): full GB/LY standard texts, iForest deployment cost, collateral terms for the Tengchong case, carbon insurance and green bonds, detailed comparison with another country's watershed management.
