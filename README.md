# CostcoGuessr Reddit Bot

Automated bot that posts daily CostcoGuessr challenges to [r/costcoguessr](https://reddit.com/r/costcoguessr) at midnight EST.

## Features

- Posts daily challenge threads automatically at 12:01 AM EST
- Handles EST timezone correctly (America/New_York)
- Links to https://costcoguessr.com/
- Runs continuously on Railway

## Setup

### 1. Create Reddit App

1. Go to https://www.reddit.com/prefs/apps
2. Click "create another app..."
3. Fill out:
   - **Name:** CostcoGuessrBot
   - **App type:** script
   - **Description:** Automated daily challenge posts
   - **About URL:** https://costcoguessr.com/
   - **Redirect URI:** http://localhost:8080
4. Copy the **Client ID** and **Client Secret**

### 2. Create Bot Account

1. Create a new Reddit account (e.g., u/CostcoGuessrBot)
2. Make it a moderator of r/costcoguessr (optional, for sticky posts)

### 3. Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your credentials

# Run the bot
python bot.py
```

### 4. Deploy to Railway

1. Push code to GitHub
2. Create new Railway project
3. Connect GitHub repo
4. Set environment variables in Railway:
   - `REDDIT_CLIENT_ID`
   - `REDDIT_CLIENT_SECRET`
   - `REDDIT_USERNAME`
   - `REDDIT_PASSWORD`
   - `SUBREDDIT` (default: `costcoguessr`)
   - `GAME_URL` (default: `https://costcoguessr.com/`)
5. Deploy!

## Configuration

- **Post time:** 12:01 AM EST daily (configured in `config.py`)
- **Subreddit:** r/costcoguessr
- **Game URL:** https://costcoguessr.com/

## Project Structure

```
costcoguessr-reddit-bot/
├── bot.py           # Main bot logic with scheduling
├── config.py        # Configuration and credentials
├── date_utils.py    # EST timezone handling
├── requirements.txt # Python dependencies
├── Dockerfile       # Railway deployment
├── .env.example     # Environment variable template
└── README.md        # This file
```

## How It Works

1. Bot runs continuously on Railway
2. Uses `schedule` library to check every minute
3. At 12:01 AM EST, creates a new post on r/costcoguessr
4. Post includes:
   - Formatted title with current date
   - Game instructions
   - Link to play
   - Bot footer

## Daily Post Format

**Title:**
```
Daily CostcoGuessr Challenge - Tuesday, February 11, 2025
```

**Body:**
```markdown
🎯 Today's CostcoGuessr Executive Challenge is live!

**How to play:**
- 10 rounds of binary choices
- Pick which Costco product is more expensive
- New challenge daily at midnight EST

Play now: https://costcoguessr.com/

Share your score using the in-game share button! 🟨
```

## Troubleshooting

### Bot not posting
- Check Railway logs for errors
- Verify environment variables are set correctly
- Ensure Reddit account has posting permissions

### Time zone issues
- Bot uses EST (America/New_York) timezone
- Posts at 12:01 AM EST regardless of server timezone

### Authentication errors
- Double-check Reddit API credentials
- Verify bot account password hasn't changed
- Regenerate client secret if needed

## Future Enhancements

- [ ] Comment with daily stats
- [ ] Weekly recap posts
- [ ] Auto-flair posts
- [ ] Sticky posts (if mod)
- [ ] Integration with game API for additional details

## License

MIT

## Links

- Main game: https://costcoguessr.com/
- Subreddit: https://reddit.com/r/costcoguessr
- Report issues: https://github.com/will-marella/costcoguessr-reddit-bot/issues
