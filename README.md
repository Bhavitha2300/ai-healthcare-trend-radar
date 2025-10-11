🩺 AI Healthcare Trend Radar

Real-time trend tracking in digital health using NLP, sentiment analysis, and data from Google Trends, Reddit, and Twitter.

⚡ Overview

AI Healthcare Trend Radar identifies and analyzes emerging healthcare topics like
Telemedicine, AI Diagnostics, Electronic Health Records, and Remote Patient Monitoring.

It scrapes real-world search and social data, applies NLP-based sentiment analysis, and outputs insights that reveal how healthcare technologies evolve in public interest.

🧠 Tech Stack
Category	Tools / Libraries
Data Sources	Google Trends · Reddit API (PRAW) · Twitter/X (snscrape)
Languages	Python
Data Processing	pandas · NumPy
NLP / Sentiment	NLTK · TextBlob
Automation & Config	dotenv
Visualization -	matplotlib / seaborn

📁 Project Structure
ai-healthcare-trend-radar/
├── data/                # Sample datasets (Google Trends, Reddit, Twitter)
├── scripts/             # Data scraping scripts
├── notebooks/           # NLP + sentiment analysis pipeline
├── requirements.txt     # Dependencies
└── README.md

🚀 Quick Start
git clone https://github.com/Bhavitha2300/ai-healthcare-trend-radar.git
cd ai-healthcare-trend-radar
pip install -r requirements.txt

📊 Key Outputs

google_trends_health.csv → Interest over time in health tech terms

reddit_health_posts.csv → Discussions from healthcare subreddits

twitter_health_trends.csv → Tweets about health AI and FHIR

🔮 Future Enhancements

 Streamlit dashboard for live monitoring

 LLM-based topic summarization

 Trend forecasting using Prophet

👩‍💻 Author

Bhavitha2300
💡 Data Science & AI Enthusiast — passionate about NLP and digital health analytics.
