import os
import requests
import praw
from tqdm import tqdm

# Reddit API credentials
CLIENT_ID = 'xskYhNNhcksRg3_t13qrGw'
CLIENT_SECRET = 'xskYhNNhcksRg3_t13qrGw'
USER_AGENT = 'RedditMediaDownloader by /u/YOUR_USERNAME'

# Initialize Reddit
reddit = praw.Reddit(client_id=CLIENT_ID,
                     client_secret=CLIENT_SECRET,
                     user_agent=USER_AGENT)

# Search term and subreddit (can be 'all')
KEYWORD = "cat"
SUBREDDIT = "all"
LIMIT = 100  # Number of posts to search

# Save directory
SAVE_DIR = f"downloads/{KEYWORD}"
os.makedirs(SAVE_DIR, exist_ok=True)

def download_media(url, filename):
    try:
        r = requests.get(url, stream=True, timeout=10)
        if r.status_code == 200:
            with open(filename, 'wb') as f:
                for chunk in r.iter_content(1024):
                    f.write(chunk)
    except Exception as e:
        print(f"[!] Failed: {url} - {e}")

def main():
    print(f"🔍 Searching '{KEYWORD}' in r/{SUBREDDIT}...")
    count = 0
    for submission in tqdm(reddit.subreddit(SUBREDDIT).search(KEYWORD, limit=LIMIT)):
        url = submission.url
        if any(url.endswith(ext) for ext in ['.jpg', '.png', '.gif', '.mp4']):
            file_name = os.path.join(SAVE_DIR, f"{submission.id}_{os.path.basename(url)}")
            download_media(url, file_name)
            count += 1
    print(f"✅ Downloaded {count} media files to {SAVE_DIR}")

if __name__ == "__main__":
    main()
