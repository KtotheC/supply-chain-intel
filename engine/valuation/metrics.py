"""Size and liquidity metrics, each kept separately with its date and source.

  public_float   dei:EntityPublicFloat from the 10-K cover: market value of shares
                 held by non-affiliates, as of the last day of the filer's second
                 fiscal quarter. Up to ~18 months old. Not market cap.
  market_cap     price x shares outstanding (dei:EntityCommonStockSharesOutstanding)
  enterprise_value  market_cap + debt - cash and short-term investments (latest balance sheet)
  adv_usd_30d    average daily dollar volume: how much can be traded without moving the price

Every metric is None when an input is missing; nothing is substituted for anything else.
"""

def _v(x): return x["val"] if isinstance(x, dict) else x
def _d(x): return x.get("end") if isinstance(x, dict) else None

def metrics(profile, quote=None):
    shares, cash, debt = _v(profile.get("shares")), _v(profile.get("cash")), _v(profile.get("debt"))
    out = dict(public_float=_v(profile.get("float")), public_float_date=_d(profile.get("float")),
               shares=shares, shares_date=_d(profile.get("shares")),
               cash=cash, debt=debt, balance_sheet_date=_d(profile.get("debt")) or _d(profile.get("cash")),
               price=None, price_date=None, market_cap=None, enterprise_value=None, adv_usd_30d=None, market_source=None)
    if quote and quote.get("price") is not None:
        out.update(price=quote["price"], price_date=quote.get("date"), adv_usd_30d=quote.get("adv_usd_30d"), market_source=quote.get("source"))
        if shares:
            out["market_cap"] = quote["price"] * shares
            if cash is not None or debt is not None:   # debt-free filers often omit the debt tags
                out["enterprise_value"] = out["market_cap"] + (debt or 0) - (cash or 0)
    return out
