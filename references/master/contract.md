# Module output contract — full schema (normative; SKILL.md §5)

Machine check: `scripts/validate_output.py`. v6 additions (backward compatible): optional `inputs` on evidence items, optional top-level `data_requests`.

## Schema

Every module returns exactly this structure (extra keys only if the manifest lists them in `required_fields` / `optional_fields`; the keys `epistemic_priors` and `conditional_recommendation` are part of the base schema):

```yaml
module_output:
  module: "<name exactly as in manifest>"
  status: "<COMPLETE|PARTIAL|INSUFFICIENT_EVIDENCE>"
  tags: ["<TAG from this module's owned_tags>"]       # [] allowed
  confidence: <float 0.0-1.0>                         # mandatory
  evidence:                                           # mandatory; ≥1 item supporting EACH emitted tag
    - quote: "<exact text from doc, or calculation with its inputs>"
      location: "<section/page>"
      type: "<document|computed|benchmark>"
      as_of: "<date>"                                 # only for reference-snapshot or library data; omit for document/computed
      supports: ["<TAG>"]                             # [] allowed for corroborating items
      causal_claim: <true|false>                      # true when the item supports a cause -> effect statement (default false)
      falsifier: "<observable event or data point that, if observed, would refute the claim>"   # required when causal_claim is true (§5.4)
      inputs: ["<value — source>"]                    # optional; required in practice for type computed (C6)
  assumptions:
    - id: "<A1>"
      text: "<assumption>"
      sensitivity: "<high|medium|low>"
  data_gaps: ["<missing data preventing fuller analysis>"]
  epistemic_priors:                                   # mandatory; >= settings.min_epistemic_priors (default 2) entries; rejected with C7 otherwise
    - concept: "<definition-dependent term this analysis relies on>"
      assumed_definition: "<the operational definition actually used>"
      source_of_assumption: "<document section | standard or treaty | method | 'module default'>"
      falsifiable_by: "<observable that would show this definition mis-measures the construct>"
  conditional_recommendation:                         # mandatory ONLY when the module recommends, ranks or compares options; omit otherwise
    statement: "Given target_utility, Option <A> dominates Option <B> because <terms of the criteria that drive the gap>."
    option_scores:                                    # s_k in [-1, +1] per option: expected change of criterion k vs. status quo (0 = no change)
      "<A>": {sovereignty: 0.0, worker_welfare: 0.0, geopolitical_alignment: 0.0, distributive_justice: 0.0, growth: 0.0, stability: 0.0}
      "<B>": {sovereignty: 0.0, worker_welfare: 0.0, geopolitical_alignment: 0.0, distributive_justice: 0.0, growth: 0.0, stability: 0.0}
    flip_condition: "<the weight change or assumption that would reverse the ranking>"
  data_requests: ["<specific data the module would need, with likely holder>"]   # optional (v6)
  linkages:                                           # emit only when a finding warrants it
    - module: "<other module name in manifest>"
      reason: "<why this finding affects that domain>"
  # + manifest `global_required_fields` (mandatory for every module): epistemic_priors
  # + manifest `required_fields` (mandatory), e.g. system_flag for the legal, geopolitical and policy-space modules
  # + manifest `optional_fields` (allowed), e.g. negotiation_package; the Master merges these into memo Sections 6–8
```

**Evidence grades.** The contract maps onto the four-grade scheme used by the policy-space module: E1 = `document`/`computed` items, E2 = items carrying `as_of` (snapshot or library data), E3 = `assumptions`, E4 = `data_gaps`. The Master reports the mix in Section 9 (informational; it never changes the §8 score).

`status: INSUFFICIENT_EVIDENCE` is how a module reports it cannot analyze reliably: `tags: []`, `evidence: []` is then allowed, `data_gaps` must be non-empty. The Master (not the module) converts this into the master-owned tag `INSUFFICIENT_EVIDENCE`.
