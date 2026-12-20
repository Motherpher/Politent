# First calibration: Moderata samlingspartiet (M), Sweden

**Assessment date:** 20 December 2026. **Evidence window:** CHES 2024 wave, selected government legislation 2025–2026 and 2026 party programme. **Status:** documented single-coder calibration, not full-period welfare assessment or independently reviewed classification.

## Step 1 — party lineage and identity

ParlGov party ID 657 classifies M as conservative (ParlGov, n.d., PARLGOV_M). CHES country 16, party_id 1605, family 2. This anchors historical party identity, not current right subtype. Crosswalk: SE:M. Evidence of conservatism plus current position is necessary.

## Step 2 — expert placement

CHES 2024 final v2, row country=16, party_id=1605. The electionyear field 2022 refers to prior election context, not survey year. Expert estimates are on 0–10 scales with item-specific anchors; they are not votes, ideological probabilities or policy outcomes. Values rounded only here.

| Variable | M | Interpretation of high end |
|---|---:|---|
| lrgen | 7.58 | General right |
| lrecon | 7.89 | Economic right |
| spendvtax | 8.00 | Prioritises lower taxes over improved public services |
| deregulation | 8.27 | Supports market deregulation |
| redistribution | 7.32 | Opposes redistribution from rich to poor |
| galtan | 6.47 | Traditional/authoritarian relative to libertarian/postmaterialist |
| immigrate_policy | 8.47 | Restrictive immigration policy |
| multiculturalism | 8.05 | Assimilation rather than multiculturalism |
| civlib_laworder | 8.70 | Law and order over civil liberties |
| nationalism | 7.10 | Nationalism rather than cosmopolitanism |
| judicial_independence | 1.13 | Government influence on judiciary (low score favours independence) |
| executive_power | 5.17 | Unconstrained executive |
| people_v_elite | 0.92 | People rather than elected officeholders decide |
| anti_elite_salience | 2.33 | High importance of anti-establishment rhetoric |

Source: CHES_CODE, CHES_2024_DATA; raw extraction in moderaterna.json. The dataset was retrieved via mirror and byte-checked against the published official release asset SHA-256 (source record). Codebook names PEOPLE_VS_ELITE and ANTIELITE_SALIENCE correspond to CSV people_v_elite and anti_elite_salience. The different anchors matter: higher numbers do not all measure the same construct. No mean or composite radicalism score used. General and economic right convergent; market orientation well supported. The right subtype is still open: no CHES question tests complete absence of welfare reformism.

**Sensitivity:** with an exploratory lrecon threshold of 6 or 7, M passes; at 8 it does not (7.8947368). Thus an arbitrarily rounded single score cannot establish the shade; all policy corroborators favour market orientation but need domain-level welfare evidence.

## Step 3 — programme and delivered-policy triangulation

| Evidence | Status and attribution | Model interpretation | Limits |
|---|---|---|---|
| M's 2026 election manifesto: healthcare access/guarantee, elderly care funding and other public-service commitments | Party programme (SE_M_2026; healthcare section) | Potential welfare maintenance/expansion; illustrative MARPOR 504 | Not an expenditure or enacted reform; no full manifesto segmentation or shares |
| New social services act, proposition 2024/25:89, decision 20 May 2025 (SoU23) | Coalition government proposal and adopted Riksdag decision, not sole M policy | Prevention, accessibility and potential service provision without individual needs assessment; evidence against blanket absence of reform | Actual reach, eligibility consequences, costs, implementation and M-specific counterfactual not measured |
| Social assistance activity requirement, decision 26 May 2026 (SoU29), effective 1 July | Coalition-government proposal and adopted Riksdag decision with specified exemptions | Additional eligibility conditionality; possible retrenchment dimension | Does not establish reduced spending or realised exclusion/outcomes; not solely M attributable |

The evidence cuts both ways. A selected policy case is insufficient to establish the **substantive and sustained** welfare reformism gate, but presence of reforms defeats the shortcut that market orientation means no welfare policy. To distinguish the blue shades complete a domain-by-domain programme, parliamentary roll-call, budget, entitlement, implementation and outcome audit; assess pro/contra M attribution in coalition policy. Neither dark nor light blue is confirmed by the present scope. This is a conservative classification outcome, not a claim that the acts are equivalent in magnitude, and not a normative evaluation of their merits.

## Step 4 — political precision

- Pop: **not_supported in the checked evidence**. The PopuList 4 Sweden table does not list M, while CHES reports low anti-elite salience and a preference for representative decisions. Neither proves absence for all time; full qualitative assessment remains pending (Mudde, 2004; POPULIST_4; CHES_CODE).
- RadH: **not_assessed**. Restrictive immigration/cultural and law-and-order scores are relevant indicators but do not alone establish the required nativist-authoritarian ideology; the low score on government influence on courts is a counter-indicator to a simplistic inference. Do not attach RadH merely due to SD cooperation.
- ExtH and Fac: **not_assessed**. No specialist/democratic rejection/fascist ideology audit in this calibration; no positive labels. Do not infer support for extremist or fascist principles by association.

## Step 5 — result and propagation

Party M: conservative, strong market-oriented economic right; strict subtype `right_subtype_unresolved` (light or dark navy candidates). No confirmed brown party classification. Layer B: no positively supported code in this check (unknown distinct from absent).

Sweden 20 December 2026 provisional fixture: M-led cabinet consists of M, C, KD, L (136 election-basis seats), SD as external support (62), nominal combination 198/349; actual votes are not guaranteed. The government **style** is right-led brown diagonal stripes on an unresolved blue base, conditional on the provisional SD family and documented support role. The exact blue shade is withheld. C and L's preliminary silver inputs are now withheld pending the genealogical security audit; the right-led brown diagonal style is invariant under their silver/blue alternatives. M does not acquire SD's Pop/RadH codes: government annotation attributes them to SD (support). Source: SE_ELECTION_2026, SE_CABINET_2026, SE_PROGRAMME_2026, POPULIST_4. Government result is provisional, since non-M party assessments have not undergone full validation.

## References and reproduction

ParlGov (n.d.), Sweden: Moderate Party, ID 657; CHES (2024), CHES 2024 final v2; CHES (2025), 1999–2024 codebook; Moderaterna (2026), Valmanifest; Sveriges regering (2025), prop. 2024/25:89; Sveriges riksdag (2025), SoU23; Sveriges riksdag (2026), SoU29; Manifesto Project (2026), coding instructions; Mudde (2004, 2007); Rooduijn et al. (2024), The PopuList; The PopuList (2026), version 4.0; Pierson (1996); OECD (n.d.), SOCX. Full titles, URLs, date, scope and integrity metadata in sources.json. Raw party row selected variables and observations in moderaterna.json. For re-extraction use the official CSV with the exact digest in sources.json; do not use the election-year field as survey wave. Independent human coder and comprehensive welfare audit pending.
