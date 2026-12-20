import unittest
from validate import load, validate, party_records, render_party_color

class TestSwedishRegistry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c, cls.s, cls.p = load()
        cls.entities = {e["id"]:e for e in cls.c["entities"]}
    def test_valid(self):
        self.assertEqual(validate(self.c,self.s,self.p), [])
    def test_current_all_covered(self):
        self.assertEqual(len([p for p in self.c["expert_positions"] if p["wave"]==2024]),8)
    def test_no_default_final_colour(self):
        self.assertTrue(all(render_party_color(a,self.p) is None for a in self.c["assessments"]))
    def test_name_is_not_colour(self):
        for id in ["SE:C","SE:L","SE:M","SE:KD"]:
            a=party_records(self.c,id)[0]
            self.assertEqual(a["layer_a"]["status"],"unresolved")
            self.assertIsNone(render_party_color(a,self.p,exploratory=True))
    def test_historical_epoch(self):
        for id in ["SE:HATT","SE:MOSS","SE:HOV","SE:LANT","SE:GLANT","SE:NLANT","SE:NYLIB"]:
            a=party_records(self.c,id)[0]
            self.assertEqual(a["layer_a"]["status"],"not_comparable")
            self.assertIsNone(render_party_color(a,self.p,exploratory=True))
    def test_sp_evolution_not_backcast(self):
        a=party_records(self.c,"SE:SP1929")
        self.assertIn("socialist_left",{x["layer_a"]["family"] for x in a})
        self.assertIn("far_right",{x["layer_a"]["family"] for x in a})
        self.assertTrue(any(x["layer_a"]["status"]=="unresolved" for x in a))
        self.assertTrue(all(x["layer_b"]["Fac"]!="supported" for x in a if x["layer_a"]["family"]=="socialist_left"))
    def test_homonyms_are_distinct(self):
        for id in ["SE:MED","SE:MBS1964","SE:V","SE:SKPH","SE:SP1929","SE:KFML1967","SE:APK"]:
            self.assertIn(id,self.entities)
    def test_identity_and_alliance_not_conflated(self):
        self.assertEqual(self.entities["SE:FI"]["kind"],"party")
        self.assertEqual(self.entities["SE:ENAD"]["kind"],"electoral_alliance")
        self.assertIn("Feministiskt initiativ",self.entities["SE:FI"]["aliases"])
    def test_eu_not_national_seats(self):
        outcomes={(r["entity_id"],r["arena"],r["year"]):r for r in self.c["elections"]}
        self.assertEqual(outcomes[("SE:FI","riksdag",2014)]["seats"],0)
        self.assertEqual(outcomes[("SE:FI","EP",2014)]["seats"],1)
        self.assertEqual(outcomes[("SE:PP","EP",2009)]["seats_initial"],1)
        self.assertEqual(outcomes[("SE:PP","EP",2009)]["seats"],2)
        self.assertEqual(outcomes[("SE:JL","EP",2004)]["seats"],3)
    def test_precision_states_independent(self):
        a=party_records(self.c,"SE:SD")[0]
        self.assertEqual(a["layer_b"]["Pop"],"supported")
        self.assertEqual(a["layer_b"]["RadH"],"supported")
        self.assertEqual(a["layer_b"]["ExtH"],"not_assessed")
        self.assertEqual(a["layer_b"]["Fac"],"not_assessed")
        self.assertEqual(party_records(self.c,"SE:NYD")[0]["layer_b"]["Pop"],"supported")
    def test_subfaction_not_duplicate_party(self):
        self.assertEqual(self.entities["SE:HOV"]["kind"],"estate_subfaction")
    def test_registry_discovery_pending(self):
        self.assertEqual(self.entities["SE:SARAJEVO"]["inclusion_status"],"discovery_pending")
    def test_vertical_brown_led(self):
        self.assertEqual(self.p["composites"]["brown_led_right"]["angle_degrees"],90)

if __name__ == "__main__":
    unittest.main()
