"""Reverse valuation: what a company must earn to justify a return, instead of a price target.

  future market cap = market cap x target multiple x (1 + dilution)
  required net profit = future market cap / future P/E
  required revenue = required net profit / net margin

Illustrative arithmetic, not a forecast: it ignores dividends, debt changes and timing.
"""

def required(market_cap, multiple, pe, margin, dilution=0.0, revenue_now=None):
    fut = market_cap * multiple * (1 + dilution)
    ni = fut / pe
    rev = ni / margin
    return dict(future_market_cap=fut, net_profit=ni, revenue=rev,
                revenue_vs_now=(rev / revenue_now) if revenue_now else None)

def grid(market_cap, revenue_now=None, multiples=(2, 3, 5), pes=(15, 20), margin=0.10, dilution=0.0):
    return [dict(multiple=m, pe=p, margin=margin, dilution=dilution, **required(market_cap, m, p, margin, dilution, revenue_now))
            for m in multiples for p in pes]
