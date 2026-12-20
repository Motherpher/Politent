import copy
import unittest
from derive import derive, right_subtype, regime_overlay, read

class TestPLGC(unittest.TestCase):
    def setUp(self):
        self.pilot = read("pilot.json")["snapshots"]
        self.se = copy.deepcopy(next(s for s in self.pilot if s["country_code"] == "SE"))
    def test_pilots(self):
        for s in self.pilot:
            for k, v in s["expected"].items():
                self.assertEqual(derive(s)[k], v, (s["country_code"], k))
    def test_right_gate_missing_not_absence(self):
        self.assertEqual(right_subtype(True, None, True, None, False), "right_subtype_unresolved")
        self.assertEqual(right_subtype(True, False, True, True, False), "right_subtype_unresolved")
    def test_subtype_proven_and_conflict(self):
        self.assertEqual(right_subtype(True, False, True, True, True), "market_right")
        self.assertEqual(right_subtype(True, True, True, False, True), "reformist_right")
        self.assertEqual(right_subtype(True, True, True, True, True), "right_subtype_unresolved")
    def test_swedish_stripe_and_missing_shade(self):
        r = derive(self.se)
        self.assertEqual(r["pattern"], "diagonal")
        self.assertEqual(r["angle_degrees"], 45)
        self.assertIsNone(r["base_hex"])
        self.assertEqual(r["cabinet_seats"] + r["support_seats"], 198)
        self.assertEqual(r["precision_attribution"], [{"party_id":"SE:SD","role":"support","codes":["Pop","RadH"]}])
    def test_opposition_does_not_colour_cabinet(self):
        next(p for p in self.se["parties"] if p["party_id"] == "SE:SD")["role"] = "opposition"
        self.assertNotEqual(derive(self.se)["style"], "right_led_brown")
        self.assertEqual(derive(self.se)["precision_attribution"], [])
    def test_pop_left_not_brown(self):
        v = next(p for p in self.se["parties"] if p["party_id"] == "SE:V")
        v["layer_b"]["Pop"] = "supported"
        self.assertEqual(derive(self.se)["far_right_seats"],62)
    def test_brown_led_vertical(self):
        next(p for p in self.se["parties"] if p["party_id"] == "SE:SD")["role"] = "cabinet"
        self.se["government"]["lead_party_id"] = "SE:SD"
        r = derive(self.se)
        self.assertEqual((r["style"], r["pattern"], r["angle_degrees"]), ("brown_led_right","vertical",90))
    def test_order_invariant(self):
        r = derive(self.se)
        self.se["parties"].reverse()
        self.assertEqual(r, derive(self.se))
    def test_unknown_role(self):
        next(p for p in self.se["parties"] if p["party_id"] == "SE:SD")["role"] = "unknown"
        self.assertEqual(derive(self.se)["style"], "unresolved")
    def test_duplicate_and_seat_errors(self):
        bad = copy.deepcopy(self.se)
        bad["parties"].append(bad["parties"][0])
        with self.assertRaises(ValueError):
            derive(bad)
        self.se["total_seats"] += 1
        with self.assertRaises(ValueError):
            derive(self.se)
    def test_regime_separate(self):
        self.assertIsNone(regime_overlay("liberal_democracy", "right"))
        self.assertEqual(regime_overlay("closed_autocracy", None), "unknown_dictatorship")
        self.assertEqual(regime_overlay("electoral_autocracy", "right"), "right_dictatorship")
        self.assertEqual(regime_overlay("closed_autocracy", "left"), "left_dictatorship")
    def test_genealogy_unresolved_c_l_invariant(self):
        r = derive(self.se)
        self.assertEqual(r["possible_styles"], ["right_led_brown"])
        self.assertEqual({p["party_id"] for p in r["unresolved_participants"]}, {"SE:C","SE:L","SE:M"})
        for party in self.se["parties"]:
            if party["party_id"] in {"SE:C","SE:L"}:
                self.assertEqual(party["layer_a"]["family"], "unclassified")
    def test_genealogy_unknown_leader_noninvariant(self):
        self.se["government"]["lead_party_id"] = "SE:C"
        r = derive(self.se)
        self.assertEqual(r["style"], "unresolved")
        self.assertGreater(len(r["possible_styles"]), 1)
    def test_genealogy_gate_blocks_reviewed(self):
        party = next(p for p in self.se["parties"] if p["party_id"] == "SE:C")
        party["layer_a"]["status"] = "reviewed"
        with self.assertRaises(ValueError):
            derive(self.se)
    def test_purple_exactly_centre_green(self):
        for p in self.se["parties"]:
            p["role"] = "cabinet" if p["party_id"] in {"SE:C","SE:MP"} else "opposition"
        self.se["government"]["lead_party_id"] = "SE:C"
        next(p for p in self.se["parties"] if p["party_id"] == "SE:C")["layer_a"] = {"family":"liberal_centre","status":"provisional"}
        self.assertEqual(derive(self.se)["style"], "centre_green")

if __name__ == "__main__":
    unittest.main()
