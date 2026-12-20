# Political Landscape & Governance Classification (PLGC) v3.0

**Status:** development candidate · 20 December 2026 · not a canonical release or an independently validated dataset.

PLGC v3.0 extends (does not replace) the [v2.0 rules](FRAMEWORK.md), [verification matrix](VERIFICATION.md) and [genealogical security audit (GSA)](GENEALOGICAL_GATE.md) with a national party-system registry and historical classification protocol. The first implementation is [PLGC.SE](sweden/README.md). Politent's core version remains 3.0; this is the version of the optional PLGC module.

## 1. Architecture

```text
PLGC.NationalRegistry → PLGC.GSA (when uncertainty/transition)
     │                        │
     │                        ├─ historical genealogy
     │                        ├─ time-specific declared ideology
     │                        ├─ external multidimensional position
     │                        └─ attributed political practice
     └───────────────────────→ PLGC.A/B (party classification)
                                  │
                                  ↓
                              PLGC.Governance (leadership / cabinet / support)
                                  │
                                  ↓
                              Comparative landscape (time + arena + uncertainty)
```

A party, a parliamentary group, an electoral alliance, a movement, a regime and a government are different analytical units. A public name is an alias rather than a score. A party's original ideological family and current demonstrated position need separate records (Mair and Mudde, 1998). Change and the source of change must be assessed over time, including external shocks and internal decisions (Harmel and Janda, 1994; Collier, 2011).

## 2. National register protocol

1. Set country, period, institutional arena and eligibility/relevance rules before inspecting party ideology.
2. Build an identity roster with stable IDs, aliases, organisation type, dates, source IDs, split/merger/affiliation and documented relevance. Attach election results to the correct year, arena and electoral list. For historical bicameral systems, record chambers separately; no retrospective modern threshold.
3. Record an explicit candidate, unresolved or non-comparable assessment for every admitted entity. Discovery-only records cannot be treated as verified relevance.
4. Distinguish evidence snapshots from effective intervals. Overlapping snapshots are not automatically a continuous classification timeline. Preserve dating uncertainty; do not impute colours between observations.
5. Apply GSA before committing a colour when name, history, programmes, expert data or actual conduct diverge. Independently document party-specific actions and government compromises. A coalition member's ideology is never inherited from its partners.
6. Assign Layer A and B independently; apply government composition only afterward. Opposition/support status does not establish a party's family.
7. Publish source IDs alongside each assessment; maintain counterevidence, uncertainty, reviewer and version. Do not equate admission, party self-description, expert estimate, reported ideological classification or coded observation.

### Layer A: nominal family/pattern

The [v2.0 palette](palette.json) is preserved. No new ideological colour is introduced. Dark blue requires evidence of the strict welfare-reformism distinction; economic right alone does not determine it. Brown family has independently identified radical/extreme/fascist-right subtype in Layer B, not an automatic Fascism label. The brown-led blue-partner composite uses **vertical** blue stripes. Blue-led brown-partner composite retains existing diagonal brown stripes. Purple is a centre–green coalition, not a party. Dotted white is a regime-level dictatorship overlay, never bestowed on a party by religion or coalition alone.

New dispositions in the national-register data (not new colours):
- `supported_provisional`: a sourced candidate family; explicitly mark provisional in exploratory diagrams.
- `unresolved`: competing placements, incomplete evidence or contested transition; no final fill.
- `not_comparable`: epoch/institution incompatible without methodological recalibration; no final fill.
- `outside_palette`: issue-based/agrarian formation not adequately represented in original nominal palette; no invented fill.

Neither missing evidence nor a party label permits default silver. No numerical distance is implied between colours. Rendering is contingent on the full evidence and governance rules, not on party votes alone.

### Layer B: precise independent codes

