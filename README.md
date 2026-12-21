# ShowSwipe

A Tinder-style TV discovery app where your Binge Circle swipes together and surfaces shared matches.

A local prototype. The backend checks circle membership when recording a vote, but the app does not authenticate voters. Use test accounts and keep the services local.

## Prerequisites
- Node 20
- Python 3.11
- Docker + Docker Compose

## Quick start
```bash
git clone https://github.com/Hamim-Susmit/SHOWSWIPE.git
cd SHOWSWIPE
cp .env.example .env
# Add your TMDB_API_KEY to .env
docker compose up
# Frontend: http://localhost:5173
# Backend:  http://localhost:8000
# API docs: http://localhost:8000/docs
```

## Architecture overview
ShowSwipe uses a React + Vite frontend with Zustand state, and a FastAPI backend with async SQLAlchemy, Redis caching, and WebSocket events.

## Backend tests

From `backend/`, run `python -m pip install -r requirements.txt pytest` and `python -m pytest -q tests` with Python 3.11. The tests cover voting and match updates.

## TMDB API key
Register for a TMDB API key at: https://www.themoviedb.org/settings/api

## Feature roadmap
- Replace soundtrack seed data with MusicBrainz integration
- Add invite links and lightweight auth
- Improve recommendation ranking with collaborative filtering
- Add actor drill-down and show detail deep links
- Add production deployment manifests
