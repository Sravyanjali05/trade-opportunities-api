import requests

def get_market_data(sector):
    try:
        url = f"https://newsapi.org/v2/everything?q={sector}&apiKey=YOUR_NEWS_API_KEY"
        response = requests.get(url)
        data = response.json()

        articles = data.get("articles", [])[:5]

        news = ""
        for article in articles:
            news += f"- {article['title']}\n"

        return news if news else "No data found"

    except:
        return "Error fetching data"