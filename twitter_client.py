import tweepy
import os
from dotenv import load_dotenv
import logging

load_dotenv()

def post_tweet(text: str):
    try:
        client = tweepy.Client(
            consumer_key=os.getenv("API_KEY"),
            consumer_secret=os.getenv("API_SECRET"),
            access_token=os.getenv("ACCESS_TOKEN"),
            access_token_secret=os.getenv("ACCESS_SECRET"),
            wait_on_rate_limit=True  # Auto-handles rate limits
        )
        response = client.create_tweet(text=text)
        logging.info(f"Tweet posted! ID: {response.data['id']}")
        return True
    except Exception as e:
        logging.error(f"Twitter error: {str(e)}")
        raise
