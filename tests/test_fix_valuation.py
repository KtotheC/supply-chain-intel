"""Regression tests for the valuation findings of the review of 316de4c (debt and cash for EV, diluted
shares and splits, unknown debt, FCF with unknown capex, look-ahead in history, shares at the balance
sheet date, a failed company-facts fetch). Offline: SEC fetches and prices are mocked.
Run: python -m unittest discover -s tests -t ."""
import datetime, json, os, tempfile, unittest
from unittest import mock
from engine.valuation import history as H
from engine.valuation.fundamentals import fundamentals, ttm, _rows

M = 1e6

def inst(**tags):
    """Balance sheet facts at one date: inst(LongTermDebt=5e6) -> us-gaap instants dated 2026-09-30."""
    return {"us-gaap": {t: {"units": {"USD": [dict(end="2026-09-30", val=v, filed="2026-11-12")]}} for t, v in tags.items()}}

def dur(rows): return {"units": {"USD": rows}}
def dump(obj, path):
    with open(path, "w") as fh: json.dump(obj, fh)
def load(path):
    with open(path) as fh: return json.load(fh)
def row(start, end, val, filed): return dict(start=start, end=end, val=val, filed=filed)

class TestDebtAndCash(unittest.TestCase):
    """Finding 1 (double counting, short-term borrowings dropped, restricted cash) and finding 3 (missing tags)."""
    def debt(self, **tags): return H.debt_at(inst(**tags), "2026-09-30")

    def test_totals_not_added_to_their_parts(self):
        # AXTI 2026-09-30: DebtCurrent = LongTermDebtCurrent + ShortTermBorrowings; LongTermLoansPayable repeats the noncurrent line
        self.assertAlmostEqual(self.debt(LongTermDebtNoncurrent=15.5 * M, LongTermDebtCurrent=5.7 * M, DebtCurrent=72.461 * M,
                                         ShortTermBorrowings=66.8 * M, LongTermLoansPayable=15.5 * M), 87.961 * M)
        # AXTI 2025-12-31: DebtCurrent, ShortTermBorrowings and LinesOfCreditCurrent are one borrowing; a noncurrent credit line
        self.assertAlmostEqual(self.debt(LongTermDebtCurrent=4.3 * M, DebtCurrent=62.796 * M, ShortTermBorrowings=58.6 * M,
                                         LinesOfCreditCurrent=62.8 * M, LongTermLineOfCredit=5.2 * M), 67.996 * M)
        # a convertible total with its own current part (AIMD)
        self.assertAlmostEqual(self.debt(ConvertibleNotesPayable=11 * M, ConvertibleNotesPayableCurrent=11 * M, LoansPayableCurrent=2.81 * M), 13.81 * M)

    def test_short_term_borrowings_kept_with_long_term_total(self):
        # ACMR: LongTermDebt is long-term only; the 130.7M of short-term borrowings used to be dropped
        self.assertAlmostEqual(self.debt(LongTermDebt=212.397 * M, LongTermDebtNoncurrent=148.276 * M, LongTermDebtCurrent=64.121 * M,
                                         ShortTermBorrowings=130.746 * M), 343.143 * M)
        self.assertAlmostEqual(self.debt(LongTermDebt=100 * M, ShortTermBorrowings=30 * M), 130 * M)

    def test_debt_current_with_long_term_debt_line(self):
        # filers that tag current debt as DebtCurrent use LongTermDebt for the noncurrent line (ADBE, SWKS)
        self.assertAlmostEqual(self.debt(LongTermDebt=2138 * M, DebtCurrent=1497 * M), 3635 * M)

    def test_total_smaller_than_a_part_is_a_line(self):
        # AKOM: a 1.6M DebtCurrent line next to larger, separate current debt lines
        self.assertAlmostEqual(self.debt(DebtCurrent=1.582708 * M, ConvertibleNotesPayableCurrent=23.1732 * M, ConvertibleNotesPayable=23.2 * M,
                                         ShortTermBorrowings=7.242242 * M, BridgeLoan=10 * M), (1.582708 + 23.1732 + 7.242242 + 10) * M)

    def test_whole_debt_total(self):
        # GATX-like: lines under custom tags; the filer's combined total is a floor
        self.assertEqual(self.debt(OtherShortTermBorrowings=34.6 * M, DebtLongtermAndShorttermCombinedAmount=11938.6 * M), 11938.6 * M)
        # CSIQ-like: LongTermDebt equals the combined total, so short-term borrowings are already in it
        self.assertEqual(self.debt(LongTermDebt=6010 * M, DebtLongtermAndShorttermCombinedAmount=6010 * M, ShortTermBorrowings=2389 * M), 6010 * M)
        # MVST-like: a narrower combined total does not cut the balance sheet lines
        self.assertAlmostEqual(self.debt(DebtCurrent=196 * M, LongTermDebt=14.468 * M, DebtLongtermAndShorttermCombinedAmount=135.262 * M), 210.468 * M)

    def test_more_debt_than_liabilities_is_unknown(self):
        self.assertIsNone(self.debt(LongTermDebt=3684 * M, Liabilities=6.904 * M))   # SODI: scaling error

    def test_debt_under_other_tags(self):
        self.assertEqual(self.debt(ConvertibleDebtNoncurrent=519.833 * M), 519.833 * M)                     # CAMT
        self.assertEqual(self.debt(LongTermDebtAndCapitalLeaseObligations=16778 * M, LongTermDebtAndCapitalLeaseObligationsCurrent=745 * M,
                                   ShortTermBankLoansAndNotesPayable=16 * M), 17539 * M)                       # DOW
        self.assertEqual(self.debt(NotesPayableCurrent=103 * M), 103 * M)                                      # DQ
        self.assertEqual(self.debt(ConvertibleLongTermNotesPayable=10.108 * M), 10.108 * M)                    # SVCO's Micron note
        self.assertEqual(self.debt(SeniorNotes=500 * M), 500 * M)

    def test_unknown_debt_is_none_and_explicit_zero_is_zero(self):
        self.assertIsNone(self.debt(CashAndCashEquivalentsAtCarryingValue=5 * M))
        self.assertEqual(self.debt(LongTermDebt=0), 0)

    def test_one_amount_under_two_names_in_the_main_slots(self):
        # DOV: ShortTermBorrowings is the current maturities line again (3,948.0M before)
        self.assertAlmostEqual(self.debt(LongTermDebt=3264.59 * M, LongTermDebtNoncurrent=2581.187 * M, LongTermDebtCurrent=683.403 * M,
                                         ShortTermBorrowings=683.403 * M), 3264.59 * M)
        # MOBX: LongTermDebt is the DebtCurrent line (4.784M before)
        self.assertAlmostEqual(self.debt(LongTermDebt=2.392 * M, DebtCurrent=2.392 * M, Liabilities=26.711 * M), 2.392 * M)
        # SUPX: LongTermDebt is the OtherShortTermBorrowings line (4.446M before)
        self.assertAlmostEqual(self.debt(LongTermDebt=2.222872 * M, OtherShortTermBorrowings=2.222872 * M), 2.222872 * M)
        # IBM: short-term debt holds the current maturities (7,009M) and 4M more: one item, not two
        self.assertAlmostEqual(self.debt(LongTermDebtNoncurrent=56804 * M, LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities=63813 * M,
                                         LongTermDebtAndCapitalLeaseObligationsCurrent=7009 * M, ShortTermBorrowings=7013 * M), 63813 * M)

    def test_long_term_debt_holds_its_current_parts(self):
        # SBC: LongTermDebt (= LoansPayable) = LoansPayableCurrent + LongTermLoansPayable; the 0.2M DebtCurrent is another line
        d = self.debt(LongTermDebt=33.603133 * M, LoansPayable=33.603133 * M, LoansPayableCurrent=8.757956 * M,
                      LongTermLoansPayable=24.845177 * M, DebtCurrent=0.201722 * M, Liabilities=121.35011 * M)
        self.assertAlmostEqual(d, (33.603133 + 0.201722) * M)   # 42.6M before
        # RGTI 2022-09-30: LongTermDebt (principal) holds the current loan; carrying 22.999 + 6.834 (38.8M before)
        self.assertAlmostEqual(self.debt(LongTermDebt=32 * M, DebtCurrent=6.834 * M, LoansPayableCurrent=6.834 * M, LongTermLoansPayable=22.999 * M,
                                         DebtInstrumentCarryingAmount=32 * M, Liabilities=46.781 * M, LiabilitiesCurrent=16.305 * M), 32 * M)
        # NDSN: LongTermDebt = noncurrent + current maturities + commercial paper
        self.assertAlmostEqual(self.debt(LongTermDebt=1731.005 * M, LongTermDebtNoncurrent=1529.005 * M, LongTermDebtCurrent=10 * M,
                                         CommercialPaper=192 * M), 1731.005 * M)

    def test_whole_current_line(self):
        # PH: LongTermDebtAndCapitalLeaseObligationsCurrent (4,744M) already holds the maturities (DebtCurrent 1,906M, which
        # LongTermDebt - noncurrent identifies) and commercial paper (2,800M): 22,184M before, 14,640M at 316de4c
        self.assertAlmostEqual(self.debt(LongTermDebtAndCapitalLeaseObligations=12734 * M, LongTermDebt=14640 * M, DebtCurrent=1906 * M,
                                         CommercialPaper=2800 * M, LongTermDebtAndCapitalLeaseObligationsCurrent=4744 * M, OtherLongTermDebt=102 * M,
                                         Liabilities=25857 * M, LiabilitiesCurrent=9219 * M), 17478 * M)
        # BCO: DebtCurrent = maturities + short-term borrowings, and LongTermDebt...IncludingCurrentMaturities holds all of it
        self.assertAlmostEqual(self.debt(LongTermDebtNoncurrent=3798.1 * M, LongTermDebtAndCapitalLeaseObligations=3903.4 * M,
                                         LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities=4155.1 * M, LongTermDebtCurrent=105.3 * M,
                                         DebtCurrent=357 * M, ShortTermBorrowings=251.7 * M), 4155.1 * M)
        # ITW, BA: DebtCurrent is wider than LongTermDebt - noncurrent (it holds commercial paper / finance leases)
        self.assertAlmostEqual(self.debt(LongTermDebtNoncurrent=7153 * M, LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities=9003 * M,
                                         DebtCurrent=2219 * M, CommercialPaper=369 * M), 9372 * M)
        self.assertAlmostEqual(self.debt(LongTermDebtAndCapitalLeaseObligations=41351 * M, LongTermDebt=45606 * M, DebtCurrent=4569 * M), 45920 * M)

    def test_larger_current_maturities_alternative(self):
        # OC: LongTermDebtCurrent (40M) is narrower than LongTermDebtAndCapitalLeaseObligationsCurrent (539M, with the senior
        # notes due); LongTermDebt = noncurrent + 539M; short-term borrowings are separate (4,392M before)
        self.assertAlmostEqual(self.debt(LongTermDebtNoncurrent=4250 * M, LongTermDebtAndCapitalLeaseObligations=4250 * M, LongTermDebt=4789 * M,
                                         LongTermDebtAndCapitalLeaseObligationsCurrent=539 * M, LongTermDebtCurrent=40 * M, SeniorNotesCurrent=499 * M,
                                         ShortTermBorrowings=102 * M, Liabilities=8646 * M, LiabilitiesCurrent=2676 * M), 4891 * M)

    def test_long_term_debt_is_a_floor(self):
        # TRGP: the current portion is under a custom tag; LongTermDebt shows it (19,282M before)
        self.assertAlmostEqual(self.debt(LongTermDebtAndCapitalLeaseObligations=19282 * M, LongTermDebt=19844.5 * M), 19844.5 * M)
        # HLIO: LongTermDebt also holds a long-term credit line; the rest is not current debt, so it fits current liabilities
        self.assertAlmostEqual(self.debt(LongTermDebt=437.679 * M, LongTermDebtNoncurrent=182.272 * M, LongTermDebtCurrent=15.662 * M,
                                         LiabilitiesCurrent=150.99 * M, Liabilities=682.047 * M), 437.679 * M)
        # QMCO: all of it current (LongTermDebt 0 is the noncurrent line)
        self.assertAlmostEqual(self.debt(LongTermDebt=0, LongTermDebtCurrent=99.634 * M), 99.634 * M)

    def test_footnote_parts_not_added(self):
        # MTRN: ShortTermBorrowings is the maturities line again; LinesOfCreditCurrent / UnsecuredDebtCurrent are footnote
        # figures inside LongTermDebt (566M before)
        self.assertAlmostEqual(self.debt(LongTermDebt=398.589 * M, LongTermDebtNoncurrent=377.44 * M, LongTermDebtCurrent=19.609 * M,
                                         ShortTermBorrowings=19.609 * M, LinesOfCreditCurrent=169.125 * M, UnsecuredDebtCurrent=217.969 * M,
                                         OtherLongTermDebt=0.902 * M, LiabilitiesCurrent=306.139 * M), 398.589 * M)
        # ALUR: the convertible notes tagged both noncurrent and current (more than all current liabilities)
        self.assertAlmostEqual(self.debt(LongTermDebtCurrent=35.71 * M, LongTermDebtNoncurrent=35.71 * M, ConvertibleLongTermNotesPayable=35.71 * M,
                                         LiabilitiesCurrent=18.863 * M, Liabilities=110.791 * M), 35.71 * M)

    def test_long_term_debt_as_noncurrent_line(self):
        # BIIB: LongTermDebt is the noncurrent line; the current notes are tagged SecuredDebtCurrent (NotesPayable 7,692M)
        self.assertAlmostEqual(self.debt(LongTermDebt=7292 * M, SecuredDebtCurrent=400 * M, NotesPayable=7692 * M,
                                         Liabilities=13132 * M, LiabilitiesCurrent=3898.4 * M), 7692 * M)
        # EMMA: LongTermDebt is more than the noncurrent liabilities, so it holds the current convertible notes
        self.assertAlmostEqual(self.debt(LongTermDebt=25.022 * M, ConvertibleNotesPayableCurrent=17.309 * M,
                                         Liabilities=86.387 * M, LiabilitiesCurrent=72.886 * M), 25.022 * M)

    def test_liabilities_guard(self):
        # AQN: no Liabilities tag; liabilities and equity less equity is 9,088M, below the 9,675M the lines add up to,
        # and the current lines (3,506M) are above current liabilities (1,199M): unknown
        aqn = dict(LongTermDebt=6532.9 * M, LongTermDebtNoncurrent=6168.9 * M, LongTermDebtCurrent=364 * M, ShortTermBorrowings=1213.9 * M,
                   LinesOfCreditCurrent=1928.5 * M, LiabilitiesCurrent=1198.9 * M, LiabilitiesNoncurrent=7889 * M,
                   LiabilitiesAndStockholdersEquity=14136.2 * M, StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest=5048.3 * M)
        self.assertIsNone(self.debt(**aqn))
        aqn.pop("LiabilitiesAndStockholdersEquity")
        self.assertIsNone(self.debt(**aqn))   # the current-liabilities check alone
        # PEG: a utility's "noncurrent liabilities" subtotal leaves out long-term debt; current + noncurrent is no ceiling
        self.assertAlmostEqual(self.debt(LongTermDebt=23591 * M, LongTermDebtNoncurrent=22741 * M, LongTermDebtCurrent=850 * M, CommercialPaper=950 * M,
                                         LiabilitiesCurrent=5193 * M, LiabilitiesNoncurrent=13550 * M, LiabilitiesAndStockholdersEquity=58813 * M,
                                         StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest=17329 * M), 24541 * M)
        # current debt above all current liabilities is a tagging error: unknown
        self.assertIsNone(self.debt(ConvertibleDebtCurrent=12.659 * M, LiabilitiesCurrent=5.758 * M, Liabilities=18.448 * M))

    def test_cash_excludes_restricted_cash(self):
        f = inst(CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents=526.672 * M, CashAndCashEquivalentsAtCarryingValue=485.472 * M)
        self.assertEqual(H.instant_at(f, H.CASH, "2026-09-30"), 485.472 * M)
        f = inst(CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents=526.672 * M)   # fallback only
        self.assertEqual(H.instant_at(f, H.CASH, "2026-09-30"), 526.672 * M)

