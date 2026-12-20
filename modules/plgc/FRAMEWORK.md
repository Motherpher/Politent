# PLGC v2.0 — normative rulebook

## 1. Scope and units

Classify a time-indexed **party** first; then assemble the **legislature** and **executive/support constellation**, finally render a separate **regime** layer when justified. One record per party–country–period; retain stable party_id and source-specific identifiers, geo_id, election_id, institution and time interval [start, end). No party-family or regime assignment solely by association. Use lower house in parliamentary systems; specify the institution, not an arbitrary national aggregate.

Distinguish observations (official seats, cabinet list, parliamentary decision), estimates (CHES expert positions), authored or coded policy claims (party manifestos), model judgements (families, subtype, precision), and effects (evaluations or measured outcomes). Date each source and record measured period separately from access date. Do not silently fill missing values. Use source registry keys. (Döring et al., n.d.; Rovny et al., 2025).

## 1a. Genealogical security gate

Before a final Layer A or B assignment, trigger PLGC.GSA on uncertain, contradictory, stale, or changed party evidence. Preserve separate party origin, internal self-description, external position and actual political practice; see [Genealogical Security Audit](GENEALOGICAL_GATE.md) for activation, decision, dated counterevidence and C/L cases. Party name is metadata, not a classification input. This is a pre-classification gate, not a third visual layer. (Mair and Mudde, 1998; Harmel and Janda, 1994; Collier, 2011.)

## 2. Layer A — base party classification

| Family | Rule (model-specific operationalisation) | Established anchor |
|---|---|---|
| Black: anarchism | Explicit and sustained repudiation of legitimate state authority, not merely decentralisation, protest or libertarianism. If no comparable party, leave unclassified. | SEP, Anarchism |
| Dark red: socialist left | Socialist/communist family evidence plus contemporaneous evidence of socialist economic transformation, public/social ownership or structurally redistributive politics. Do not infer revolutionary doctrine from family alone. | ParlGov family; CHES economy; MARPOR 403/404/413/503 |
| Rose: social democracy | Social-democratic family plus continued reformist commitment to collective social protection and redistribution; historical family alone cannot settle present policy. | ParlGov; MARPOR 503/504 vs 505; CHES |
| Green: ecological | Green/ecologist family and ecology as organising policy priority; CHES climate/environment salience, not a single environmental promise. | ParlGov; CHES; MARPOR 501/416.2 |
| Silver: liberal centre | Liberal/centre family evidence and current liberal-centrist political programme; a market-liberal centre party need not be exactly at CHES 5. Competing evidence triggers review. | ParlGov; CHES economic and cultural dimensions |
| Lighter navy: classical/reformist right | Conservative, Christian-democratic or other documented right family **and** substantive, sustained welfare-maintenance/expansion reforms (see section 3). | ParlGov; CHES; MARPOR 504; Pierson |
| Dark navy: neocapitalist right without welfare reformism | Established right plus dominant market orientation **and** a completed, scope-defined welfare audit establishing absence of substantive welfare reformism/structural retrenchment under the user's strict definition. Not a synonym for all conservatism or liberalism. | CHES; MARPOR 401–405/504–505; Pierson; OECD SOCX; exact split is PLGC synthesis |
| Dark brown: far right | Current evidence of radical/extreme/fascist right ideological family; specify evidence-supported B codes separately. Pop alone never turns a party brown. | Mudde (2007); Rooduijn et al. (2024); Griffin (2012) |

When multiple family claims are credible, record alternative candidates and reasons, not forced ordering. Agrarian/regionalist, ethnic, single-issue, personalist and other families may fall outside this palette: map only if contemporaneous evidence justifies it or use unclassified (no fabricated colour). Do not use any existing ideological colour as a missing-data swatch. All hex values are the original project convention, not a universal political colour scale. The categorical palette is not a distance metric; black is not a numerical political endpoint.

## 3. Economic and welfare gate for the blue shades

