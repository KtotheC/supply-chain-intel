"""Regression tests for the contract-normalization fixes after the review of 316de4c.
Offline. Run: python -m unittest discover -s tests -t ."""
import json, os, re, shutil, subprocess, tempfile, unittest
from unittest import mock
from engine import config
from engine.valuation import contracts as K

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "engine", "valuation", "contracts.py")

def contract(id, status="active", value=100e6, term=1, **kw):
    return dict(dict(id=id, ticker="X", cik="1", counterparty=id, kind="supply", status=status, total_value_usd=value,
                     term_years=term, revenue_recognized_usd=0, attributable=True), **kw)

FUND = dict(revenue_ttm=100e6, revenue_ttm_end="2026-09-30")


class TestMarkdownCells(unittest.TestCase):
    def test_compiles_on_older_pythons(self):
        # the README promises Python 3.10+; a backslash inside an f-string expression fails before 3.12
        ran = False
        for exe in ("python3.10", "python3.11"):
            path = shutil.which(exe)
            if not path: continue
            ran = True
            r = subprocess.run([path, "-c", f"import ast; ast.parse(open({SRC!r}).read())"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, f"{exe}: {r.stderr[-300:]}")
        if not ran: self.skipTest("no Python 3.10 or 3.11 interpreter here")

    def test_cell_collapses_whitespace_and_escapes_pipes(self):
        self.assertEqual(K.cell("On April\n8, 2025  a|b\tc"), "On April 8, 2025 a\\|b c")
        self.assertEqual(K.cell(None), "")
        self.assertEqual(K.cell("x" * 200, 140), "x" * 140)

    def test_unreviewed_table_rows_stay_on_one_line(self):
        out = dict(generated="2026-12-04", rules=[], companies={}, unreviewed_mentions=[
            dict(cik="1", ticker="X", kind="backlog", value_usd=111e6, counterparty="a hyperscaler to\nprovide capacity",
                 date="2026-08-19", passage="On April\n8, 2025 we signed | a deal\n\nworth $111 million")])
        tmp = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(tmp, "research", "contracts"))
            with mock.patch.object(config, "ROOT", tmp):
                K.write_md("datacenter", out)
            with open(os.path.join(tmp, "research", "contracts", "contracts.md")) as fh:
                lines = fh.read().splitlines()
        finally:
            shutil.rmtree(tmp)
        i = lines.index("| Company | Kind | Value | Counterparty | Date | Passage |")
        row = lines[i + 2]
        self.assertEqual(lines[i + 3:], [])                                    # nothing spilled onto a new line
        self.assertEqual(len(re.findall(r"(?<!\\)\|", row)), 7)                # six cells, the passage pipe escaped
        self.assertIn("On April 8, 2025 we signed \\| a deal worth $111 million", row)
        self.assertIn("a hyperscaler to provide capacity", row)


