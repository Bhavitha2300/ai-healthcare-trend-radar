from pytrends.request import TrendReq
import pandas as pd

# Initialize pytrends
pytrends = TrendReq(hl='en-US', tz=360)

# Define your keywords
keywords = ["Telemedicine", "AI diagnostics", "Electronic health records", "Remote patient monitoring"]

# Build payload
pytrends.build_payload(keywords, cat=0, timeframe='today 12-m', geo='', gprop='')

# Fetch interest over time
trend_data = pytrends.interest_over_time()

# Drop partial row
trend_data = trend_data[~trend_data["isPartial"]]

# Save to CSV
trend_data.to_csv("data/google_trends_health.csv")
print("✅ Google Trends data saved.")
