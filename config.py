import os
from dotenv import load_dotenv

load_dotenv()

# Reddit API credentials
REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
REDDIT_USERNAME = os.getenv('REDDIT_USERNAME')
REDDIT_PASSWORD = os.getenv('REDDIT_PASSWORD')
REDDIT_USER_AGENT = 'CostcoGuessrBot/1.0'

# Subreddit
SUBREDDIT = os.getenv('SUBREDDIT', 'costcoguessr')

# Game URL
GAME_URL = os.getenv('GAME_URL', 'https://costcoguessr.com/')

# Post schedule (EST)
POST_TIME = '00:01'  # 12:01 AM EST