class Company:
    """Synthetic filer: calendar quarters, 10-Qs filed 40 days after quarter end, 10-Ks 60 days after."""
    def __init__(self, years=(2023, 2024, 2025), shares=10e6, debt=None, capex=True):
        self.f = {"us-gaap": {}, "dei": {}}
        rev, ocf, cap, dil = [], [], [], []
        for y in years:
            for q, e in enumerate(("03-31", "06-30", "09-30", "12-31")):
                end = f"{y}-{e}"
                filed = (datetime.date.fromisoformat(end) + datetime.timedelta(days=60 if q == 3 else 40)).isoformat()
                rev.append(row(f"{y}-01-01", end, 25e6 * (q + 1), filed))
                ocf.append(row(f"{y}-01-01", end, 2.5e6 * (q + 1), filed))
                cap.append(row(f"{y}-01-01", end, 1e6 * (q + 1), filed))
                qs = (datetime.date.fromisoformat(end) - datetime.timedelta(days=89)).isoformat()
                dil.append(dict(start=qs, end=end, val=shares, filed=filed))
                self.add("CashAndCashEquivalentsAtCarryingValue", end, 10e6, filed)
                if debt is not None: self.add("LongTermDebt", end, debt, filed)
                self.add("EntityCommonStockSharesOutstanding", (datetime.date.fromisoformat(filed) - datetime.timedelta(days=5)).isoformat(),
                         shares, filed, ns="dei", unit="shares")
        g = self.f["us-gaap"]
        g["Revenues"] = dur(rev); g["NetCashProvidedByUsedInOperatingActivities"] = dur(ocf)
        if capex: g["PaymentsToAcquirePropertyPlantAndEquipment"] = dur(cap)
        g["WeightedAverageNumberOfDilutedSharesOutstanding"] = {"units": {"shares": dil}}

    def add(self, tag, end, val, filed, ns="us-gaap", unit="USD"):
        self.f[ns].setdefault(tag, {"units": {unit: []}})["units"][unit].append(dict(end=end, val=val, filed=filed))
        return self

