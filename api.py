import requests
import json
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path= "./.env")

API_KEY = os.getenv("API_KEY")
HANDLE_NAME = os.getenv("HANDLE_NAME")

def get_Playlist_id(API_KEY, HANDLE_NAME):
    try:
        # STEP 1: Convert handle → channelId (YouTube API does NOT support forHandle)
        search_url = (
            f"https://www.googleapis.com/youtube/v3/search"
            f"?part=snippet&type=channel&q=@{HANDLE_NAME}&key={API_KEY}"
        )
        response = requests.get(search_url)
        response.raise_for_status()
        data = response.json()

        if "items" not in data or len(data["items"]) == 0:
            raise ValueError("No channel found for this handle")

        channel_id = data["items"][0]["snippet"]["channelId"]

        # STEP 2: Get uploads playlist ID using channelId
        channel_url = (
            f"https://youtube.googleapis.com/youtube/v3/channels"
            f"?part=contentDetails&id={channel_id}&key={API_KEY}"
        )
        response = requests.get(channel_url)
        response.raise_for_status()
        channel_data = response.json()

        Playlistid = channel_data["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        return Playlistid

    except requests.exceptions.RequestException as e:
        raise e


if __name__ == "__main__":
    print("Got executed")
    print(get_Playlist_id(API_KEY, HANDLE_NAME))  
    get_Playlist_id(API_KEY,HANDLE_NAME)
else:
    print("Could be executed check for potential error. Nb -> Script wasna't executed")


