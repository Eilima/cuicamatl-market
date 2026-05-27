import os
from dotenv import load_dotenv
import requests
import base64

load_dotenv()

client_id = os.getenv("SPOTIFY_CLIENT_ID")
client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
_token = None

def fetchToken():
        global _token
        credentials = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()

        response = requests.post(
                "https://accounts.spotify.com/api/token",
                headers={"Authorization": f"Basic {credentials}"},
                data={"grant_type": "client_credentials"}
        )
        _token = response.json()["access_token"]
        return _token

def getToken():
        if not _token:
                fetchToken()
        return _token