def daily(start, end, close, split_on=None, factor=None):
    out, d = [], datetime.date.fromisoformat(start)
    while d <= datetime.date.fromisoformat(end):
        p = dict(date=d.isoformat(), close=close(d) if callable(close) else close, volume=1000)
        if split_on and d.isoformat() == split_on: p["split"] = factor
        out.append(p); d += datetime.timedelta(days=1)
    return out

class TestUnknownDebtLeavesEVUnknown(unittest.TestCase):
    """Finding 3: unknown debt used to be read as zero."""
    def test_no_debt_tag(self):
        c = Company()
        p = H.point(c.f, [dict(date="2025-09-30", close=10.0)], "2025-09-30", as_of=H.reported_by(c.f, "2025-09-30"))
        self.assertEqual(p["market_cap"], 100e6)
        self.assertIsNone(p["ev"]); self.assertIn("debt", p["unknown"]); self.assertNotIn("ev_revenue", p)

    def test_explicit_zero_debt(self):
        c = Company(debt=0)
        p = H.point(c.f, [dict(date="2025-09-30", close=10.0)], "2025-09-30", as_of=H.reported_by(c.f, "2025-09-30"))
        self.assertEqual(p["ev"], 100e6 - 10e6); self.assertEqual(p["unknown"], [])

    def test_customer_note_not_counted_twice_today(self):
        # SVCO: the Micron note is debt on the balance sheet; counted as conversion shares today, it is taken out of debt
        c = Company(debt=0)
        c.add("ConvertibleLongTermNotesPayable", "2025-12-31", 10.108e6, "2026-03-01")
        c.f["us-gaap"].pop("LongTermDebt")
        prices = daily("2025-01-01", "2026-03-10", 10.0)
        n = H.valuation(c.f, prices, conversion_usd=11.6e6, converted_debt_usd=10e6)["now"]
        self.assertAlmostEqual(n["conversion_shares"], 1.16e6)
        self.assertAlmostEqual(n["ev"], 10.0 * (10e6 + 1.16e6) + (10.108e6 - 10e6) - 10e6)