A. Establish broad right family using at least independent comparative source + dated contemporary evidence. CHES lrgen and lrecon record 0–10 positions (5 centre); read lrecon, spendvtax, deregulation, redistribution separately. Do not sum them into an invented ideology score. For exploratory flag only, compare lrecon > 5 and direction of the three corroborators; document counterevidence. Test sensitivity to thresholds 6, 7 and 8 without turning any threshold into an externally validated boundary.

B. Record policy evidence separately using the Manifesto Project coding vocabulary (e.g. 401 market economy, 402 incentives, 403 regulation, 405 mixed economy, 503 equality, 504 social welfare maintenance/expansion, 505 limitation, 506/507 education). Formal MARPOR replication requires the complete manifesto, quasi-sentence segmentation, trained coders and data release version; examples are not frequency estimates.

C. Before choosing a subtype, audit a fixed time window and domains: health, social services/elder care, pensions, unemployment/social assistance, education and housing. In each domain record eligibility/coverage, benefit adequacy or service capacity, financing (public/private), delivery (public/private), and redistribution/risk pooling. Record each item as expansion/maintenance, limitation, mixed, neutral, not applicable or unknown; store baseline, policy design, legal status, implementation evidence, magnitude evidence, attribution and counterevidence. Compare like-for-like: inflation, demographics and economic cycle for expenditures; SOCX is a measure of social expenditure, not a party score or provider-mix measure (OECD, n.d.). Separate pledge, proposal, adopted/voted, implemented and observed outcome. Do not equate lower taxes, outsourcing, private providers, tougher eligibility, or spending changes alone to absence of welfare reformism.

D. Two auditable gates, assessed by independent reviewers:
- Light blue: positive evidence of substantive, sustained welfare reformism (maintenance/expansion of entitlements, accessibility or public protection, with significant programme/implementation evidence beyond isolated rhetoric); specify domains, counterevidence and magnitude. For opposition parties, assess proposed programme separately and mark practice unobserved, not absent.
- Dark blue: positive evidence of marketising/retrenchment orientation **and** comprehensive contemporaneous audit sufficiently demonstrating absence of substantive welfare reformism under this definition. Silence or incomplete coverage is not evidence of absence.
- If mixed, insufficient, or either gate uncertain: broad right may be established, subtype remains `right_subtype_unresolved`, with both plausible candidates. Do not display a definitive light/dark fill. If a substantial reform is verified, a strict absence claim must be reopened. Do not automatically convert any welfare pledge into light blue.

This is a qualitative, scope-dependent new classification rule, not a validated CHES threshold, universal welfare definition, weighted index or causal model. Record independent coded assessments and disagreements. See Pierson (1996) for the analytical distinction between retrenchment and expansion.

## 4. Layer B — precision codes

Codes are independently assessed categorical flags, not mutually exclusive and not a mandatory radicalisation path.

| Code | Necessary evidence | Not sufficient |
|---|---|---|
| Pop | Ideational populism: recurring moral people–elite antagonism and claim that politics should enact a singular popular will; triangulate The PopuList, programme, speeches. | Anti-government rhetoric, direct democracy, angry voters or populist style alone. |
| RadH | Nativist and authoritarian ideology challenging liberal rights/pluralism; party may accept electoral procedures. | One restrictive immigration or crime policy, high GAL–TAN, coalition with a radical-right party. |
| ExtH | Affirmative, attributable evidence of rejecting democratic fundamentals (e.g. competitive elections and democratic political equality); distinguish opposition to liberal constraints from rejection of democracy itself. | Radical right label, broad far-right dataset tag, authoritarian rhetoric alone. |
| Fac | Evidence of revolutionary regenerative ultranationalism, anti-pluralist vision of national rebirth; specialist literature and directly attributable organisational/ideological evidence. | Nationalism, authoritarianism or ExtH alone; guilt by association. |

