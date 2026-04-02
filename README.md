# DJ Playlist Analysis

## Overview
This project aims to bridge the gap between local DJ libraries (such as Rekordbox) and streaming platforms data. It extracts, processes, and analyzes track metadata to generate insights into playlist structures, audio features, and artist patterns.

## Current Progress
The infrastructure is currently being set up. The core functionalities implemented so far include:
* **Spotify Web API Integration (`0_connection_API.py`):** Established secure authentication and connection with external music APIs (Spotipy/Redis for cache management).
* **Local Metadata Extraction (`1_get_playlist_local.py`):** Implemented local audio file parsing using `mutagen` to extract embedded metadata (ID3 tags) from local tracks, enabling the analysis of offline DJ libraries.

## Tech Stack
* **Language:** Python 3.x
* **Key Libraries:**
  * `mutagen`: Local audio metadata extraction.
  * `spotipy`: Spotify Web API integration.
  * `python-dotenv`: Environment variable management for API credentials.
  * `redis`: Caching and session management.
* **Version Control:** Git & GitHub.

## Setup & Installation

### 1. Environment Setup
##Execute these commands in your terminal. 

#Clone the repository:
``` bash
git clone https://github.com/pls0/djing-playlist.git
cd djing-playlist
```

#Create and activate Virtual Enviroment:

on Windows:
``` powershell
python -m venv venv
.\venv\scripts\activate.ps1
```

on Linux/Mac:
``` bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
Execute this command in your terminal.
``` bash
pip install -r requirements.txt
```

