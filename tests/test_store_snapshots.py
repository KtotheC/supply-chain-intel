"""Tests for the point-in-time store (ROADMAP-SPEC item 4 phase 0): write once, refuse an overwrite, a one-byte edit
breaks the hash chain, heads match the manifest. Offline; everything under a temporary root."""
import json, os, stat, tempfile, unittest
from unittest import mock
from engine import config
from engine.store import chain, heads, snapshots as S

class StoreCase(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.p = [mock.patch.object(config, "ROOT", self.d),
                  mock.patch.object(config, "PRIVATE_DIR", os.path.join(self.d, "private"))]
        for p in self.p: p.start()
    def tearDown(self):
        for p in self.p: p.stop()
        for root, dirs, files in os.walk(self.d):        # read-only objects: let tempdir cleanup work
            for f in files: os.chmod(os.path.join(root, f), 0o644)

    def path(self, *parts):
        return os.path.join(config.private_dir("screener", "raw"), *parts)

    def put(self, data=b"a,b\n1,2\n", key="sa/test/2026-12-11/raw", name="x.csv", **kw):
        args = dict(as_of="2026-12-11", source="stockanalysis", licence_class="licensed")
        args.update(kw)
        return S.write_once("screener", key, data, self.path(name), **args)

class TestWriteOnce(StoreCase):
    def test_write_then_same_bytes_is_a_noop(self):
        r1 = self.put()
        before = open(S.manifest_path("screener"), "rb").read()
        r2 = self.put()
        self.assertEqual(r1, r2)
        self.assertEqual(open(S.manifest_path("screener"), "rb").read(), before)
        self.assertEqual(len(S.manifest("screener")), 1)
        self.assertEqual(S.read_bytes(r1), b"a,b\n1,2\n")
        self.assertEqual(r1["path"], "private/screener/raw/x.csv")
        self.assertEqual(r1["sha256"], chain.sha256(b"a,b\n1,2\n"))
        self.assertIsNone(r1["captured_at"]); self.assertIsNone(r1["supersedes"])

    def test_object_is_read_only(self):
        r = self.put()
        mode = os.stat(S.abs_path(r)).st_mode
        self.assertEqual(mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH), 0)

    def test_different_bytes_for_a_key_are_refused(self):
        self.put()
        before = open(S.manifest_path("screener"), "rb").read()
        with self.assertRaises(S.WriteConflict):
            self.put(b"a,b\n1,3\n", name="y.csv")
        self.assertEqual(open(S.manifest_path("screener"), "rb").read(), before)
        self.assertFalse(os.path.exists(self.path("y.csv")))

    def test_existing_file_with_other_bytes_is_never_overwritten(self):
        os.makedirs(os.path.dirname(self.path("x.csv")), exist_ok=True)
        with open(self.path("x.csv"), "wb") as f: f.write(b"other")
        with self.assertRaises(S.WriteConflict): self.put()
        self.assertEqual(open(self.path("x.csv"), "rb").read(), b"other")
        self.assertEqual(S.manifest("screener"), [])

    def test_supersede_stores_a_revision(self):
        r1 = self.put()
        with self.assertRaises(S.WriteConflict):                  # a revision needs a new path
            self.put(b"new", supersede=True)
        r2 = self.put(b"new", name="x.r2.csv", supersede=True)
        self.assertEqual(r2["supersedes"], r1["hash"])
        self.assertEqual(S.find("screener", "sa/test/2026-12-11/raw"), r2)
        self.assertEqual(S.read_bytes(r1), b"a,b\n1,2\n")         # the first revision is kept unchanged
        self.assertTrue(S.verify("screener")["ok"])

    def test_objects_only_under_private(self):
        with self.assertRaises(S.StoreError):
            S.write_once("screener", "k", b"x", os.path.join(self.d, "research", "x.csv"), as_of="2026-12-11",
                         source="stockanalysis", licence_class="licensed")
        self.assertFalse(os.path.exists(os.path.join(self.d, "research", "x.csv")))

    def test_bad_fields_are_refused(self):
        for kw in (dict(as_of="2026-12-1"), dict(captured_at="2026-12-11 21:00"), dict(captured_at="2026-12-11T21:00:00"),
                   dict(source="Stock Analysis"), dict(licence_class="free")):
            with self.assertRaises(ValueError, msg=kw): self.put(**kw)
        with self.assertRaises(TypeError): self.put(data="text, not bytes")
        self.assertEqual(S.manifest("screener"), [])

    def test_captured_and_imported_times_are_kept(self):
        r = self.put(captured_at="2026-12-11T21:30:00Z", imported_at="2026-12-14T18:00:00Z", meta=dict(screen="test"))
        self.assertEqual((r["captured_at"], r["imported_at"], r["meta"]), ("2026-12-11T21:30:00Z", "2026-12-14T18:00:00Z", {"screen": "test"}))

