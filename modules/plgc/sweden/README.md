# PLGC.SE — Swedish historical and contemporary party register

**Module version:** 3.0.0 | **Reference date:** 20 December 2026 | **State:** AI-assisted development candidate; exploratory registry, not final classification.

## Scope

Historical party-system formation from the Age of Liberty (1719–1772) through the 2026 general election. National parties and historical parliamentary groupings are the primary scope. Local and regional cases and the Sámi Parliament are separately indexed; they do not represent national governing blocs. The wider European mandate displacement timeline continues to start in 2000.

- [Party register, all indexed entities and provisional assessments](SWEDISH_PARTY_REGISTER.md)
- [Machine-readable catalogue](catalogue.json) with party IDs, sources, genealogy edges, evidence snapshots, separate electoral arenas and CHES positions.
- [References](REFERENCES.md) and [source metadata](sources.json).
- [Validator/exporter](validate.py), [tests](test_validate.py).

## Selection rules

These are PLGC design choices, not a universal definition of relevance or a substitute for the applicable election law.

- **R1:** National parliamentary representation at any time (both chambers, identify chamber separately).
- **R2:** At least 1% in one national election (a selection rule, not a legal threshold).
- **R3:** Elected to European Parliament as a Swedish list.
- **R4:** Independent documented historical significance or a material link to a party-system lineage; discovery-only records flagged.
- **R5:** Top three non-parliamentary parties in each contemporary general election; 2022 checked, other years pending.
- **R6:** Documented subnational governing role, at least 10% in one municipal or regional election, or comparable documented party-system significance such as recurrent municipal representation.
- **R7:** Elected list in the Sami Parliament, separately indexed, not national parliament.

The current Riksdag threshold is 4% nationally or 12% in a constituency under the relevant rules; it is not an ideological relevance threshold and cannot be retroactively imposed on pre-reform parties. Feministiskt initiativ, Piratpartiet and Junilistan illustrate different reasons for entry (Erlingsson and Persson, 2010; Valmyndigheten, 2014, 2026). Local significance and the Sámi Parliament are separate analytical arenas. Discovery-only records require verified inclusion before downstream analysis.

## Workflow for any party

1. Identify stable organisation and aliases; explicitly distinguish similarly named organisations (e.g. historical Medborgerlig samling and modern Medborgerlig Samling; several organisations named SKP).
2. Record eligibility rule, electoral evidence and source provenance; registry is not a seat aggregation table.
3. Extract the dated self-description, independent ideology dimensions and attributed practice. CHES values are expert estimates with their own anchors, not party truth; 2024 values are not 2026 measurements.
4. Apply the [GSA](../GENEALOGICAL_GATE.md) and [comparability gate](../V3_FRAMEWORK.md). A programme, historical origin, alliance or expert score alone does not establish the final family.
5. Record provisional candidate Layer A and Layer B evidence status; hold unresolved/ambiguous periods without colour. When a change is suspected, research source documents from each period rather than rewriting the party's history.
6. Validate and export. Use the resulting party assessment only in a time-matched government analysis after governing role is established. This module does not claim to reconstruct government periods.

### Examples

- **C/L:** official liberal identity and respective roots vs CHES 2024 economic right positions (7.84 and 7.32 of 10). C cultural dimension is 2.95, L 4.47; neither number is a final family. Silver vs blue remains unresolved pending independently coded policy and welfare practice.
- **M/KD:** right-family position supported; strict blue shade decision withheld for insufficient welfare-reformism evidence.
- **S/MP:** rose/green family candidates despite market-oriented policy cooperation; a specific tax proposal in the January Agreement (Regeringskansliet, 2019) is attributed jointly, not proof of each party's whole ideology or of enacted policy.
- **SD:** family candidate brown; Pop and RadH supported, ExtH and Fac not assessed in the contemporary snapshot. Past and present are separately recorded, not inherited.
- **Socialistiska partiet (Kilbom):** left origins and later fascist phase. Contested boundary preserved rather than imposing a single lifetime colour.
- **Hattar and mössor:** retain historical policy profiles but no modern palette fill; neither is classified by analogy to a modern party.
- **FI/Feministerna and Enad Röst:** former name and candidate ideological family retained by epoch; coalition participation is separate, not a duplicate party electoral entity.

## Coverage and audit

- **all_2026_minor_party_rows:** Official published summary aggregates others; detailed raw data not imported
- **elections_1911_2026:** Reconcile all primary SCB/Valmyndigheten historical records; discovery index screened, no complete time series stored
- **older_factions:** Historical formations selected; further archival coverage 1772–1866 and 1867–1911 required
- **subnational:** Illustrative material cases; no nationwide 290 municipality/21 region sweep
- **minor_parties:** Additional historically important parties pending source-grounded inclusion; do not treat lack of record as no relevance
- **sameting:** All seven final 2025 election lists registered; programmes not independently audited
- **screening_queue:** Centrumdemokraterna; Det Nya Partiet; Djurens parti; Nationalistiska rörelser without independent election participation; Vägvalet; local and regional parties after 2000; other historic parliamentary groupings before universal suffrage

This is an initial populated register, not an exhaustive primary-source sweep of all election years or all parties. Historical election-index secondary discovery does not verify each primary result. No continuous 2000–2026 colour series or ultimate classification for all parties is asserted. No inferred results for 2026 small parties. All entries and classifications remain open to revision under RefA and human review.

## Reproduce

From repository root:

```sh
python modules/plgc/sweden/validate.py
python -m unittest discover -s modules/plgc/sweden -p 'test_*.py' -v
python -m unittest discover -s modules/plgc -p 'test_*.py' -v
```

## References

- Erlingsson, G. Ó. and Persson, M. (2010) 'Utmanarna: Uppkomst, idéer och opinion', *Statsvetenskaplig Tidskrift*, 112(2), pp. 229–247. Available at: https://journals.lub.lu.se/st/sv/article/download/8215/7351/0 (Accessed: 20 December 2026).
- Regeringskansliet (2019) *Avskaffad övre skiktgräns för statlig inkomstskatt*. Available at: https://www.regeringen.se/rattsliga-dokument/departementsserien-och-promemorior/2019/06/avskaffad-ovre-skiktgrans-for-statlig-inkomstskatt-s.k.-varnskatt/ (Accessed: 20 December 2026).
- Full per-record references: [References](REFERENCES.md). RefA is pending.
