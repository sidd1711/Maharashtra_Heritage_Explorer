# Development Plan
## Maharashtra Heritage Explorer

---

## Phase 1: Planning & Architecture
- [x] Inspect project directory (`e:\Project` — confirmed empty, Python 3.12.7 available).
- [x] Create `PRD.md`, `Architecture.md`, `Database_Design.md`, `Design_System.md`, `Development_Plan.md`, `CHANGELOG.md`.
- [x] Review and obtain user approval on architecture and folder structure.

## Phase 2: Project Setup
- [x] Create Python virtual environment (`venv`) and `requirements.txt`.
- [x] Initialize Django project (`config`) and modular apps (`accounts`, `destinations`, `heritage`, `itineraries`, `tourism_map`, `reviews`, `dashboard`, `resources`).
- [x] Configure `.env.example`, `.gitignore`, `settings.py` (templates, static, media, SQLite, auth redirects).
- [x] Verify the Django development server runs cleanly on Windows.

## Phase 3: Frontend Foundation
- [x] Build `templates/base.html`, `includes/navbar.html`, `includes/footer.html`, `includes/messages.html`.
- [x] Implement `static/css/main.css` with Design System tokens (`Playfair Display`, `Inter`, palette).
- [x] Build responsive homepage layout and interactive hover-carousel destination card component.

## Phase 4: Destination Management & Heritage Hub
- [x] Implement models & migrations for `destinations` (`Region`, `District`, `DestinationCategory`, `Destination`, `DestinationImage`, `Favorite`) and `heritage` (`HeritageArticle`).
- [x] Build destination listing (search, region/category filters, pagination) and tabbed destination detail pages (with Bootstrap 5 photo carousel).
- [x] Build Culture & Heritage Hub article list and detail views.
- [x] Populate 30 authentic Wikipedia-sourced Maharashtra destinations across 9 categories, 13 districts & 5 regions, with 196 real Wikimedia Commons gallery photos, timings, and entry fees.

## Phase 5: Interactive Features
- [x] Integrate Leaflet.js + OpenStreetMap in `tourism_map` (markers, popups, map/list toggle, geolocation, CARTO fallback).
- [x] Build `itineraries` Smart Itinerary Planner (multi-stop selection, day-wise organization, reordering, approximate Haversine distance calculation, `?add=` preloading, authenticated save/edit/delete).
- [x] Implement `Favorite` toggle and `resources` Visitor Information & Resources pages.

## Phase 6: User & Admin Modules
- [x] Implement `accounts` registration, login, logout, and `UserProfile` (`My Favorites`, `My Itineraries`, `My Reviews`).
- [x] Implement `reviews` submission, star ratings, ownership checks, and moderation workflow.
- [x] Build `dashboard` (staff-only KPIs, Chart.js analytics, full CRUD for all models, review moderation).

## Phase 7: Testing & Refinement
- [x] Write unit, integration, and security tests across apps (`accounts`, `config`, `destinations`, `itineraries`, `reviews`, `dashboard`, `tourism_map`).
- [x] Run `python manage.py test -v 2` (18/18 tests passing) and `python manage.py check` (0 issues).
- [x] Implement production security hardening (CSP, HSTS, login rate limiting, upload validation, open-redirect guard, custom `403`/`404`/`500` templates).
- [x] Deploy to Vercel with Glassmorphism UI, Dark Mode, Google Maps links, Fullscreen Lightbox, Curated Circuits, and Live Weather/Sunrise-Sunset badges.
- [x] Verify all 16 public and authenticated/staff routes return `200 OK` and all media assets exist.

## Phase 8: Competition & GitHub Preparation
- [x] Finalize `README.md` with full software stack, Windows setup instructions, demo credentials, and feature overview.
- [x] Create `Prompts.md` documenting all major prompts and changes.
- [x] Update `CHANGELOG.md`, initialize Git on `main`, and push to GitHub.
