import os
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials as scc
from spotipy.oauth2 import SpotifyOAuth as spa

#carregar variáveis do .env
load_dotenv()

#credenciais
client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")
redirect_uri = os.getenv("REDIRECT_URI")

#autenticação
auth_manager = scc(client_id=client_id, client_secret=client_secret)
sp = spotipy.Spotify(auth_manager=auth_manager)

#results = sp.search(q='Jeff Mills')
#print(f'track name: {results}')

#test000
results = sp.search(q='artist:Jeff Mills', limit=10, type='track')
for track in results['tracks']['items']:
    print(f'Track Name: {track["name"]} \n ID: {track["id"]}\n Artist: {track["artists"][0]["name"]}\n')
