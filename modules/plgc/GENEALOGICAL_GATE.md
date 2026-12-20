# PLGC.GSA — Genealogical Security Audit (v2.0)

**Purpose:** safeguard final party colour when self-label, political lineage, current positions and political practice diverge. Required on uncertainty; it is an analytical submodule before Layer A/B, not a third visual layer. A label, origin, affiliation or coalition alone cannot establish current ideology.

## Established grounding

Mair and Mudde (1998) assess four distinct approaches to party families (origins/sociology, transnational affiliation, policy/ideology and name) and favour investigating origins and ideology in parallel. This supports distinct lineage and political-content records; it does not prescribe a colour. Harmel and Janda (1994) examine party change through decisions, leadership/factions and external stimuli. Collier (2011) provides a within-case method for diagnostic evidence situated in a temporal sequence. CHES longitudinal waves and MARPOR manifestos support comparable observations. The exact mandatory gate, criteria and output are original PLGC design, not a published instrument.

## G0 — activation (any trigger)

- Provisional or unresolved family, welfare subtype or precision code due to uncertainty.
- Different indication from internal self-description/historical name or current measured policy; disputed or competing placements.
- Material disagreement between independent sources or economic and cultural dimensions; no single-axis compression.
- Rename, merger, split, substantial programme change, altered leadership/coalition/support strategy, or observed change that could alter classification. A change in partners alone triggers review, not reclassification.
- Missing, stale, inconsistent or non-comparable data around a transition; do not treat lack of data as change.

## G1 — separate parallel traces

| Trace | Evidence | Output |
|---|---|---|
| Genealogical origin | founding documents, historical programmes, organisational lineage, splits/mergers, independent historical research | family of origin, dated identity/crosswalk |
| Internal self-description | congress decisions, party programmes, texts in force at each period; party name recorded as metadata | declared ideology, goals, values, dates |
| External ideology position | CHES comparable wave and item anchors, MARPOR coded content, comparative qualitative literature | dated multidimensional position with uncertainty |
| Political practice | party motions, votes by proposal point and competing reservation, coalition agreements, budgets, government proposals, enacted legislation, implementation/impact studies | attributed actions and distinct outcome evidence |
| Political affiliations/relational position | transnational party membership, coalition and documented support | context and relationship, never proof that partners share ideology |

For each evidence item: source_id, exact locator, document/event date, effective date, scope, position or action, type, attribution, supports/contradicts/neutral, coder, uncertainty. Record self-description and external position even when divergent. Start at party origin (historical context) but build timeline for each mandate from 2000, plus changes within a mandate. Do not equate name change with ideological change. Preserve comparable variables only; never back-cast CHES 2024 to earlier dates or infer a movement from a single cross-section. Date intervals and uncertainty; separate actual shift from change of measurement, change of coalition and change of rhetoric.

## G2 — assess divergence without presupposing answer

Compare traces on economic/state-market, welfare entitlement/redistribution, sociocultural and rights axes, institutional pluralism and democracy, ecological priorities, and governance role. Use CHES common anchors, MARPOR manual, qualitative case evidence. Do not take a single average, use a party name as an input score, or arbitrarily prioritise one axis over another. Compare behaviour over multiple policy domains and sources; government votes can reflect coalition discipline, so distinguish party-specific preference from negotiated government action. Test alternative explanations: stable identity with policy drift, different economic/cultural axes, temporary strategy or external constraint, genuine ideological repositioning, data artefact, and mixed practice. Causal claims require separate process-tracing evidence, not merely temporal order.

## G3 — explicit disposition

Record one of not_triggered / review_required / resolved_after_review / unresolved_after_review, trigger reasons, candidates, contradictions, checked historical periods and independent reviewer. To resolve: contemporaneous internal and independent external traces, role-appropriate practice (no enacted requirement for an opposition party), coverage of central domains including counterevidence, and reviewed explanation of candidate choice. Retain origin and declared identity in distinct fields. If evidence conflicts or is incomplete, withhold definitive colour; report candidate colours with broad verified axes where possible. Do not add a grey/silver missing colour (silver is meaningful). Layer B precision only if individually supported. A later source triggers a versioned amendment; preserve past assignments and time intervals.

## G4 — downstream sensitivity

Where candidate party colours disagree, calculate possible governing styles under all plausible mappings; a style invariant under material alternatives may be retained as provisional while unresolved party fills remain missing. Unknown regular support role can alter the style and blocks a definitive result. No assumption that party ideology changes when government aggregation changes. For M-led government with established right leader and documented SD far-right support, C/L silver or blue candidates do not erase the diagonal brown pattern, while M's precise blue shade is unresolved. 