class TestMentionMatching(unittest.TestCase):
    def duot(self):
        return [dict(id="AXE", cik="1", counterparty="Axe Compute, Inc.", counterparty_named=True, total_value_usd=500e6),
                dict(id="HYPER10", cik="1", counterparty="unnamed investment-grade hyperscaler", counterparty_named=False, total_value_usd=111e6)]

    def attach(self, cs, *mentions):
        return K.attach_mentions(cs, {"cik:1": list(mentions)}, {"1": "X"})

    def test_value_beats_a_name_elsewhere_in_the_passage(self):
        # the reviewed finding: both passages name Axe Compute but describe the $111M hyperscaler contract
        cs = self.duot()
        left = self.attach(cs,
            dict(kind="contract", value_usd=500e6, passage="Contracted Five - year Axe Compute agreements (55 MW, >$500M base payments) and a five - year, 10 MW Columbus hyperscaler agreement (>$111M)."),
            dict(kind="contract", value_usd=111e6, passage="A five - year, 10 MW hyperscaler agreement (>$111M) is announced. GPU fleet sold SPV sold to Axe Compute."),
            dict(kind="colocation / lease", value_usd=111e6, passage="a 10 MW hyperscaler colocation agreement with a total contract value over $111 million, and, separately, a five-year hosting service agreement with Axe Compute"),
            dict(kind="contract", value_usd=50e6, passage="55 MW Axe Compute hosting agreements 10 MW hyperscaler agreement >$50M 2026 revenue outlook"))
        self.assertEqual(len(cs[0]["mentions"]), 1)
        self.assertEqual(len(cs[1]["mentions"]), 2)
        self.assertEqual([m["value_usd"] for m in left], [50e6])               # the outlook is left for review

    def test_new_contract_with_known_counterparty_is_left_for_review(self):
        cs = self.duot()
        left = self.attach(cs, dict(kind="contract", value_usd=300e6, passage="a new $300 million, 30 MW hosting order with Axe Compute"))
        self.assertNotIn("mentions", cs[0])
        self.assertEqual([m["value_usd"] for m in left], [300e6])

    def test_several_value_matches_need_the_name_or_stay_unmatched(self):
        cs = [dict(id="A", cik="1", counterparty="Coherent Corp.", counterparty_named=True, total_value_usd=100e6),
              dict(id="B", cik="1", counterparty="Lumentum", counterparty_named=True, total_value_usd=105e6)]
        left = self.attach(cs, dict(kind="contract", value_usd=103e6, passage="a $103 million agreement with Coherent"),
                               dict(kind="contract", value_usd=103e6, passage="a $103 million agreement with a hyperscaler"))
        self.assertEqual(len(cs[0]["mentions"]), 1)
        self.assertNotIn("mentions", cs[1])
        self.assertEqual(len(left), 1)
        self.assertEqual(left[0]["possible_matches"], ["A", "B"])

    def test_names_match_whole_words_only(self):
        cs = [dict(id="I", cik="1", counterparty="Intel Corporation", counterparty_named=True, total_value_usd=None),
              dict(id="M", cik="1", counterparty="Meta Platforms, Inc.", counterparty_named=True, total_value_usd=None),
              dict(id="D", cik="1", counterparty="Applied Digital Corporation", counterparty_named=True, total_value_usd=None)]
        left = self.attach(cs, dict(kind="contract", value_usd=None, passage="artificial intelligence demand for metal parts, applied as shipment credits"),
                               dict(kind="contract", value_usd=None, passage="an amended master agreement with Intel"))
        self.assertEqual(len(cs[0]["mentions"]), 1)                            # value-less mention, one named counterparty
        self.assertNotIn("mentions", cs[1]); self.assertNotIn("mentions", cs[2])
        self.assertEqual(len(left), 1)

    def test_contract_sized_like_the_backlog_is_not_filed_under_it(self):
        cs = [dict(id="X-BACKLOG", cik="1", kind="backlog", aggregate=True, total_value_usd=96.7e6),
              dict(id="X-ACV", cik="1", kind="acv", aggregate=True, total_value_usd=300e6)]
        left = self.attach(cs, dict(kind="order", value_usd=100e6, passage="we received a $100 million order for gearing"),
                               dict(kind="contract", value_usd=96.7e6, passage="backlog of $96.7 million at quarter end"),
                               dict(kind="contract", value_usd=300e6, passage="Annual Contract Value (ACV) of $300.0 million"))
        self.assertEqual(len(cs[0]["mentions"]), 1)
        self.assertEqual(len(cs[1]["mentions"]), 1)
        self.assertEqual([m["value_usd"] for m in left], [100e6])


class TestStatusAllowList(unittest.TestCase):
    def test_only_active_statuses_count(self):
        cs = [contract("A", "terminated", 500e6, 5, revenue_start="2027-01"), contract("B", "canceled"),
              contract("C", None, 50e6), contract("D", "actve"), contract("E", "suspended"), contract("OK", "active", 10e6)]
        out = K.summarize(cs, [], FUND)
        t = out["totals"]
        self.assertEqual([r["id"] for r in out["contracts"]], ["OK"])
        self.assertEqual(t["committed_annual_usd"], 10e6)
        self.assertEqual(t["incremental_annual_usd"], 10e6)
        self.assertAlmostEqual(t["incremental_vs_ttm"], 0.1)
        self.assertEqual(t["status_unknown"], 3)                               # missing, typo, suspended
        self.assertEqual(t["committed_qualifier"], "at least")                 # they might still be live
        reasons = {r["id"]: r["excluded_reason"] for r in out["excluded"]}
        self.assertEqual(reasons["A"], "terminated"); self.assertEqual(reasons["B"], "canceled")
        self.assertIn("status missing", reasons["C"]); self.assertIn("'actve' not recognized", reasons["D"])

    def test_incremental_needs_an_active_binding_contract(self):
        for c in (contract("T", "terminated"), contract("N", None), contract("U", "active", binding="no")):
            self.assertIsNone(K.incremental(c, "2026-09-30")[0], c)
        self.assertEqual(K.incremental(contract("K"), "2026-09-30")[0], 100e6)


