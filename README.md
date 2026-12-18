# AGRI MARKET INTELLIGENCE
### Fairer Prices. Smarter Routes. Stronger Punjab.

**INNOVATORS** — Takshit Kumar

A hackathon-ready Agritech prototype that answers one question: **Where should I sell today to keep the most money?**

> **Price ≠ Profit.** The recommendation ranks markets by expected net return after commission, transport and handling—not simply by headline price.

## Features
- Farmer-friendly crop, quantity and location flow
- Backend-calculated market ranking
- Net-profit breakdown and explainable recommendation
- Confidence score based on prototype freshness/demand/transport assumptions
- Market comparison and details
- 7-day sample trend + rule-based forecast
- Farmer dashboard
- Admin market update console
- Demo Mode scenario: Ludhiana + Paddy + 100 quintals
- English-first UI with translation-ready structure
- Responsive React UI
- No paid APIs or API keys required

## Stack
**Frontend:** React + TypeScript + Vite + Tailwind CSS + React Router + Lucide + Recharts  
**Backend:** Python + FastAPI + Pydantic + Uvicorn  
**Database:** in-memory prototype dataset; service/data boundaries make SQLite/PostgreSQL migration straightforward.

## Architecture
`React UI → api.ts → FastAPI → validation → profit_engine → sample market data → JSON response`

Core calculation:
`revenue = expected_price × quantity`
`commission = revenue × commission_rate`
`transport = transport_cost_per_quintal × quantity`
`handling = handling_cost_per_quintal × quantity`
`net_profit = revenue − commission − transport − handling`

Markets are ranked by `net_profit / quantity`.

## Folder structure
```text
agri-market-intelligence/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── data/sample_data.py
│   │   ├── schemas/models.py
│   │   ├── services/profit_engine.py
│   │   └── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/api.ts
│   │   ├── types/
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Installation
### Backend (Windows/macOS/Linux)
```bash
cd backend
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Backend: `http://127.0.0.1:8000`  
Swagger API docs: `http://127.0.0.1:8000/docs`

### Frontend
Open a second terminal:
```bash
cd frontend
npm install
npm run dev
```
Open the Vite URL shown in the terminal (normally `http://localhost:5173`).

## Demo credentials
Prototype admin label: **admin / agri2026**. This is a presentation-only credential; the demo does not implement production authentication.

## API endpoints
- `GET /api/health`
- `GET /api/markets?crop=paddy&location=ludhiana`
- `POST /api/recommend`
- `GET /api/forecast?crop=paddy&market=Jalandhar`
- `GET /api/route-cost?from=Ludhiana&to=Jalandhar&quantity=100`
- `POST /api/voice-query`
- `POST /api/alerts`
- `GET /api/admin/markets`
- `PATCH /api/admin/markets/{market_id}`

### Recommendation request
```json
{
  "crop":"paddy",
  "quantity":100,
  "unit":"quintal",
  "location":"ludhiana"
}
```

## Hackathon demo flow
1. Open Home.
2. Click **Find Best Market**.
3. Choose **Paddy**.
4. Enter **100 quintals**.
5. Select **Ludhiana**.
6. Click **Find Best Market**.
7. Show the ranked recommendation and explain why net profit beats headline price.
8. Open Markets and Market Details.
9. Show 7-day sample price trend.
10. Open Forecast and show rising direction.
11. Open Admin and update a sample price.

## Data transparency
Every market screen should be understood as prototype data. The included values are realistic-looking sample values and **are not live official mandi prices**. The footer and market pages explicitly say: **Prototype data • Not live market prices**.

## Simulated/mock components
- Market prices and demand are sample data.
- Distances and ETA are predefined.
- Price forecast is a simple rule-based simulation, not a production ML model.
- Confidence is a prototype heuristic.
- Voice query is text-to-intent parsing; no speech provider is used.
- Alerts return a simulated success response; no SMS/WhatsApp is sent.
- Admin authentication is presentation-only.

## Future roadmap
Replace the data adapter with Agmarknet/eNAM ingestion; add real routing; weather and arrivals; Punjabi/Hindi speech recognition; trained forecasting; SMS/WhatsApp; FPO transport pooling; buyer matching; PostgreSQL; Redis; real authentication; cloud deployment.

## Limitations
This is a hackathon prototype. Sample values must not be used for trading decisions. Production use would require verified market feeds, route costs, commission rules, calibration, authentication, monitoring and data-quality controls.
