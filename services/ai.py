from google import genai

client = genai.Client(api_key="GEMINI_API_KEY")

def analyze_with_ai(data, sector):
    try:
        prompt = f"""
        Analyze this market data for India.

        Give:
        - Overview
        - Key Trends
        - Trade Opportunities
        - Risks

        Sector: {sector}

        Data:
        {data}
        """

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        # ✅ FALLBACK (VERY IMPORTANT)
        return f"""
Overview:
The {sector} sector shows promising growth trends.

Key Trends:
- Increasing demand
- Digital transformation

Trade Opportunities:
- Investment opportunities
- Market expansion

Risks:
- Policy changes
- Market fluctuations

(Note: AI fallback used due to API issue)
"""