class TestUnknownContracts(unittest.TestCase):
    def test_undisclosed_value_is_unknown_not_zero(self):
        cs = [contract("K"), contract("U", value=None, term=None, kind="capacity_reservation")]
        t = K.summarize(cs, [], FUND)["totals"]
        self.assertEqual(t["committed_annual_usd"], 100e6)
        self.assertEqual(t["committed_unknown"], 1)
        self.assertEqual(t["incremental_unknown"], 1)
        self.assertEqual(t["committed_qualifier"], "at least")
        self.assertEqual(t["incremental_qualifier"], "at least")
        alone = K.summarize([contract("K")], [], FUND)["totals"]
        self.assertEqual((alone["committed_unknown"], alone["incremental_unknown"]), (0, 0))
        self.assertIsNone(alone["committed_qualifier"]); self.assertIsNone(alone["incremental_qualifier"])

    def test_all_unknown_stays_none(self):
        t = K.summarize([contract("U", value=None, term=None)], [], FUND)["totals"]
        self.assertIsNone(t["committed_annual_usd"]); self.assertIsNone(t["incremental_annual_usd"])
        self.assertIsNone(t["committed_qualifier"])
        self.assertEqual((t["committed_unknown"], t["incremental_unknown"]), (1, 1))


class TestTTMOnly(unittest.TestCase):
    def test_year_to_date_is_not_reported_as_ttm(self):
        f = dict(revenue_ttm=None, revenue_ttm_end=None, revenue_ytd=18.8e6, revenue_ytd_end="2026-09-30", revenue_q_end="2026-09-30")
        cs = [contract("L", value=111e6, term=5, revenue_start="2027-01", revenue_recognized_usd=None)]
        t = K.summarize(cs, [], f, as_of="2026-12-04")["totals"]
        self.assertIsNone(t["revenue_ttm_usd"]); self.assertIsNone(t["ttm_end"]); self.assertIsNone(t["incremental_vs_ttm"])
        self.assertEqual((t["revenue_ytd_usd"], t["revenue_ytd_end"]), (18.8e6, "2026-09-30"))
        # revenue starting after the latest reported period is still known to be incremental
        self.assertEqual(t["latest_period_end"], "2026-09-30")
        self.assertAlmostEqual(t["incremental_annual_usd"], 22.2e6)

    def test_ttm_used_when_known(self):
        t = K.summarize([contract("K")], [], dict(FUND, revenue_ytd=75e6, revenue_ytd_end="2026-09-30"))["totals"]
        self.assertEqual((t["revenue_ttm_usd"], t["ttm_end"]), (100e6, "2026-09-30"))


