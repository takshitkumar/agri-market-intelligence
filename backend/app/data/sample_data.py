from datetime import datetime, timezone

MARKETS = [
 {"market_id":"LDH","name":"Ludhiana","district":"Ludhiana","distance":0,"eta":"0 min","demand":"Medium","transport_cost":70,"commission_rate":0.0093,"handling_cost":30},
 {"market_id":"KHA","name":"Khanna","district":"Ludhiana","distance":45,"eta":"1 hr 15 min","demand":"Medium-High","transport_cost":100,"commission_rate":0.0068,"handling_cost":30},
 {"market_id":"JAL","name":"Jalandhar","district":"Jalandhar","distance":70,"eta":"2 hr","demand":"High","transport_cost":120,"commission_rate":0.0176,"handling_cost":30},
 {"market_id":"AMR","name":"Amritsar","district":"Amritsar","distance":140,"eta":"3 hr 30 min","demand":"High","transport_cost":210,"commission_rate":0.021,"handling_cost":35},
 {"market_id":"PAT","name":"Patiala","district":"Patiala","distance":110,"eta":"2 hr 40 min","demand":"Medium-High","transport_cost":185,"commission_rate":0.023,"handling_cost":35},
 {"market_id":"BTH","name":"Bathinda","district":"Bathinda","distance":165,"eta":"3 hr 45 min","demand":"Medium","transport_cost":235,"commission_rate":0.024,"handling_cost":35},
 {"market_id":"MOG","name":"Moga","district":"Moga","distance":95,"eta":"2 hr 15 min","demand":"High","transport_cost":175,"commission_rate":0.022,"handling_cost":30},
 {"market_id":"FAZ","name":"Fazilka","district":"Fazilka","distance":260,"eta":"5 hr 15 min","demand":"Medium-High","transport_cost":330,"commission_rate":0.023,"handling_cost":40},
]

PRICES = {
 "paddy":{"Ludhiana":2150,"Khanna":2210,"Jalandhar":2270,"Amritsar":2240,"Patiala":2190,"Bathinda":2160,"Moga":2235,"Fazilka":2205},
 "wheat":{"Ludhiana":2390,"Khanna":2425,"Jalandhar":2460,"Amritsar":2440,"Patiala":2410,"Bathinda":2385,"Moga":2430,"Fazilka":2400},
 "cotton":{"Ludhiana":7000,"Khanna":7120,"Jalandhar":7180,"Amritsar":7250,"Patiala":7050,"Bathinda":7300,"Moga":7160,"Fazilka":7350},
 "maize":{"Ludhiana":2180,"Khanna":2215,"Jalandhar":2250,"Amritsar":2230,"Patiala":2195,"Bathinda":2170,"Moga":2280,"Fazilka":2200},
 "vegetables":{"Ludhiana":1850,"Khanna":1890,"Jalandhar":1940,"Amritsar":1910,"Patiala":1875,"Bathinda":1830,"Moga":1960,"Fazilka":1925},
}
CROPS = ["paddy","wheat","cotton","maize","vegetables"]
UPDATED = "2026-09-11 08:30 IST"

def market_rows(crop: str):
    crop = crop.lower()
    base = PRICES.get(crop, PRICES["paddy"])
    return [{**m,"crop":crop,"price":base[m["name"]],"updated_at":UPDATED} for m in MARKETS]
