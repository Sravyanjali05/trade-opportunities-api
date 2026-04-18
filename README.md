# Trade Opportunities API

## Overview
FastAPI service that analyzes market sectors in India and provides trade opportunity insights.

## Features
- Sector-based analysis
- Gemini AI integration with fallback
- API key authentication
- Rate limiting
- Session tracking
- Markdown report generation

## Setup

1. Create virtual environment:
   python -m venv venv

2. Activate:
   venv\Scripts\activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run:
   python -m uvicorn main:app --reload

## API

GET /analyze/{sector}

Headers:
api-key: mysecretkey

Example:
GET /analyze/technology