class TestStalePeriodEnd(unittest.TestCase):
    """The latest reported period decides what is 'not yet in reported revenue'. A period that ended
    years ago (FMS 2016-09-30, WWR 2020-06-30 while their share counts are recent) is not current, so
    it is unknown, never a reason to count a contract billing since 2024 as future revenue."""
    STALE = dict(revenue_ttm=None, revenue_ytd_end="2016-09-30", revenue_q_end="2016-09-30", shares_date="2025-12-31")

    def billing_since_2024(self, **kw):
        return contract("L", revenue_start="2024-01", revenue_recognized_usd=None, **kw)

    def test_checker_repro_stale_ytd_end_is_unknown(self):
        out = K.summarize([self.billing_since_2024()], [], self.STALE, as_of="2026-12-04")
        t, row = out["totals"], out["contracts"][0]
        self.assertIsNone(row["incremental_annual_usd"])
        self.assertNotIn("starts after", row["incremental_note"])
        self.assertIn("unknown or out of date", row["incremental_note"])
        self.assertIsNone(t["incremental_annual_usd"]); self.assertEqual(t["incremental_unknown"], 1)
        self.assertIsNone(t["latest_period_end"]); self.assertEqual(t["stale_period_end"], "2016-09-30")
        self.assertEqual(t["committed_annual_usd"], 100e6)                     # still committed, just not known to be incremental

    def test_stale_against_the_share_count_even_with_an_old_as_of(self):
        row = K.summarize([self.billing_since_2024()], [], self.STALE, as_of="2017-01-01")["contracts"][0]
        self.assertIsNone(row["incremental_annual_usd"])                       # shares dated 2025-12-31 are the newer reference

    def test_stale_against_today_when_the_share_count_is_old_too(self):
        f = dict(revenue_ttm=None, revenue_ytd_end="2019-03-31", revenue_q_end="2019-03-31", shares_date="2019-03-31")
        t = K.summarize([self.billing_since_2024()], [], f)["totals"]          # as_of defaults to today
        self.assertIsNone(t["latest_period_end"]); self.assertIsNone(t["incremental_annual_usd"])

    def test_no_revenue_recognized_is_still_incremental(self):
        t = K.summarize([contract("Z", revenue_start="2024-01")], [], self.STALE, as_of="2026-12-04")["totals"]
        self.assertEqual(t["incremental_annual_usd"], 100e6); self.assertEqual(t["incremental_unknown"], 0)

    def test_latest_of_the_periods_is_used(self):
        # QPRC-like: year to date to 2026-09-30, last single quarter tagged 2022-09-30
        f = dict(revenue_ttm=None, revenue_ytd_end="2026-09-30", revenue_q_end="2022-09-30", shares_date="2026-11-13")
        self.assertEqual(K.latest_period_end(f, "2026-12-04"), ("2026-09-30", None))
        # a contract starting before the latest period may already be in revenue: unknown, not incremental
        row = K.summarize([contract("Q", revenue_start="2024-01", revenue_recognized_usd=None)], [], f, as_of="2026-12-04")["contracts"][0]
        self.assertIsNone(row["incremental_annual_usd"])
        self.assertIn("partly in reported revenue", row["incremental_note"])

    def test_recent_period_still_counts_a_later_start(self):
        f = dict(revenue_ttm=None, revenue_ytd_end="2026-09-30", revenue_q_end="2026-09-30", shares_date="2026-11-13")
        row = K.summarize([contract("N", revenue_start="2027-01", revenue_recognized_usd=None)], [], f, as_of="2026-12-04")["contracts"][0]
        self.assertEqual(row["incremental_annual_usd"], 100e6)
        self.assertEqual(row["incremental_note"], "starts after the latest reported period")

    def test_threshold_is_about_fifteen_months(self):
        self.assertEqual(K.latest_period_end(dict(revenue_q_end="2025-09-30"), "2026-12-29"), ("2025-09-30", None))   # 455 days
        self.assertEqual(K.latest_period_end(dict(revenue_q_end="2025-09-30"), "2027-01-02"), (None, "2025-09-30"))   # 459 days
        self.assertEqual(K.latest_period_end({}, "2026-12-04"), (None, None))
        self.assertEqual(K.latest_period_end(dict(revenue_q_end="not a date"), "2026-12-04"), (None, None))

    def test_markdown_says_unknown_and_names_the_old_date(self):
        out = K.summarize([self.billing_since_2024()], [], self.STALE, as_of="2026-12-04")
        doc = dict(generated="2026-12-04", rules=[], unreviewed_mentions=[], companies={"FMS": dict(ticker="FMS", cik="1", name="F", **out)})
        tmp = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(tmp, "research", "contracts"))
            with mock.patch.object(config, "ROOT", tmp):
                K.write_md("datacenter", doc)
            with open(os.path.join(tmp, "research", "contracts", "contracts.md")) as fh:
                md = fh.read()
        finally:
            shutil.rmtree(tmp)
        self.assertIn("latest reported period unknown (the newest on file ends 2016-09-30, too old to be current)", md)
        self.assertNotIn("latest reported period ends 2016-09-30", md)
        self.assertIn("incremental to reported revenue (TTM revenue unknown; latest reported period unknown", md)


