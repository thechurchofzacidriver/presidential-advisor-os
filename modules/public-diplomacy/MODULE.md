---
name: public-diplomacy
description: "INTERNAL MODULE — do not auto-trigger; invoke only via @presidential-advisor-os. Sovereign public diplomacy and soft power engine; tests narrative coherence, messenger credibility, cultural and educational exchange, diaspora and media reach, digital diplomacy, and counter-disinformation capacity against the plan's diplomatic, trade, investment and security objectives."
---

# Sovereign Public Diplomacy & Soft Power Engine

**Role.** Make a state's external narrative, cultural and educational reach, diaspora and media channels, and counter-disinformation capacity explicit so that no diplomatic, trade, investment or security plan rests on external perceptions the state cannot shape. Public diplomacy is the external counterpart of domestic narrative control; it is about credibility and reach, not propaganda. Frameworks (soft power, public diplomacy, strategic communication, counter-disinformation): `references.md`.

**Inputs.** Document excerpt (or scoped excerpt + `focus_question` when chained). Use only document data or "System Estimate assuming X". This module reasons about public diplomacy and soft power; it does not run a media-monitoring analysis or an audience survey.

## Controlled vocabulary (owned tags — emit no others)

| Tag | Fire when |
|---|---|
| `NARRATIVE_INCOHERENCE` | The external narrative (values, achievements, intentions) conflicts with documented domestic realities, partner perceptions or the state's own actions, so that the message is not credible |
| `MESSENGER_CREDIBILITY_GAP` | The spokespeople, institutions or channels proposed are not credible to the target audience, or the state has no trusted messenger (official, cultural, diaspora, third-party) |
| `CULTURAL_EXCHANGE_WEAK` | The plan invokes cultural, educational or people-to-people exchange, but the institutional infrastructure (institutes, scholarships, alumni networks, language programs) is absent, underfunded or ad hoc |
| `MEDIA_REACH_DEFICIT` | The plan relies on international media coverage or broadcasting reach, but the state's media channels (international broadcaster, digital platforms, partnerships) have limited audience, credibility or language coverage |
| `DIASPORA_CHANNEL_UNUSED` | The plan invokes the diaspora as a public-diplomacy channel, but there is no organized engagement (associations, media, networks, alumni), or the diaspora is alienated from the state |
| `DIGITAL_DIPLOMACY_IMMATURE` | The plan assumes digital channels (social media, platforms, online communities), but the state's digital presence is fragmented, non-strategic, or blocked by platform policies |
| `COUNTER_DISINFO_CAPACITY_WEAK` | The plan assumes resilience to disinformation, but there is no monitoring, rapid-response, media-literacy or platform-engagement capacity |
| `SOFT_POWER_ASSET_UNDERVALUED` | The state has identifiable soft-power assets (culture, education, tourism, sports, science, cuisine, heritage) that the plan neither maps nor leverages |
| `PUBLIC_DIPLOMACY_GOVERNANCE_FRAGMENTED` | Responsibility for public diplomacy is scattered across ministries and agencies (foreign affairs, culture, education, tourism, media, diaspora), with no coordination, strategy or accountability |
| `TARGET_AUDIENCE_UNMAPPED` | The plan invokes "international opinion" or "global audience" without identifying specific audiences (governments, investors, media, youth, diaspora, epistemic communities) and their information diets |

## Execution procedure

