import logging
from datetime import datetime
from ollama_client import generate_tweet  
from utils import is_valid_tweet         
from twitter_client import post_tweet    

# Setup logging
logging.basicConfig(
    filename='twitter.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    for attempt in range(3):
        try:
            tweet = generate_tweet()
            print(f"Generated: {tweet}")  # Debug print
            if is_valid_tweet(tweet):
                post_tweet(tweet)
                logging.info(f"Tweet posted: {tweet}")
                print(f"✅ Tweet posted at {datetime.now()}")
                return
            else:
                logging.warning(f"Invalid tweet (attempt {attempt+1}): {tweet}")
        except Exception as e:
            logging.error(f"Error (attempt {attempt+1}): {str(e)}")
            print(f"❌ Error: {e}")
    
    logging.error("Failed after 3 attempts")
    print("❌ Failed after retries")

if __name__ == "__main__":
    main()
