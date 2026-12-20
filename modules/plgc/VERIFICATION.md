# Component verification register — 2.0 development candidate

**Interpretation:** grounded = a recognised source supports the underlying construct; adapted = PLGC operationalises it; unresolved = validation or sufficient evidence remains absent. All model-specific colours, patterns, combination logic and thresholds are original conventions, not borrowed scientific standards.

| Component | Recognised basis (source IDs) | What is verified | What remains to validate |
|---|---|---|---|
| Entity and temporal keys | PARLGOV_CODE; CHES_2024_DATA | Stable party and cabinet/election concepts; source-specific IDs | Crosswalk all countries, splits and mergers |
| Genealogical gate | MAIR_MUDDE_1998; HARMEL_JANDA_1994; COLLIER_2011; CHES_CODE; MARPOR_MANUAL | Established origins/ideology distinction and temporal party-change research; PLGC gate is an adaptation | Full historical trajectories and independent reviewer, validate C/L candidates; no inference from name, partner or one axis |
| Anarchism | ANARCHISM_SEP | Distinct theory of state legitimacy | Applicability and inter-coder coding |
| Socialist, social democratic, green, liberal, Christian-democratic, conservative party families | PARLGOV_CODE; CHES_CODE; MARPOR_MANUAL | Established family taxonomy and independent dimensions; family coding not historical trajectory | Map additional families; time-specific classification |
| Economic/cultural axes | CHES_ARTICLE; CHES_CODE; CHES_2024_DATA | Variable anchors and reproducible M observation | Expert sample uncertainty; cross-wave harmonisation |
| Welfare subtype | MARPOR_MANUAL; PIERSON_1996; OECD_SOCX | Expansion/limitation, policy content; programme/social spending distinctions | The PLGC light/dark criterion is new; full domain audit, reliability, sensitivity; no numeric cut presented as consensus |
| Pop | MUDDE_2004; POPULIST_METHOD; POPULIST_4 | Ideational classification and independent expert list | Party-time qualitative checks |
| RadH | MUDDE_2007; POPULIST_METHOD | Distinction between liberal constraints and election acceptance | Subtype adjudication; PopuList broad tag alone insufficient |
| ExtH | MUDDE_2007; MUDDE_2019; POPULIST_METHOD | Conceptual distinction of rejection of democratic foundations | Direct evidence, specialist adjudication; no mechanical classification |
| Fac | GRIFFIN_2012 | Recognised but debated fascism framework | Independent historical/ideological evidence and reviewer |
| Cabinet, regular support, opposition, leader and caretaker | PARLGOV_CODE; official national records | Separately observable role and date concepts | Verify each date, agreement and seat basis |
| Purple, stripes, bands, palette | Adapted PLGC convention | Deterministic semantics, direction and role; test synthetic counterexamples | User semantic approval, perceptual contrast/accessibility, historical data validity |
| Dotted regime overlay | ROW_2018 | Independent regime classification; regime ideology not inferred | Explicit regime-year data/uncertainty and independent ideology audit |
| Timeline | PARLGOV_CODE | Cabinet starts/terminations distinct from elections; event-based construction | Dates and gaps from 2000; no causal claims |
| Evidence and uncertainty | CHES_CODE; POPULIST_METHOD; MARPOR_MANUAL; Politent 3.0 architecture | Independent observation, estimate and qualitative coding concepts | Reviewer reliability; source-level audit and version tracking |

## Required validation before canonical release

1. **Content validity:** two independent coders use the same frozen rulebook, source registry and predeclared periods (include multiple countries and parties, disputed and near-boundary cases). Retain raw labels, reasons, evidence, uncertainty and adjudication. Do not train and validate on the same M case.
2. **Convergent and discriminant validity:** compare family labels to ParlGov, current positioning to CHES and MARPOR, far-right/populism to The PopuList and specialist evidence; regime to RoW; role to cabinet registers. Tests are not independent if a comparator was used as the input. Hold out sources or cases. Report disagreement explicitly. Do not expect economic and cultural dimensions to coincide.
3. **Reliability:** two blind coders; report raw agreement, per-category confusion matrix and Cohen's kappa (or Krippendorff's alpha if suitable for missing/multiple coders); do not suppress rare-class uncertainty. Pre-register acceptable performance and adjudication rules before seeing results. Run welfare-domain sensitivity using scope, time window, magnitude, and threshold alternatives. No performance number yet.
4. **Negative and invariance tests:** populist left not brown; far right opposition not governing stripe; family unchanged by support partners; missing welfare evidence cannot become dark blue; same input order gives same derived result; cabinet support not counted twice; correct vertical stripe; dictatorship never inferred from far-right classification; unknown status not a false negative.
5. **Historical validation:** 2000-onward government timelines, start/end events, caretaker and unknown intervals, changing family, country-specific institutions, independent backtest; no interpolation as ground truth.
6. **Publication gate:** human reviewer, complete HARP RefA (reference completeness, original source, exact locators, applicable dates, conflicting evidence, rights), data/licence assessment, lineage and visual accessibility. This draft is not final or independently validated.

The three-country fixture tests transformation logic only. It is not a representative sample or evidence that its provisional family inputs are correct. In particular party family/subtype labels outside the M calibration require individual evaluation. The M case supports broad right placement, not the strict dark-blue conclusion. The complete reference inventory (author, year, title, source link, access date, claim scope) is in sources.json.

## Technical check

Local Python standard-library execution on the staged files, 20 December 2026: all 12 initial unit tests passed (including the three fixture output assertions). This validates code behaviour only, not the empirical input classifications, external links or final publication eligibility.

Genealogical gate extension: 15/15 local standard-library tests passed, including three additional tests for unresolved participants, an ambiguous leader, and refusal to mark an unresolved genealogy as reviewed. This does not establish empirical accuracy.