class TestDilutedShares(unittest.TestCase):
    """Finding 2: split-restated or mis-scaled diluted counts, and fiscal year ends."""
    def test_split_restated_comparative_not_used(self):
        # FTNT 2022-03-31: 164.2M as reported, 820.8M restated after the 5:1 split in the next year's 10-Q
        c = Company(years=(2021, 2022), shares=160.5e6)
        dil = c.f["us-gaap"]["WeightedAverageNumberOfDilutedSharesOutstanding"]["units"]["shares"]
        q = next(r for r in dil if r["end"] == "2022-03-31"); q["val"] = 164.2e6
        dil.append(dict(q, val=820.8e6, filed="2023-05-08"))
        p = H.point(c.f, [dict(date="2022-03-31", close=341.70)], "2022-03-31", as_of=H.reported_by(c.f, "2022-03-31"))
        self.assertEqual(p["diluted_shares"], 164.2e6)
        self.assertAlmostEqual(p["fd_market_cap"], 341.70 * 164.2e6)

    def test_scaling_error_rejected(self):
        c = Company(debt=0)   # LAKE-like: diluted count tagged 1000x too big in the original filing
        for r in c.f["us-gaap"]["WeightedAverageNumberOfDilutedSharesOutstanding"]["units"]["shares"]:
            if r["end"] == "2025-06-30": r["val"] *= 1000
        p = H.point(c.f, [dict(date="2025-06-30", close=10.0)], "2025-06-30", as_of=H.reported_by(c.f, "2025-06-30"))
        self.assertIsNone(p["diluted_shares"]); self.assertIsNone(p["fd_market_cap"]); self.assertIsNone(p["ev"])
        self.assertIn("diluted_shares", p["unknown"])
        self.assertEqual(p["market_cap"], 100e6)   # basic market cap still known

    def test_fiscal_year_end_uses_annual_count(self):
        c = Company(debt=0)   # a 10-K gives only the year's weighted average
        dil = c.f["us-gaap"]["WeightedAverageNumberOfDilutedSharesOutstanding"]["units"]["shares"]
        dil[:] = [r for r in dil if r["end"] != "2025-12-31"] + [dict(start="2025-01-01", end="2025-12-31", val=10.5e6, filed="2026-03-01")]
        p = H.point(c.f, [dict(date="2025-12-31", close=10.0)], "2025-12-31", as_of=H.reported_by(c.f, "2025-12-31"))
        self.assertEqual(p["diluted_shares"], 10.5e6)
        self.assertEqual(p["fd_shares"], 10.5e6)

    def test_basic_and_diluted_tag(self):
        c = Company(debt=0)   # a loss quarter tagged with the single basic-and-diluted figure
        g = c.f["us-gaap"]
        g["WeightedAverageNumberOfShareOutstandingBasicAndDiluted"] = g.pop("WeightedAverageNumberOfDilutedSharesOutstanding")
        p = H.point(c.f, [dict(date="2025-06-30", close=10.0)], "2025-06-30", as_of=H.reported_by(c.f, "2025-06-30"))
        self.assertEqual(p["diluted_shares"], 10e6); self.assertEqual(p["ev"], 90e6)

    def test_split_after_last_cover_date(self):
        # 'now' pairs today's post-split close with the pre-split cover count unless the split factor is applied
        c = Company(debt=0)
        prices = daily("2025-01-01", "2026-04-30", lambda d: 50.0 if d < datetime.date(2026, 4, 1) else 10.0, split_on="2026-04-01", factor=5.0)
        n = H.valuation(c.f, prices)["now"]
        self.assertEqual(n["shares"], 50e6)
        self.assertEqual(n["market_cap"], 500e6)
        self.assertEqual(n["diluted_shares"], 50e6)

    def test_split_adjust(self):
        prices = [dict(date="2026-01-01", close=1), dict(date="2026-01-02", close=1, split=5.0), dict(date="2026-01-03", close=1)]
        self.assertEqual(H.split_adjust(prices, 10, "2026-01-01", "2026-01-03"), 50)
        self.assertEqual(H.split_adjust(prices, 50, "2026-01-03", "2026-01-01"), 10)
        self.assertEqual(H.split_adjust([], 10, "2026-01-01", "2026-01-03"), 10)