**Pop / RadH / ExtH / Fac** retain the definitions and four-state evidence statuses of [v2.0](FRAMEWORK.md). Pop can occur left or right. General descriptors such as “far right” or “högerextrem” do not on their own establish the technical ExtH code. RadH, ExtH and Fac require their own period-specific positive evidence (Mudde, 2004; Mudde, 2007; Griffin, 2012). Historical origins trigger investigation, not automatic current code inheritance.

## 3. Historical comparability gate (PLGC.HCG)

Before using a contemporary left–right palette, verify comparable franchise, representative arena, policy vocabulary, welfare-state institutions and democratic context. If not comparable, record contemporaneous dimensions (taxation, state intervention, trade, political rights, executive/assembly power, religion, national alignment) and period-specific qualitative profile; mark `not_comparable`. Do not recast an eighteenth-century faction as modern social democratic, neoliberal or fascist simply from one policy.

## 4. Release gates

- **G-Roster:** independent electoral/historical scope reconciliation, exclusion log, stable identity crosswalk.
- **G-Evidence:** date-bounded GSA complete, opposing evidence considered, CHES/MARPOR/primary documents correctly attributed, no back-casting; source locators, full readings and human coder.
- **G-A/B:** validated palette mapping; no unsupported subtype, unresolved vs outside-palette distinguished.
- **G-Gov:** documented cabinet and material support; distinguish executive tenure, caretaker, coalition and episode boundaries.
- **G-HARP:** RefA under Pius Codex Appendix O, including original-source identification, full reading, Harvard references, manual checks and validation gate, then independent reviewer approval.

This v3.0 draft only passes structural checks. Thresholds for relevance, the specific gates and palette mapping are synthetic PLGC design conventions, not validated scientific scales. Raw observations do not prove ideological change, voter movement or causal effects.

## References

- Mair, P. and Mudde, C. (1998) The Party Family and Its Study. Annual Review of Political Science 1, 211–229. Available at: https://doi.org/10.1146/annurev.polisci.1.1.211 (Accessed: 2026-12-20).
- Harmel, R. and Janda, K. (1994) An Integrated Theory of Party Goals and Party Change. Journal of Theoretical Politics 6(3), 259–287. Available at: https://doi.org/10.1177/0951692894006003001 (Accessed: 2026-12-20).
- Collier, D. (2011) Understanding Process Tracing. PS: Political Science & Politics 44(4), 823–830. Available at: https://doi.org/10.1017/S1049096511001429 (Accessed: 2026-12-20).
- Mudde, C. (2004) The Populist Zeitgeist. Government and Opposition, 39(4), 541–563. Available at: https://doi.org/10.1111/j.1477-7053.2004.00135.x (Accessed: 2026-12-20).
- Mudde, C. (2007) Populist Radical Right Parties in Europe, chapter 6. Available at: https://www.cambridge.org/core/books/abs/populist-radical-right-parties-in-europe/populist-radical-right-democracy/8FD7C41B3BDC2BA410C6A0AFD25894F9 (Accessed: 2026-12-20).
- Griffin, R. (2012) Studying Fascism in a Postfascist Age. Fascism, 1(1), 1–17. Available at: https://doi.org/10.1163/221162512X623601 (Accessed: 2026-12-20).
- Rovny, J., Polk, J., Bakker, R., Hooghe, L., Jolly, S., Marks, G., Steenbergen, M. and Vachudova, M. A. (2025) The 2024 Chapel Hill Expert Survey on political party positioning in Europe: Twenty-five years of party positional data. Electoral Studies, 97. Available at: https://doi.org/10.1016/j.electstud.2025.102981 (Accessed: 2026-12-20).
- Manifesto Project (2026) Manifesto Coding Instructions, 5th re-re-revised edition. Available at: https://tools.manifesto.wzb.eu/down/papers/handbook_2026_version_5.pdf (Accessed: 2026-12-20).

See also [v2.0 source registry](sources.json) and [PLGC.SE reference registry](sweden/REFERENCES.md). Full RefA pending.
