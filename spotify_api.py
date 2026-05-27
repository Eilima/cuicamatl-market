import requests
from auth import get_token, fetch_token

def get_chart(alias="regional-global-daily", date="latest"):
    token = get_token()
    
    url = f"https://charts-spotify-com-service.spotify.com/auth/v0/charts/{alias}/{date}"
    
    response = requests.get(url, headers={
        "Authorization": f"Bearer {token}",
        "app-platform": "Browser",
        "spotify-app-version": "0.0.0.production"
    })
    
    if response.status_code == 401:
        token = fetch_token()
        response = requests.get(url, headers={
            "Authorization": f"Bearer {token}",
            "app-platform": "Browser",
            "spotify-app-version": "0.0.0.production"
        })
    
    return response.json()