import requests
from requests_oauthlib import OAuth1

# Replace these with your app's API key and secret from your Twitter developer portal
API_KEY = '<Enter your api key>'
API_SECRET_KEY = '<enter your secret >'

# Use your Access Token and Access Token Secret here
ACCESS_TOKEN = '<Enter your access token>'
ACCESS_TOKEN_SECRET = '<enter your ACCESS_TOKEN_SECRET> '

# Message to post
post_message = "Test post only, please ignore this, I am a developer trying to learn x automation by doing it"

# Community link(s) where you want to post
community_links = [
    "https://x.com/i/communities/1945373257416273952",
    "https://x.com/i/communities/1502929685792976898",
]

def extract_community_id(link):
    parts = link.rstrip('/').split('/')
    return parts[-1] if parts[-2] == 'communities' else None

# Create OAuth1 user authentication
auth = OAuth1(API_KEY, API_SECRET_KEY, ACCESS_TOKEN, ACCESS_TOKEN_SECRET)

for link in community_links:
    community_id = extract_community_id(link)
    if not community_id:
        print(f"Invalid community link: {link}")
        continue

    payload = {
        "text": post_message,
        "community_id": community_id
    }

    response = requests.post(
        "https://api.twitter.com/2/tweets",
        auth=auth,
        json=payload
    )

    if response.ok:
        print(f"Successfully posted to community {community_id}:\n{response.json()}")
    else:
        print(f"Failed to post to {community_id} - Status: {response.status_code}\n{response.text}")
