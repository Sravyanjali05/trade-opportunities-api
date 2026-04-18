from fastapi import FastAPI, Header, HTTPException
from services.data import get_market_data
from services.ai import analyze_with_ai
from services.report import generate_report
from utils.auth import verify_api_key
from utils.rate_limit import rate_limit
from utils.session import track_session

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/analyze/{sector}")
def analyze(sector: str, api_key: str = Header(...)):

    verify_api_key(api_key)
    rate_limit(api_key)

    if not sector.isalpha():
        raise HTTPException(status_code=400, detail="Invalid sector")

    data = get_market_data(sector)
    analysis = analyze_with_ai(data, sector)
    report = generate_report(sector, analysis)

    return {"report": report}