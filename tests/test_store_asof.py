"""Tests for the as-of readers (ROADMAP-SPEC item 4 phase 0): a reader never returns a row captured, or (on the default
basis) imported, after its cutoff. Offline; everything under a temporary root."""
import datetime, os, random, tempfile, unittest
from unittest import mock
from engine import config
from engine.store import asof, snapshots as S

UTC = datetime.timezone.utc

class TestAsOf(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.p = [mock.patch.object(config, "ROOT", self.d),
                  mock.patch.object(config, "PRIVATE_DIR", os.path.join(self.d, "private"))]
        for p in self.p: p.start()
        self.n = 0
    def tearDown(self):
        for p in self.p: p.stop()
        for root, _, files in os.walk(self.d):
            for f in files: os.chmod(os.path.join(root, f), 0o644)

    def put(self, as_of, captured_at, imported_at, key=None, data=None, supersede=False, name=None):
        self.n += 1
        key = key or f"sa/s/{as_of}"
        return S.write_once("screener", key, data or f"rows {self.n}".encode(), os.path.join(config.private_dir("screener", "t"), name or f"{self.n}.csv"),
                            as_of=as_of, captured_at=captured_at, imported_at=imported_at, source="stockanalysis",
                            licence_class="licensed", supersede=supersede)

    def test_latest_never_returns_a_later_capture(self):
        self.put("2026-12-10", "2026-12-10T21:30:00Z", "2026-12-10T22:00:00Z")
        r11 = self.put("2026-12-11", "2026-12-11T21:30:00Z", "2026-12-11T22:00:00Z")
        self.put("2026-12-12", "2026-12-12T21:30:00Z", "2026-12-12T22:00:00Z")
        self.assertEqual(asof.latest("screener", "2026-12-11"), r11)                     # a date: the end of that UTC day
        self.assertEqual(asof.latest("screener", "2026-12-11T21:59:59Z")["as_of"], "2026-12-10")   # not imported yet
        self.assertEqual(asof.latest("screener", "2026-12-11T21:59:59Z", basis="captured"), r11)
        self.assertIsNone(asof.latest("screener", "2026-12-09"))
        self.assertEqual(len(asof.rows("screener")), 3)

    def test_late_import_is_invisible_before_it_was_imported(self):
        r = self.put("2026-12-10", "2026-12-10T21:30:00Z", "2026-12-13T09:00:00Z")
        self.assertIsNone(asof.latest("screener", "2026-12-12"))
        self.assertEqual(asof.latest("screener", "2026-12-12", basis="captured"), r)
        self.assertEqual(asof.latest("screener", "2026-12-13"), r)
        self.assertEqual(asof.knowable_at(r), "2026-12-13T09:00:00.000000Z")
        self.assertEqual(asof.knowable_at(r, "captured"), "2026-12-10T21:30:00Z")

    def test_unknown_capture_time_uses_the_import_time(self):
        r = self.put("2026-12-11", None, "2026-12-14T18:00:00Z")
        self.assertIsNone(asof.latest("screener", "2026-12-13", basis="captured"))
        self.assertEqual(asof.latest("screener", "2026-12-14"), r)
        self.assertEqual(asof.knowable_at(r, "captured"), "2026-12-14T18:00:00Z")

    def test_as_of_after_the_cutoff_is_invisible(self):
        self.put("2026-12-18", "2026-12-11T21:30:00Z", "2026-12-11T22:00:00Z")      # a mislabelled future date
        self.assertIsNone(asof.latest("screener", "2026-12-17"))

    def test_revision_is_invisible_before_its_import(self):
        r1 = self.put("2026-12-11", "2026-12-11T21:30:00Z", "2026-12-11T22:00:00Z", key="sa/s/rev")
        r2 = self.put("2026-12-11", "2026-12-11T21:30:00Z", "2026-12-15T10:00:00Z", key="sa/s/rev", supersede=True, name="rev2.csv")
        self.assertEqual(asof.latest("screener", "2026-12-14", key="sa/s/rev"), r1)
        self.assertEqual(asof.latest("screener", "2026-12-15", key="sa/s/rev"), r2)
        self.assertEqual(asof.latest("screener", key="sa/s/rev"), r2)

    def test_cutoff_forms(self):
        self.assertEqual(asof.cutoff_of("2026-12-11"), datetime.datetime(2026, 12, 11, 23, 59, 59, 999999, tzinfo=UTC))
        self.assertEqual(asof.cutoff_of(datetime.date(2026, 12, 11)), asof.cutoff_of("2026-12-11"))
        ny = datetime.timezone(datetime.timedelta(hours=-5))
        self.assertEqual(asof.cutoff_of(datetime.datetime(2026, 12, 11, 16, 0, tzinfo=ny)), datetime.datetime(2026, 12, 11, 21, 0, tzinfo=UTC))
        with self.assertRaises(ValueError): asof.cutoff_of(datetime.datetime(2026, 12, 11, 16, 0))
        with self.assertRaises(ValueError): asof.cutoff_of("2026-12-11T16:00:00")
        with self.assertRaises(ValueError): asof.rows("screener", "2026-12-11", basis="published")

    def test_random_rows_never_leak_past_the_cutoff(self):
        rnd = random.Random(20261214)
        base = datetime.datetime(2026, 11, 1, tzinfo=UTC)
        for i in range(60):
            cap = base + datetime.timedelta(minutes=rnd.randrange(0, 60 * 24 * 40))
            imp = cap + datetime.timedelta(minutes=rnd.randrange(0, 60 * 24 * 5))
            as_of = (cap - datetime.timedelta(days=rnd.randrange(0, 2))).date().isoformat()
            self.put(as_of, asof.iso(cap) if rnd.random() > 0.2 else None, asof.iso(imp), key=f"k{i % 25}",
                     supersede=True, name=f"r{i}.csv")
        for _ in range(200):
            c = base + datetime.timedelta(minutes=rnd.randrange(0, 60 * 24 * 50))
            for basis in asof.BASES:
                for r in asof.rows("screener", c, basis=basis):
                    if basis == "imported":
                        self.assertLessEqual(asof.parse_utc(r["imported_at"]), c)
                    if r["captured_at"]:
                        self.assertLessEqual(asof.parse_utc(r["captured_at"]), c)
                    self.assertLessEqual(r["as_of"], c.date().isoformat())

if __name__ == "__main__":
    unittest.main()