class TestFreeCashFlow(unittest.TestCase):
    """Finding 4: unknown capex was read as zero, and capex from another period was subtracted."""
    def facts(self, capex_rows):
        ocf = [row("2025-01-01", "2025-12-31", 100, "2026-02-20"), row("2025-01-01", "2025-09-30", 70, "2025-11-01"),
               row("2026-01-01", "2026-09-30", 80, "2026-11-01")]
        f = {"us-gaap": {"NetCashProvidedByUsedInOperatingActivities": dur(ocf)}}
        if capex_rows is not None: f["us-gaap"]["PaymentsToAcquirePropertyPlantAndEquipment"] = dur(capex_rows)
        return f

    def test_unknown_capex(self):
        f = fundamentals(self.facts(None))
        self.assertEqual(f["ocf_ttm"], 110); self.assertIsNone(f["fcf_ttm"]); self.assertIsNone(f["runway_years"])

    def test_capex_from_another_period(self):
        # ROP/STM: the capex tag stopped years earlier; neither FCF nor capex itself is current
        f = fundamentals(self.facts([row("2019-01-01", "2019-12-31", 57, "2020-02-20")]))
        self.assertIsNone(f["fcf_ttm"]); self.assertIsNone(f["capex_ttm"]); self.assertEqual(f["ocf_ttm"], 110)
        # DOW: capex TTM ends two quarters before operating cash flow's
        cap = [row("2025-01-01", "2025-12-31", 20, "2026-02-20"), row("2025-01-01", "2025-03-31", 5, "2025-05-01"),
               row("2026-01-01", "2026-03-31", 6, "2026-05-01")]
        f = fundamentals(self.facts(cap))
        self.assertIsNone(f["capex_ttm"]); self.assertIsNone(f["fcf_ttm"])
        # no operating cash flow: capex is checked against revenue's twelve months
        g = {"us-gaap": {"Revenues": dur([row("2025-01-01", "2025-12-31", 500, "2026-02-20"), row("2025-01-01", "2025-09-30", 350, "2025-11-01"),
                                          row("2026-01-01", "2026-09-30", 400, "2026-11-01")]),
                         "PaymentsToAcquirePropertyPlantAndEquipment": dur([row("2022-01-01", "2022-12-31", 57, "2023-02-20")])}}
        self.assertIsNone(fundamentals(g)["capex_ttm"])
        g["us-gaap"]["PaymentsToAcquirePropertyPlantAndEquipment"] = dur(cap[:1] + [row("2025-01-01", "2025-09-30", 15, "2025-11-01"),
                                                                                    row("2026-01-01", "2026-09-30", 25, "2026-11-01")])
        self.assertEqual(fundamentals(g)["capex_ttm"], 30)

    def test_aligned_and_explicit_zero(self):
        cap = [row("2025-01-01", "2025-12-31", 20, "2026-02-20"), row("2025-01-01", "2025-09-30", 15, "2025-11-01"),
               row("2026-01-01", "2026-09-30", 25, "2026-11-01")]
        self.assertEqual(fundamentals(self.facts(cap))["fcf_ttm"], 110 - 30)
        self.assertEqual(fundamentals(self.facts([dict(r, val=0) for r in cap]))["fcf_ttm"], 110)

    def test_history_point(self):
        c = Company(debt=0, capex=False)
        p = H.point(c.f, [dict(date="2025-09-30", close=10.0)], "2025-09-30", as_of=H.reported_by(c.f, "2025-09-30"))
        self.assertIsNone(p["fcf_ttm"]); self.assertNotIn("fcf_yield", p)
        c = Company(debt=0)
        p = H.point(c.f, [dict(date="2025-09-30", close=10.0)], "2025-09-30", as_of=H.reported_by(c.f, "2025-09-30"))
        self.assertEqual(p["fcf_ttm"], 10e6 - 4e6); self.assertAlmostEqual(p["fcf_yield"], 6e6 / 100e6)