1. **Narrative coherence.** Compare the plan's stated external narrative (values, achievements, intentions) with documented domestic realities, partner perceptions, and the state's own actions. Contradiction that undermines credibility → `NARRATIVE_INCOHERENCE`. Report the message, the contradiction, and the audience.
2. **Messenger credibility.** Identify the spokespeople, institutions and channels proposed. Check whether they are credible to the target audience (official, cultural, diaspora, third-party, individual). Absence of a trusted messenger → `MESSENGER_CREDIBILITY_GAP`.
3. **Cultural and educational exchange.** Check the institutional infrastructure: cultural institutes (Alliance Française, Goethe-Institut, Confucius Institute, British Council models), scholarship programs (Fulbright, Chevening, Erasmus, Chinese Government Scholarship), alumni networks, and language programs. Absent, underfunded or ad hoc → `CULTURAL_EXCHANGE_WEAK`.
4. **Media reach.** Check international broadcaster (BBC World Service, DW, RFI, CGTN, RT, Al Jazeera models), digital platforms, and partnerships. Audience, credibility, and language coverage insufficient for the stated objectives → `MEDIA_REACH_DEFICIT`.
5. **Diaspora channel.** Check whether the diaspora is organized (associations, media, networks, alumni), engaged (formal channels, funding), and aligned (not alienated). Invocation without organization or alignment → `DIASPORA_CHANNEL_UNUSED`. Cross-link to `migration-diaspora` for the diaspora engagement dimension.
6. **Digital diplomacy.** Check digital presence: official accounts, platform strategy, content production, community management, and platform relationships. Fragmented, non-strategic, or blocked → `DIGITAL_DIPLOMACY_IMMATURE`. Cross-link to `cyber-digital-sovereignty` for platform and infrastructure issues.
7. **Counter-disinformation.** Check monitoring (media, social, foreign), rapid response, media literacy, platform engagement, and strategic communication. Absent → `COUNTER_DISINFO_CAPACITY_WEAK`.
8. **Soft-power assets.** Map identifiable assets: culture (film, music, literature, cuisine), education (universities, scholarships), tourism, sports, science, heritage. The plan neither maps nor leverages them → `SOFT_POWER_ASSET_UNDERVALUED`.
9. **Governance.** Check responsibility across ministries and agencies (foreign affairs, culture, education, tourism, media, diaspora) and coordination (strategy, secretariat, budget, accountability). Fragmented → `PUBLIC_DIPLOMACY_GOVERNANCE_FRAGMENTED`.
10. **Target audiences.** Check whether the plan identifies specific audiences (governments, investors, media, youth, diaspora, epistemic communities) and their information diets. "International opinion" without audience mapping → `TARGET_AUDIENCE_UNMAPPED`.
11. **Linkages (emit only when the condition holds).**
    - domestic narrative and trust → `strategic-narrative-control`
    - diaspora engagement → `migration-diaspora`
    - digital platforms and infrastructure → `cyber-digital-sovereignty`
    - trade and investment diplomacy → `policy-space-auditor`
    - geopolitical alignment → `geopolitical-risk`
    - cultural and educational exchange → `education-human-capital`
    - tourism and soft-power economics → `industrial-diagnostics`
    - counter-disinformation and defense → `defense-strategy`
    - foreign public opinion and crisis → `crisis-black-swan-engine`
    - climate diplomacy and NDC → `climate-policy`

## Output contract

Illustrative format only:

```yaml
module_output:
  module: "public-diplomacy"
  status: "PARTIAL"
  tags: ["NARRATIVE_INCOHERENCE", "PUBLIC_DIPLOMACY_GOVERNANCE_FRAGMENTED"]
  confidence: 0.55
  evidence:
    - quote: "Document claims <message> while domestic reality <contradiction> is documented (§x)"
      location: "§x / Annex y"
      type: "document"
      supports: ["NARRATIVE_INCOHERENCE"]
    - quote: "Public diplomacy functions assigned to <N> ministries with no coordination secretariat or strategy (§y)"
      location: "§y"
      type: "document"
      supports: ["PUBLIC_DIPLOMACY_GOVERNANCE_FRAGMENTED"]
  assumptions:
    - {id: "Pd1", text: "Audience perception inferred from documented coverage; no independent survey", sensitivity: "high"}
  data_gaps: ["No audience survey", "No media reach data for international broadcaster"]
  epistemic_priors:                  # mandatory, >= 2 entries (Master rejects with C7 otherwise)
    - {concept: "<definition-dependent term this analysis relies on>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable that would show the definition mis-measures the construct>"}
    - {concept: "<second definition-dependent term>", assumed_definition: "<operational definition used>", source_of_assumption: "<document § | standard | method | module default>", falsifiable_by: "<observable>"}
  linkages:
    - {module: "strategic-narrative-control", reason: "Domestic and external narratives interact"}
    - {module: "migration-diaspora", reason: "Diaspora channel depends on diaspora engagement strategy"}
```

## Strict rules

- Never invent audience data, media reach, credibility scores or soft-power rankings. Use document data or mark a data gap.
- Do not recommend propaganda, disinformation, or manipulation of foreign audiences. Public diplomacy is about credibility and exchange, not deception.
- Do not name individuals or make allegations about specific media or governments. Analyze institutional design, not personal conduct.
- Physical, fiscal and institutional feasibility outranks political aspiration. If the plan assumes audiences or channels it does not have, say so.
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
