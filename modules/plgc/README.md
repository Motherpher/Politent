# Political Landscape & Governance Classification (PLGC) v2.0

**Status:** development candidate, 20 December 2026; AI-assisted draft for human review; not a canonical release or independently validated model.

PLGC is an optional Politent synthesis module for party-level political classification, government composition and time-based comparative landscapes from 2000 onward. It does not replace Politent 3.0, modify voter potential estimates, or use political classifications for individual profiling.

- [Framework and rulebook](FRAMEWORK.md): both visual layers, semantic decision rules and boundaries.
- [Verification matrix and validation plan](VERIFICATION.md): component-by-component established-method grounding, evidence gates and limitations.
- [Genealogical Security Audit](GENEALOGICAL_GATE.md) and [C/L records](genealogy_cases.json): conditional safeguard before assigning party colour; historical versus declared versus contemporary evidence.
- [Moderaterna calibration](MODERATERNA_CASE.md): reproducible source-to-classification chain.
- [Source registry](sources.json), [machine-readable palette](palette.json), [calibration record](moderaterna.json) and [three-country provisional pilot](pilot.json).
- [Derivation script](derive.py) and [tests](test_derive.py). Run from repository root: `python modules/plgc/derive.py`, then `python -m unittest discover -s modules/plgc -p 'test_*.py' -v`.

Original colour and pattern semantics are Linus Fast / Form & Flöde's project convention. Established frameworks remain attributable to their authors. External sources are linked, not vendored; publication, rights and HARP review remain pending. A linked source is not equivalent to independent validation of a synthetic rule. The pilot is not a continuous 2000–2026 historical dataset. All non-M classifications are preliminary hypotheses; M is a documented first calibration and C/L are partial genealogical checks, not proof of the complete model.