class TestNoLookAhead(unittest.TestCase):
    """Finding 5: history points used restatements filed years later."""
    def test_restated_annual_not_used_for_past_point(self):
        f = {"us-gaap": {"Revenues": dur([row("2023-01-01", "2023-12-31", 100e6, "2024-02-20"), row("2023-01-01", "2023-12-31", 60e6, "2026-02-20")]),
                         "CashAndCashEquivalentsAtCarryingValue": dur([dict(end="2023-12-31", val=10e6, filed="2024-02-20")]),
                         "LongTermDebt": dur([dict(end="2023-12-31", val=0, filed="2024-02-20")]),
                         "WeightedAverageNumberOfDilutedSharesOutstanding": {"units": {"shares": [dict(start="2023-01-01", end="2023-12-31", val=10e6, filed="2024-02-20")]}}},
             "dei": {"EntityCommonStockSharesOutstanding": {"units": {"shares": [dict(end="2023-12-20", val=10e6, filed="2023-11-10")]}}}}
        self.assertEqual(H.reported_by(f, "2023-12-31"), "2024-02-20")
        p = H.point(f, [dict(date="2023-12-31", close=10.0)], "2023-12-31", as_of=H.reported_by(f, "2023-12-31"))
        self.assertEqual(p["revenue_ttm"], 100e6)
        self.assertAlmostEqual(p["ev_revenue"], 0.9)
        self.assertEqual(p["fundamentals_filed"], "2024-02-20")

    def test_recast_ytd_not_mixed_with_original_annual(self):
        rows = [row("2024-01-01", "2024-12-31", 100, "2025-03-01"), row("2024-01-01", "2024-09-30", 70, "2024-11-01"),
                row("2025-01-01", "2025-09-30", 90, "2025-11-01"), row("2025-01-01", "2025-09-30", 60, "2026-11-12")]
        self.assertIsNone(H.ttm_at(_rows({"us-gaap": {"Revenues": dur(rows)}}, ["Revenues"]), "2025-09-30"))   # 100 + 60 - 70 mixes bases
        self.assertEqual(H.ttm_at(_rows({"us-gaap": {"Revenues": dur(rows)}}, ["Revenues"], as_of="2025-11-01"), "2025-09-30"), 120)

    def test_history_as_reported_now_as_restated(self):
        c = Company(debt=0)
        c.f["us-gaap"]["Revenues"]["units"]["USD"].append(row("2025-01-01", "2025-12-31", 50e6, "2027-01-01"))   # later recast
        prices = daily("2025-01-01", "2027-01-05", 10.0)
        v = H.valuation(c.f, prices)
        q4 = next(h for h in v["history"] if h["date"] == "2025-12-31")
        self.assertEqual(q4["revenue_ttm"], 100e6)
        self.assertEqual(v["now"]["revenue_ttm"], 50e6)

