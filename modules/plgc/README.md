# Political Landscape & Governance Classification (PLGC) v3.0

**Status:** development candidate, 20 December 2026. AI-assisted draft for human review; not a canonical release or independently validated model.

PLGC is an optional Politent synthesis module for party-level political classification, government composition and time-based comparative landscapes from 2000 onward, with historical party-register context where appropriate. It does not replace Politent 3.0 or alter its core estimators.

- [v3.0 framework and national register protocol](V3_FRAMEWORK.md).
- [PLGC.SE — Sweden, historical and contemporary party register](sweden/README.md).
- [v2.0 foundational framework and rulebook](FRAMEWORK.md), [verification matrix](VERIFICATION.md), [genealogical security audit](GENEALOGICAL_GATE.md), [C/L records](genealogy_cases.json), [Moderaterna calibration](MODERATERNA_CASE.md).
- [Preserved palette](palette.json), [v2.0 source registry](sources.json), [three-country provisional pilot](pilot.json) and [derivation script](derive.py).

Run v2 compatibility: `python -m unittest discover -s modules/plgc -p 'test_*.py' -v`. Run national register validation: `python modules/plgc/sweden/validate.py` and `python -m unittest discover -s modules/plgc/sweden -p 'test_*.py' -v`.

Original colour/pattern semantics and integration are Linus Fast / Form & Flöde's project convention. Established frameworks remain attributable to their authors. External sources are linked, not vendored. HARP RefA, publication review and independent model validation are pending; a linked source is not equivalent to validation of a synthetic rule.
