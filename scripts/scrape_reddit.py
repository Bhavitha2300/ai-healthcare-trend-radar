import praw
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
import os

# Load credentials from .env
load_dotenv()

reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    username=os.getenv("REDDIT_USERNAME"),
    password=os.getenv("REDDIT_PASSWORD"),
    user_agent=os.getenv("REDDIT_USER_AGENT")
)

subreddits = ["HealthIT", "HealthTech", "medicine", "digitalhealth"]
all_posts = []

for sub in subreddits:
    print(f"Scraping {sub}")
    for post in reddit.subreddit(sub).hot(limit=100):
        all_posts.append({
            "subreddit": sub,
            "title": post.title,
            "selftext": post.selftext,
            "created_utc": datetime.utcfromtimestamp(post.created_utc),
            "score": post.score,
            "num_comments": post.num_comments,
            "url": post.url
        })

df = pd.DataFrame(all_posts)
df.to_csv("data/reddit_health_posts.csv", index=False)
print("✅ Reddit posts saved.")
