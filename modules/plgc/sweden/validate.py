"""PLGC.SE structural validation and cautious programme-friendly access.

No statistical or independent historical verification is performed by this module.
A supported_provisional candidate can be displayed only with explicit opt-in.
"""
from pathlib import Path
import json
from collections import Counter

ROOT = Path(__file__).resolve().parent
CURRENT = {"SE:S", "SE:V", "SE:MP", "SE:M", "SE:C", "SE:L", "SE:KD", "SE:SD"}
CODES = {"Pop", "RadH", "ExtH", "Fac"}
CODE_STATES = {"supported", "borderline", "not_assessed", "not_supported"}
A_STATES = {"supported_provisional", "unresolved", "not_comparable", "outside_palette"}

def load():
    return tuple(json.loads(p.read_text(encoding="utf-8")) for p in
                 (ROOT / "catalogue.json", ROOT / "sources.json", ROOT.parent / "palette.json"))

def party_records(catalogue, entity_id):
    """Return all evidence snapshots without back-casting or interpolation."""
    return [a for a in catalogue["assessments"] if a["entity_id"] == entity_id]

def render_party_color(assessment, palette, *, exploratory=False):
    """None is intentional: unknown, incompatible, outside palette, or not approved."""
    a = assessment["layer_a"]
    if not exploratory or a["status"] != "supported_provisional":
        return None
    return palette["party_families"].get(a["family"], {}).get("hex")

def validate(c, sources, palette):
    errors = []
    def check(condition, message):
        if not condition:
            errors.append(message)
    entities = c["entities"]
    ids = {e["id"] for e in entities}
    families = set(palette["party_families"]) | {"unclassified"}
    check(len(ids) == len(entities), "duplicate entity IDs")
    check(CURRENT <= ids, "missing a current national party")
    check(c["version"] == "3.0.0" and c["module"] == "PLGC.SE", "module version")
    def refs(refs, where):
        check(bool(refs), f"missing references: {where}")
        check(all(ref in sources for ref in refs), f"unknown reference: {where}")
    for e in entities:
        refs(e["source_ids"], e["id"])
        check(bool(e["relevance"]) and set(e["relevance"]) <= set(c["relevance_rules"]), f"eligibility: {e['id']}")
        check(e["inclusion_status"] in {"discovery_pending", "in_scope_candidate"}, f"inclusion state: {e['id']}")
        check(bool(party_records(c,e["id"])), f"missing disposition: {e['id']}")
    for a in c["assessments"]:
        eid, layer = a["entity_id"], a["layer_a"]
        check(eid in ids, f"unknown assessed entity: {eid}")
        refs(a["source_ids"], eid)
        check(a["record_type"] == "evidence_snapshot" and bool(a["period"]), f"snapshot status: {eid}")
        check(layer["family"] in families and layer["status"] in A_STATES, f"Layer A: {eid}")
        check(set(layer["candidates"]) <= families, f"invalid candidate family: {eid}")
        check(set(a["layer_b"]) == CODES and set(a["layer_b"].values()) <= CODE_STATES, f"Layer B: {eid}")
        check(bool(a["reason"]) and bool(a["identity"]) and bool(a["position"]), f"unexplained assessment: {eid}")
        if layer["status"] == "supported_provisional":
            check(render_party_color(a, palette, exploratory=True) is not None, f"no candidate colour: {eid}")
        else:
            check(render_party_color(a, palette, exploratory=True) is None, f"unsupported colour: {eid}")
        check(render_party_color(a, palette) is None, f"development colour exposed as approved: {eid}")
    for edge in c["lineage"]:
        check({edge["from"],edge["to"]} <= ids, "unknown lineage endpoint")
        check(edge["from"] != edge["to"], "self-linked lineage")
        refs(edge["source_ids"], edge["from"])
    for row in c["elections"]:
        check(row["entity_id"] in ids, "unknown election actor")
        refs(row.get("source_ids", [row["source_id"]]), row["entity_id"])
        check(row["share_pct"] is None or 0 <= row["share_pct"] <= 100, "vote share outside bounds")
        check(row["seats"] is None or type(row["seats"]) is int and row["seats"] >= 0, "invalid seat count")
    riksdag = [r for r in c["elections"] if r["arena"]=="riksdag" and r["year"]==2026]
    check({r["entity_id"] for r in riksdag}==CURRENT and len(riksdag)==8, "eight-party 2026 result mismatch")
    check(sum(r["seats"] for r in riksdag)==349, "2026 Riksdag seats not 349")
    sami = [r for r in c["elections"] if r["arena"]=="sameting" and r["year"]==2025]
    check(len(sami)==7 and sum(r["seats"] for r in sami)==31, "Sami rerun coverage")
    for p in c["expert_positions"]:
        check(p["entity_id"] in ids and p["wave"]==2024, "CHES crosswalk or wave")
        refs([p["source_id"]],p["entity_id"])
        check(p["measure_type"]=="expert_estimate", "CHES not an expert estimate")
        check(all(x is None or 0<=x<=10 for x in p["metrics"].values()), "CHES outside scale")
    check({p["entity_id"] for p in c["expert_positions"]}==CURRENT, "CHES current roster crosswalk")
    check(palette["composites"]["brown_led_right"]["pattern"]=="vertical", "brown-led stripes must be vertical")
    return errors

if __name__ == "__main__":
    catalogue, sources, palette = load()
    errors = validate(catalogue,sources,palette)
    if errors:
        raise SystemExit("\n".join(errors))
    print("PLGC.SE structural validation passed")
    print(f'{len(catalogue["entities"])} indexed entities; {len(catalogue["assessments"])} snapshots; {len(sources)} linked source records.')
    print(dict(Counter(a["layer_a"]["status"] for a in catalogue["assessments"])))
    print("No claim of independent source or substantive classification validation.")
