"""The frozen pillar config: its hash, its version, and its shape.

engine/scoring/pillars_v1.json is frozen. Every pillar result carries its version and SHA-256, so an edit to the
file without a new version would make old and new outputs look comparable when they are not. FROZEN lists every
released version with the hash it was released at: an edit to the file fails here until "version" is bumped and
the new version and its hash are added below (old entries stay, so the history of released hashes is kept)."""
import hashlib
import os
import unittest
from fractions import Fraction

from engine.scoring.pillars import compare as C
from engine.scoring.pillars import config as K

FROZEN = {
    "1.0": "941a45cc2711ca5bb89682e56817e528fabb2201ecb66f1998999ee87cdb8c47",
}

OPS = {"gt", "ge", "lt", "le"}


class TestFrozen(unittest.TestCase):
    def test_hash_matches_the_released_version(self):
        with open(K.PATH, "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()
        version = K.version()
        self.assertIn(version, FROZEN, f"version {version!r} is not listed in FROZEN: add it with its hash")
        self.assertEqual(digest, FROZEN[version],
                         "pillars_v1.json changed without a version bump: bump \"version\" and add the new hash to FROZEN")

    def test_loader_reports_the_same_hash(self):
        with open(K.PATH, "rb") as f:
            self.assertEqual(K.sha256(), hashlib.sha256(f.read()).hexdigest())

    def test_frozen_on_is_a_date(self):
        import datetime
        datetime.date.fromisoformat(K.cfg()["frozen_on"])


class TestShape(unittest.TestCase):
    def test_24_pillars_8_per_category(self):
        ids = K.ids()
        self.assertEqual(len(ids), 24)
        self.assertEqual(len(set(ids)), 24)
        for cat, prefix in (("financial", "F"), ("supply_chain", "S"), ("opportunity", "O")):
            self.assertEqual(sorted(K.ids(cat)), sorted(f"{prefix}{n}" for n in range(1, 9)), cat)

    def test_public_and_private_split_the_24(self):
        pub, priv = set(K.public_ids()), set(K.private_ids())
        self.assertEqual(len(pub), 15)
        self.assertEqual(len(priv), 9)
        self.assertFalse(pub & priv)
        self.assertEqual(pub | priv, set(K.ids()))
        for pid in K.ids():
            self.assertEqual(K.licensed(pid), pid in priv, pid)

    def test_thresholds_are_exact_strings_with_a_named_operator(self):
        for pid in K.ids():
            p = K.pillar(pid)
            t = p.get("threshold")
            if t is None:
                continue
            self.assertIsInstance(t, str, f"{pid} threshold must be a string, not a float")
            self.assertIsInstance(C.exact(t), Fraction)
            self.assertIn(p.get("op"), OPS, pid)

    def test_every_na_code_is_a_known_reason_code_with_a_fetch_hint(self):
        codes = K.reason_codes()
        for pid in K.ids():
            for code in K.pillar(pid).get("na_codes", []):
                self.assertIn(code, codes, f"{pid}: {code}")
        for code, spec in codes.items():
            self.assertTrue(spec.get("fetch_hint"), code)

    def test_limits_tax_and_valuation_constants_read_exactly(self):
        self.assertEqual(K.limit("price_max_age_days"), 7)
        self.assertEqual(K.tax("default"), Fraction(21, 100))
        self.assertLessEqual(K.tax("min"), K.tax("default"))
        self.assertLessEqual(K.tax("default"), K.tax("max"))
        self.assertEqual(K.valuation("exit_pe_cap"), Fraction(18))

    def test_weighted_lens_weights_sum_to_one_and_use_each_pillar_once(self):
        lens = K.cfg()["weighted_lens_v2"]
        factors = lens["factors"]
        total = sum(C.exact(f["weight"]) for f in factors)
        self.assertEqual(total, 1)
        seen = [pid for f in factors for pid in f["pillars"]]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertTrue(set(seen) <= set(K.ids()))


if __name__ == "__main__":
    unittest.main()
