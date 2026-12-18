from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from .data.sample_data import MARKETS, PRICES, CROPS, market_rows
from .schemas.models import RecommendRequest, AlertRequest, AdminUpdate
from .services.profit_engine import rank_markets

app = FastAPI(title="AgriMarket Intelligence API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
def health(): return {"status":"ok","demo_data":True}

@app.get("/api/markets")
def markets(crop: str = Query("paddy"), location: str | None = None):
    if crop.lower() not in CROPS: raise HTTPException(400,"Unsupported crop")
    return {"prototype":True,"markets":market_rows(crop)}

@app.post("/api/recommend")
def recommend(req: RecommendRequest):
    crop=req.crop.lower()
    if crop not in CROPS: raise HTTPException(400,"Unsupported crop")
    rows=rank_markets(crop, req.quantity, market_rows(crop))
    best=rows[0]
    origin=next((r for r in rows if r["name"].lower()==req.location.lower()), rows[0])
    base=origin["net_per_quintal"]
    diff=round(best["net_per_quintal"]-base,2)
    reasons=["Highest expected net profit","Strong market demand","Transport cost considered","Price direction is simulated as rising"]
    return {"recommended_market":best["name"],"net_profit_per_quintal":best["net_per_quintal"],"total_net_profit":round(best["net_profit"],2),"confidence":best["confidence"],"reason":reasons,"comparison_to_origin":diff,"markets":rows,"calculation":best,"origin_market":origin["name"]}

@app.get("/api/forecast")
def forecast(crop: str="paddy", market: str="Jalandhar"):
    if crop not in CROPS or market not in PRICES[crop]: raise HTTPException(400,"Invalid crop or market")
    current=PRICES[crop][market]
    historical=[round(current*d) for d in [0.947,0.954,0.968,0.964,0.982,0.989,1.0]]
    forecast=[round(current*d) for d in [1.006,1.011,1.014]]
    return {"direction":"rising","confidence":82,"historical":historical,"forecast":forecast,"market":market,"crop":crop,"prototype":True}

@app.get("/api/route-cost")
def route_cost(from_: str=Query(alias="from"), to: str="Jalandhar", quantity: float=100):
    m=next((x for x in MARKETS if x["name"].lower()==to.lower()),None)
    if not m: raise HTTPException(404,"Market not found")
    return {"distance":m["distance"],"eta":m["eta"],"transport_cost":round(m["transport_cost"]*quantity,2),"per_quintal":m["transport_cost"]}

@app.post("/api/voice-query")
def voice_query(payload: dict):
    text=str(payload.get("text","")).lower()
    import re
    quantity=float(re.search(r"\d+(?:\.\d+)?", text).group()) if re.search(r"\d+(?:\.\d+)?",text) else 100
    crop="paddy" if any(x in text for x in ["paddy","धान","ਝੋਨਾ","rice"]) else "wheat" if any(x in text for x in ["wheat","गेहूं","ਕਣਕ"]) else "paddy"
    return {"intent":"market_recommendation","crop":crop,"quantity":quantity,"unit":"quintal"}

@app.post("/api/alerts")
def alerts(req: AlertRequest): return {"success":True,"simulated":True,"message":"Prototype alert queued; no real SMS/WhatsApp was sent."}

@app.get("/api/admin/markets")
def admin_markets(): return {"markets":market_rows("paddy"),"total_markets":len(MARKETS),"active_crops":len(CROPS),"recommendations_generated":128}

@app.patch("/api/admin/markets/{market_id}")
def update_market(market_id: str, req: AdminUpdate):
    market=next((m for m in MARKETS if m["market_id"]==market_id),None)
    if not market: raise HTTPException(404,"Market not found")
    for key,value in req.model_dump(exclude_none=True).items(): market[key]=value
    return {"success":True,"market":market}
