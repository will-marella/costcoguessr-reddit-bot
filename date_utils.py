from datetime import datetime
import pytz


def get_est_date():
    """Get current date in EST timezone (YYYY-MM-DD format)"""
    est = pytz.timezone('America/New_York')
    now_est = datetime.now(est)
    return now_est.strftime('%Y-%m-%d')


def get_formatted_date():
    """Get formatted date for post title (Monday, February 10, 2025)"""
    est = pytz.timezone('America/New_York')
    now_est = datetime.now(est)
    return now_est.strftime('%A, %B %d, %Y')
