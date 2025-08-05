import snscrape.modules.twitter as sntwitter
import pandas as pd

query = "telemedicine OR health AI OR FHIR lang:en since:2024-08-01"
tweets = []

print("Scraping tweets...")
for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
    if i > 500:  # limit to 500 tweets for now
        break
    tweets.append({
        "date": tweet.date,
        "content": tweet.content,
        "username": tweet.user.username,
        "location": tweet.user.location,
        "likeCount": tweet.likeCount,
        "retweetCount": tweet.retweetCount
    })

df_twitter = pd.DataFrame(tweets)
df_twitter.to_csv("data/twitter_health_trends.csv", index=False)
print("✅ Twitter data saved.")