class TestChain(StoreCase):
    def edit_manifest(self, old, new):
        mp = S.manifest_path("screener")
        raw = open(mp, "rb").read()
        self.assertIn(old, raw)
        with open(mp, "wb") as f: f.write(raw.replace(old, new, 1))

    def test_one_byte_edit_of_the_manifest_is_detected(self):
        self.put(); self.put(b"second", key="sa/test/2026-12-18/raw", name="z.csv", as_of="2026-12-18")
        self.assertTrue(S.verify("screener")["ok"])
        self.edit_manifest(b'"as_of":"2026-12-11"', b'"as_of":"2026-12-10"')
        res = S.verify("screener")
        self.assertFalse(res["ok"]); self.assertTrue(any("hash" in e for e in res["errors"]))
        with self.assertRaises(chain.ChainError):                  # nothing is appended to a broken chain
            self.put(b"third", key="sa/test/2026-12-25/raw", name="w.csv", as_of="2026-12-25")

    def test_rehashed_edit_still_breaks_the_next_link(self):
        self.put(); self.put(b"second", key="sa/test/2026-12-18/raw", name="z.csv", as_of="2026-12-18")
        mp = S.manifest_path("screener")
        recs = [json.loads(l) for l in open(mp, "rb").read().splitlines()]
        recs[0]["as_of"] = "2026-12-10"; recs[0]["hash"] = chain.record_hash(recs[0])   # a careful forger
        with open(mp, "wb") as f: f.write(b"".join(chain.canonical(r) + b"\n" for r in recs))
        res = S.verify("screener")
        self.assertFalse(res["ok"]); self.assertTrue(any("prev_hash" in e for e in res["errors"]))

    def test_one_byte_edit_of_an_object_is_detected(self):
        r = self.put()
        p = S.abs_path(r); os.chmod(p, 0o644)
        with open(p, "r+b") as f: f.seek(2); f.write(b"X")
        self.assertFalse(S.verify("screener")["ok"])
        with self.assertRaises(S.StoreError): S.read_bytes(r)
        with self.assertRaises(S.StoreError): self.put()          # the same bytes again do not paper over the edit

    def test_torn_last_line_is_detected(self):
        self.put()
        mp = S.manifest_path("screener")
        raw = open(mp, "rb").read()
        with open(mp, "wb") as f: f.write(raw[:-1])
        self.assertFalse(chain.verify(mp)["ok"])

    def test_deleted_row_is_detected(self):
        self.put(); self.put(b"second", key="k2", name="z.csv"); self.put(b"third", key="k3", name="w.csv")
        mp = S.manifest_path("screener")
        lines = open(mp, "rb").read().splitlines(keepends=True)
        with open(mp, "wb") as f: f.write(lines[0] + lines[2])
        self.assertFalse(chain.verify(mp)["ok"])

    def test_chain_append_refuses_reserved_keys(self):
        mp = os.path.join(config.private_dir("x"), "c.jsonl")
        with self.assertRaises(ValueError): chain.append(mp, dict(hash="0" * 64))
        r = chain.append(mp, dict(type="note"))
        self.assertEqual((r["seq"], r["prev_hash"]), (0, chain.GENESIS))
        r2 = chain.append(mp, dict(type="note"))
        self.assertEqual((r2["seq"], r2["prev_hash"]), (1, r["hash"]))
        self.assertEqual(chain.last(mp), r2)