## First cases: C and L (partial audit)

| CHES 2024 variable (0–10, item-specific anchors) | C | L | M (comparison) |
|---|---:|---:|---:|
| General left–right | 5.95 | 6.74 | 7.58 |
| Economic left–right | 7.84 | 7.32 | 7.89 |
| Tax reduction over services | 7.50 | 6.75 | 8.00 |
| Market deregulation | 8.53 | 7.33 | 8.27 |
| Opposition to redistribution | 6.58 | 6.26 | 7.32 |
| GAL–TAN (high = traditional/authoritarian) | 2.95 | 4.47 | 6.47 |
| Restrictive immigration | 3.42 | 6.79 | 8.47 |

CHES 2024 final v2 Sweden party_id 1603 (C), 1604 (L), 1605 (M), same verified dataset digest as M calibration; values kept unrounded in genealogy_cases.json. C is 0.05 points below M on economic left–right and 0.27 above M on deregulation, but 3.53 below M on GAL–TAN; these are descriptive differences, not statistical significance or proof of identical ideology. L is on the economic right but nearer centre on GAL–TAN. Cultural liberalism and economic market orientation can coexist.

### C: lineage and self-description versus contemporary positioning
- 1957: party history reports change from agrarian/Bondeförbundet identity towards a named centre position; original label records a historical ambition, not current placement (SE_C_HISTORY).
- 2013: official programme explicitly supports market economics, enterprise and a common tax-financed welfare system (SE_C_PROGRAM_2013, p. 18).
- 2019: C and L, with S and MP, agreed to a reform including removal of the additional top income-tax band (SE_JAN_2019, government memorandum/proposal). This demonstrates economic policy affiliation across government blocs, not the coalition's complete ideology or the final vote.
- 2024: comparative expert placement is economically right, culturally liberal; near M on the economic axis, not on all axes.
- January 2026: C explicitly conditions support/government participation on tax reductions, including for low/middle incomes and employer contributions (SE_C_TAX_2026).
- 26 May 2026: C supports committee proposal on main activity-requirement vote (24 yes vs V reservation); in separate point 6 C votes against rejecting its own monitoring/evaluation proposal, 24 no (SE_SOU29_VOTE1; SE_SOU29_VOTE6). Both items must be preserved; C is not identical to L/M on every part of the law.

### L: lineage and self-description versus contemporary positioning
- Liberal historical lineage; Folkpartiet Liberalerna changes name to Liberalerna 22 November 2015 (SE_L_RENAME). 2025 party programme p. 39 declares social-liberal identity, economic freedom and social protections (SE_L_PROGRAM_2025).
- 2018 budget motion explicitly proposes removing the top tax band (SE_L_TAX_2018). 2019 January Agreement proposal (SE_JAN_2019) shows cross-bloc market reform.
- 2022: enters M/KD/L government with SD parliamentary cooperation (SE_TIDO_2022). This is observed political alignment, not an automatic transfer of SD ideology to L.
- 2024: expert placement is economic right and culturally near centre, more restrictive immigration than C.
- June 2026: L proposes halving the state income tax in steps and education/research investment (SE_L_TAX_2026), a party demand, not enacted evidence.
- 26 May 2026: L supports the committee proposal on activity requirements (16 yes vs V reservation) and rejects C monitoring/evaluation reservation (16 yes to committee proposal), as separately recorded (SE_SOU29_VOTE1; SE_SOU29_VOTE6).

### Gate result

For both, historical identity and an economically market-right position are supported; unqualified silver cannot be accepted by default. Candidates are silver (liberal family and multidimensional policy rationale, requiring review) or blue (contemporary right political profile; exact welfare subtype unresolved). Do not conclude dark blue from market placement alone or downgrade cultural liberalism because of a conservative partner. Status review_required; no definitive colour. No longitudinal CHES trend or broad welfare/roll-call audit yet: the dated examples are selected events, not proof of when/how much either party shifted. This is a partial audit to demonstrate the safeguard.

References: Mair and Mudde (1998); Harmel and Janda (1994); Collier (2011); CHES (2024); Centerpartiet (n.d., 2013, 2026); Liberalerna (2015, 2025, 2026); Sveriges riksdag (2018, 2026); Regeringskansliet (2019, 2022). Full links, access dates and evidence scope in sources.json.