class TestSharesAtBalanceSheetDate(unittest.TestCase):
    """Finding 6: a cover-page count dated after the quarter end carried shares issued after it."""
    def facts(self, csso=None):
        f = inst()
        f["us-gaap"] = {"CashAndCashEquivalentsAtCarryingValue": dur([dict(end="2025-03-31", val=10e6, filed="2025-05-10")]),
                        "LongTermDebt": dur([dict(end="2025-03-31", val=0, filed="2025-05-10")]),
                        "Revenues": dur([row("2025-01-01", "2025-03-31", 5e6, "2025-05-10")]),
                        "WeightedAverageNumberOfDilutedSharesOutstanding": {"units": {"shares": [dict(start="2025-01-01", end="2025-03-31", val=10e6, filed="2025-05-10")]}}}
        if csso: f["us-gaap"]["CommonStockSharesOutstanding"] = {"units": {"shares": [dict(end="2025-03-31", val=csso, filed="2025-05-10")]}}
        f["dei"] = {"EntityCommonStockSharesOutstanding": {"units": {"shares": [dict(end="2025-02-20", val=10e6, filed="2025-03-01"),
                                                                                dict(end="2025-05-05", val=20e6, filed="2025-05-10")]}}}
        return f

    def check(self, f):
        p = H.point(f, [dict(date="2025-03-31", close=5.0)], "2025-03-31", as_of=H.reported_by(f, "2025-03-31"))
        self.assertEqual(p["shares"], 10e6); self.assertEqual(p["market_cap"], 50e6); self.assertEqual(p["ev"], 40e6)

    def test_balance_sheet_count(self): self.check(self.facts(csso=10e6))
    def test_cover_count_before_the_date(self): self.check(self.facts())
    def test_implausible_balance_sheet_count(self): self.check(self.facts(csso=10e9))

    def test_now_uses_latest_cover_count(self):
        f = self.facts(csso=10e6)
        v = H.valuation(f, daily("2025-01-01", "2025-06-01", 5.0))
        self.assertEqual(v["now"]["shares"], 20e6)