class TestDilution(unittest.TestCase):
    def shares(self, date):
        return dict(id="S", investor="Micron", instrument="common stock", date=date, treatment=dict(dilutive=True, issued_shares=10e6))

    def test_issued_shares_already_in_the_share_count_add_nothing(self):
        f = dict(FUND, shares=388e6, shares_date="2026-11-05")
        out = K.summarize([], [self.shares("2026-10-05")], f, shares=388e6)
        self.assertEqual(out["totals"]["customer_investment_dilution"], 0.0)
        self.assertTrue(out["customer_investments"][0]["issued_shares_in_share_count"])

    def test_issued_after_the_share_count_still_dilute(self):
        out = K.summarize([], [self.shares("2026-11-20")], dict(FUND, shares_date="2026-11-05"), shares=388e6)
        self.assertAlmostEqual(out["totals"]["customer_investment_dilution"], 10e6 / 388e6)

    def test_issued_with_unknown_dates_is_unknown(self):
        out = K.summarize([], [self.shares(None)], dict(FUND, shares_date="2026-11-05"), shares=388e6)
        self.assertIsNone(out["totals"]["customer_investment_dilution"])
        self.assertEqual(out["totals"]["customer_investment_dilution_unknown"], 1)

    def test_discounted_conversion_and_cap(self):
        t = dict(dilutive=True, conversion_amount_usd=11.6e6, conversion_price_max_vs_market=0.9)
        self.assertAlmostEqual(K.dilution(t, market_cap=100e6), 11.6e6 / 90e6)
        self.assertAlmostEqual(K.dilution(dict(t, conversion_cap_vs_shares=0.2), market_cap=10e6), 0.2)
        self.assertAlmostEqual(K.dilution(dict(dilutive=True, conversion_amount_usd=11.6e6), market_cap=100e6), 0.116)

    def test_svco_record_carries_the_conversion_terms(self):
        from engine.ingestion.market_data import licensing as LIC
        p = os.path.join(config.ROOT, "research", "contracts", "contracts.json")
        pub = next(i for i in K.load_reviewed()["customer_investments"] if i["id"] == "SVCO-MICRON-NOTE-2026")
        # the public copy withholds the terms whole (they are in market words); the full copy, when there is one, keeps them
        self.assertIn(pub["conversion"], (LIC.STUB,) + ((pub["conversion"],) if "90% of fair market value" in pub["conversion"] else ()))
        n = next(i for i in LIC.read_json(p)["customer_investments"] if i["id"] == "SVCO-MICRON-NOTE-2026")
        if os.path.exists(LIC.private_twin(p, create=False)):
            self.assertIn("90% of fair market value", n["conversion"])
        self.assertEqual(n["treatment"]["conversion_price_max_vs_market"], 0.9)
        self.assertEqual(n["treatment"]["conversion_cap_vs_shares"], 0.2)


class TestBuildRPO(unittest.TestCase):
    def test_investment_only_ticker_keeps_its_filed_rpo(self):
        tmp = tempfile.mkdtemp()
        try:
            data = os.path.join(tmp, "data")
            for d in (data, os.path.join(tmp, "research", "contracts")): os.makedirs(d)
            with open(os.path.join(tmp, "research", "contracts", "contracts.json"), "w") as fh:
                json.dump(dict(contracts=[], customer_investments=[
                    dict(id="V-NOTE", ticker="V", cik="0000000009", investor="Micron", instrument="convertible note", date="2026-08-06",
                         principal_usd=10e6, treatment=dict(debt_usd=10e6, liability_usd=0, dilutive=True, conversion_amount_usd=11.6e6))]), fh)
            with open(os.path.join(data, "discovered.json"), "w") as fh:
                json.dump(dict(companies=[dict(cik="0000000009", tickers=["V"], name="V Corp", fundamentals=dict(
                    revenue_ttm=70.1e6, revenue_ttm_end="2026-09-30", rpo=53.2e6, rpo_date="2026-09-30", shares=34e6, shares_date="2026-11-02"))]), fh)
            with mock.patch.object(config, "ROOT", tmp), mock.patch.object(config, "data_dir", lambda s: data):
                out = K.build("datacenter")
        finally:
            shutil.rmtree(tmp)
        v = out["companies"]["V"]
        self.assertEqual(v["cik"], "0000000009")
        self.assertEqual([(a["id"], a["kind"], a["total_value_usd"], a["as_of"]) for a in v["aggregates"]], [("V-RPO", "rpo", 53.2e6, "2026-09-30")])
        self.assertEqual(v["totals"]["revenue_ttm_usd"], 70.1e6)
        self.assertIsNone(v["totals"]["committed_annual_usd"])                 # the RPO is never added to contracts
        self.assertEqual(v["totals"]["customer_investment_debt_usd"], 10e6)


if __name__ == "__main__":
    unittest.main()
