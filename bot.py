import praw
import schedule
import time
from config import *
from date_utils import get_est_date, get_formatted_date


def create_daily_post():
    """Create daily CostcoGuessr challenge post"""
    reddit = praw.Reddit(
        client_id=REDDIT_CLIENT_ID,
        client_secret=REDDIT_CLIENT_SECRET,
        username=REDDIT_USERNAME,
        password=REDDIT_PASSWORD,
        user_agent=REDDIT_USER_AGENT
    )

    subreddit = reddit.subreddit(SUBREDDIT)

    title = f"Daily CostcoGuessr Challenge - {get_formatted_date()}"

    body = f"""🎯 Today's CostcoGuessr Executive Challenge is live!

**How to play:**
- 10 rounds of binary choices
- Pick which Costco product is more expensive
- New challenge daily at midnight EST

Play now: {GAME_URL}

Share your score using the in-game share button! 🟨

---
*I'm a bot. [Report issues](https://github.com/will-marella/costcoguessr-reddit-bot/issues)*"""

    try:
        submission = subreddit.submit(title, selftext=body)
        print(f"✅ Posted daily challenge: {title}")
        print(f"   URL: {submission.url}")

        # Optional: Distinguish as mod post if bot is a mod
        # submission.mod.distinguish(sticky=True)

    except Exception as e:
        print(f"❌ Failed to post: {e}")


def main():
    print("🤖 CostcoGuessr Reddit Bot starting...")
    print(f"   Posting to r/{SUBREDDIT} at {POST_TIME} EST daily")

    # Schedule daily post
    schedule.every().day.at(POST_TIME).do(create_daily_post)

    # Run immediately on startup (for testing)
    # Uncomment to test immediately:
    # create_daily_post()

    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute


if __name__ == "__main__":
    main()