(Mudde, 2004; Mudde, 2007; Mudde, 2019; Rooduijn et al., 2024; Griffin, 2012). Code states: supported, borderline, not_supported (checked evidence does not support positive classification), not_assessed (missing/insufficient review). None means permanent absence. The PopuList's broad far-right coding does not automatically distinguish RadH/ExtH/Fac; verify subtype directly; apply documented years. No extrapolation beyond dataset coverage without contemporary evidence.

## 5. Executive aggregation

Assign each party a role: cabinet, documented regular parliamentary support, opposition, or unknown. Define leader by prime minister and formal coalition leadership; record source and do not infer leadership from vote share. Stable confidence/budget support documented by agreement or equivalent evidence qualifies; ad hoc issue votes or far-right presence in the chamber do not. For leadership ambiguity, output unresolved. Separate membership from support, seat basis from date of cabinet composition, and nominal cabinet-plus-support seats from guaranteed votes; caretaker status explicitly separate. (ParlGov codebook).

| Style | Deterministic condition |
|---|---|
| Solid party-family colour | All cabinet-plus-regular-support parties same family (including a single-party cabinet); mixed right shades retain distinctions. |
| Purple | Both centre-liberal and green families in governing constellation; no other families. |
| Blue base / brown diagonal stripes | Right-family leader with at least one far-right cabinet or documented regular-support party. Brown stripes at 45 degrees. |
| Brown base / blue vertical stripes | Far-right leader with at least one ordinary right-family cabinet or documented regular-support party. Blue stripes strictly vertical, 90 degrees. |
| Mixed horizontal bands | Other documented mixed configurations; leader family as base and family list as bands (categorical, not proportional). |
| Unresolved | Unknown leader, unknown support role/family materially affecting result; missing fill if uncertain. |

Patterns do not assert identical ideology or assign a code to every cabinet party. Codes on a government cell are derived from supported participating-party codes with role and party attribution; do not aggregate opposition codes. If participants have unresolved candidate colours, retain a style only if invariant across every plausible mapping; mark unsettled participants and provisional result. If the leader's broad right is known but its shade is unresolved, style may still be resolved (blue/brown) while base hex remains null/candidate shades. Do not invent a third shade. Provisional inputs yield provisional derived outputs.

## 6. Regime overlay

Use V-Dem Regimes of the World (Lührmann et al., 2018) to assess whether regime is liberal/electoral democracy or electoral/closed autocracy; preserve original category, uncertainty and year. Do not classify a government as a dictatorship from party colour. A white field with blue dots requires separately assessed right/far-right/religious-right authoritarian ideology; white with red dots requires separately established left authoritarian ideology. Religion alone is insufficient to derive right orientation. Unknown autocratic ideology means unresolved; no dot colour inferred. Ordinary party/gov cells do not inherit an autocracy label.

## 7. Time-series rendering and evidence

Use actual government appointment, change of coalition/regular support/leader, resignation/caretaker or regime-change dates. Retain elections as separate events. For 2000 opening period identify government already in office. Intervals half-open [start,end); cut at actual events; unknown intervals are explicitly missing. Show separate parliamentary composition and governing constellation, proportional temporal width, exact dates in underlying data, and as-of date. Neither coloured transitions nor sequence establish a causal escalation, inevitability, or ordinal extremity. Treat time-varying expert estimates as dated; no forward/backfill without policy validation. Historical mapping of 2000 onward is not yet performed.

## 8. Provenance and review

Required evidence item: source_id, exact location/variable, time reference, author, type, proposition, supports/contradicts/neutral, scope/attribution, coder, coding date, certainty and counterevidence. Use official institutions for observed outcomes; independent comparative research for estimates/ideological coding; party sources for programme/intention; secondary reporting for context. Assess source adequacy per claim rather than arbitrary global rank. Record each decision, rule ID, alternatives, missing fields, version and reviewer. MinRA-style source check is recorded in the source registry; complete HARP reference audit, independent coding and public provenance/rights clearance are outstanding. No claim of external empirical validation.