class TestHeads(StoreCase):
    def test_head_matches_the_manifest(self):
        self.put(captured_at="2026-12-11T21:30:00Z")
        r = self.put(b"second", key="sa/test/2026-12-18/raw", name="z.csv", as_of="2026-12-18")
        p = heads.write_area_head("screener")
        self.assertEqual(p, os.path.join(self.d, "research", "heads", "screener.txt"))
        h = heads.read_heads("screener")["screener"]
        self.assertEqual(h, dict(area="screener", as_of="2026-12-18", captured_at="unknown", source="stockanalysis", sha256=r["hash"]))
        self.assertEqual(heads.check_area("screener"), (True, "head matches the latest record"))
        self.put(b"third", key="k3", name="w.csv")
        ok, msg = heads.check_area("screener")
        self.assertTrue(ok); self.assertIn("1 record(s) since the head", msg)

    def test_head_detects_an_edited_manifest(self):
        self.put(); heads.write_area_head("screener")
        mp = S.manifest_path("screener")
        raw = open(mp, "rb").read()
        with open(mp, "wb") as f: f.write(raw.replace(b'"bytes":8', b'"bytes":9', 1))
        self.assertFalse(heads.check_area("screener")[0])

    def test_head_does_not_match_a_rewritten_chain(self):
        self.put(); heads.write_area_head("screener")
        mp = S.manifest_path("screener"); os.remove(mp)             # rewrite history from scratch
        for root, _, files in os.walk(config.private_dir("screener", "raw")):
            for f in files: os.chmod(os.path.join(root, f), 0o644); os.remove(os.path.join(root, f))
        self.put(b"forged")
        self.assertFalse(heads.check_area("screener")[0])

    def test_head_lines_hold_only_the_five_fields(self):
        self.put(captured_at="2026-12-11T21:30:00Z")
        heads.write_area_head("screener")
        heads.write_head("portfolio", "portfolio-mech", as_of="2026-12-11", captured_at=None, source="engine", sha256="a" * 64)
        heads.write_head("portfolio", "exp-v1-params", as_of="2026-12-11", captured_at=None, source="engine", sha256="b" * 64)
        text = open(heads.head_path("portfolio")).read()
        lines = [l for l in text.splitlines() if not l.startswith("#")]
        self.assertEqual([heads.parse_line(l)["area"] for l in lines], ["exp-v1-params", "portfolio-mech"])
        for l in lines + [open(heads.head_path("screener")).read().splitlines()[1]]:
            self.assertEqual([p.split("=")[0] for p in l.split("\t")], list(heads.FIELDS))

    def test_head_refuses_anything_that_could_carry_a_name_or_value(self):
        good = dict(as_of="2026-12-11", captured_at=None, source="stockanalysis", sha256="a" * 64)
        for bad in (dict(source="Allient Inc"), dict(source="rank=1"), dict(sha256="A" * 64), dict(as_of="Dec 11"),
                    dict(captured_at="tuesday"), dict(sha256="a" * 63)):
            with self.assertRaises(ValueError, msg=bad): heads.write_head("screener", "screener", **dict(good, **bad))
        with self.assertRaises(ValueError): heads.write_head("screener", "ALNT", **good)
        with self.assertRaises(ValueError): heads.write_head("../x", "screener", **good)
        with self.assertRaises(ValueError): heads.parse_line("area=screener\tas_of=2026-12-11\tcaptured_at=unknown\tsource=x\tsha256=" + "a" * 64 + "\trows=671")
        self.assertFalse(os.path.exists(heads.head_path("screener")))

if __name__ == "__main__":
    unittest.main()
