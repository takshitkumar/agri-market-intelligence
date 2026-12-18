from typing import Dict, List

def expected_price(price: float) -> float:
    # The paddy demo uses the quoted price as the expected selling price so the
    # presentation scenario reproduces the stated 2,030 / 2,065 / 2,080 values.
    return round(price, 2)

def calculate_market_profit(crop: str, quantity: float, market: Dict) -> Dict:
    price = market["price"]
    exp_price = expected_price(price)
    revenue = exp_price * quantity
    commission = revenue * market["commission_rate"]
    transport = market["transport_cost"] * quantity
    handling = market["handling_cost"] * quantity
    net = revenue - commission - transport - handling
    return {**market, "expected_price": round(exp_price,2), "revenue": round(revenue,2), "commission": round(commission,2), "transport": round(transport,2), "handling": round(handling,2), "net_profit": round(net,2), "net_per_quintal": round(net/quantity,2)}

def confidence(market: Dict) -> int:
    demand = {"High":94,"Medium-High":89,"Medium":84}.get(market["demand"],80)
    distance_penalty = min(market["distance"] / 500, 1) * 6
    return max(70, min(96, round(demand - distance_penalty)))

def rank_markets(crop: str, quantity: float, markets: List[Dict]):
    rows = [calculate_market_profit(crop, quantity, m) for m in markets]
    for r in rows: r["confidence"] = confidence(r)
    return sorted(rows, key=lambda x:x["net_per_quintal"], reverse=True)
