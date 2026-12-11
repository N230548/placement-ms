# PlaceTrack — Placement Management System Frontend

A responsive multi-page frontend concept for a campus Placement Management System, using the agreed reversed palette:
- Cement grey `#C4C4C1` — page background
- Blush pink `#F7E9EA` — cards and surfaces
- Charcoal `#343638` — navigation and typography
- Dusty rose `#D9AEB3` — accents

## Pages
- `index.html` — landing page
- `login.html` — login form UI
- `register.html` — account registration UI
- `dashboard.html` — sample student dashboard

## Run locally
Open `index.html` in a browser. No build tools are required.

## Important
This is currently a **frontend-only prototype**. The login and registration forms show demo messages; the dashboard uses sample display data. They are not connected to MySQL yet. The next development step is to create a Flask backend, connect it to the existing `placementmanagementsystem` database, and replace the demo actions with real API routes. Never store plain-text passwords; use a password-hashing method such as Werkzeug's password hashing utilities on the backend.