class TestMainSurvivesMissingFacts(unittest.TestCase):
    """Finding 7: an empty (HTTP 404) or failed company-facts fetch aborted the run and lost every result."""
    def test_run(self):
        good = Company(debt=0).f
        class Prov:
            name = "fake"
            def history(self, t, start): return daily("2025-01-01", "2026-03-10", 10.0)
        def fetch(url):
            if "CIK0000000002" in url: return b""                       # 404
            if "CIK0000000003" in url: raise RuntimeError("failed")      # retries exhausted
            if "CIK0000000004" in url: return b"<html>"                  # unreadable
            return json.dumps({"facts": good}).encode()
        with tempfile.TemporaryDirectory() as d:
            cos = [dict(cik=f"000000000{i}", tickers=[t]) for i, t in enumerate(["AAA", "BBB", "CCC", "DDD", "EEE"], 1)]
            dump({"companies": cos}, os.path.join(d, "discovered.json"))
            full, real = {}, H.licensing.write_json
            def keep(path, obj, **kw):   # the full records, before the public copy withholds price-derived values
                full.update(json.loads(json.dumps(obj))); return real(path, obj, **kw)
            with mock.patch.object(H.config, "data_dir", return_value=d), mock.patch.object(H.market_data, "get", return_value=Prov()), \
                 mock.patch.object(H, "fetch", side_effect=fetch), mock.patch.object(H.licensing, "write_json", side_effect=keep):
                H.main(["--sector", "x"])
            out = load(os.path.join(d, "valuation.json"))
        self.assertEqual(sorted(out), ["AAA", "BBB", "EEE"])            # BBB: price and liquidity only
        self.assertEqual(sorted(full), ["AAA", "BBB", "EEE"])
        self.assertEqual(full["AAA"]["now"]["market_cap"], 100e6)
        self.assertIsNone(full["BBB"]["now"].get("market_cap"))
        self.assertIsNone(out["AAA"]["now"]["market_cap"])               # a market cap from a price is not in the public copy

    def test_results_kept_when_run_stops(self):
        good = Company(debt=0).f
        class Prov:
            name = "fake"
            def history(self, t, start):
                if t == "BBB": raise KeyboardInterrupt
                return daily("2025-01-01", "2026-03-10", 10.0)
        with tempfile.TemporaryDirectory() as d:
            dump({"companies": [dict(cik="0000000001", tickers=["AAA"]), dict(cik="0000000002", tickers=["BBB"])]}, os.path.join(d, "discovered.json"))
            with mock.patch.object(H.config, "data_dir", return_value=d), mock.patch.object(H.market_data, "get", return_value=Prov()), \
                 mock.patch.object(H, "fetch", return_value=json.dumps({"facts": good}).encode()):
                with self.assertRaises(KeyboardInterrupt): H.main(["--sector", "x"])
            self.assertEqual(list(load(os.path.join(d, "valuation.json"))), ["AAA"])

class TestProviderSplits(unittest.TestCase):
    def test_tiingo_and_csv_split_factor(self):
        from engine.ingestion import market_data as MD
        p = MD.TiingoProvider(token="x")
        with mock.patch.object(p, "_get", return_value=[dict(date="2026-01-02T00:00:00.000Z", close=10, volume=5, splitFactor=1.0),
                                                        dict(date="2026-01-05T00:00:00.000Z", close=2, volume=5, splitFactor=5.0)]):
            h = p.history("abc", "2026-01-01")
        self.assertNotIn("split", h[0]); self.assertEqual(h[1]["split"], 5.0)
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "prices"))
            with open(os.path.join(d, "prices", "ABC.csv"), "w") as fh:
                fh.write("date,close,volume,split\n2026-01-02,10,5,\n2026-01-05,2,5,5\n")
            h = MD.CSVProvider(path=os.path.join(d, "quotes.csv")).history("ABC", "2026-01-01")
        self.assertNotIn("split", h[0]); self.assertEqual(h[1]["split"], 5.0)

if __name__ == "__main__":
    unittest.main()
