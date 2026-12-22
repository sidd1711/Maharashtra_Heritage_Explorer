# Development Plan
## Maharashtra Heritage Explorer

---

## Phase 1: Planning & Architecture (Current)
- [x] Inspect project directory (`e:\Project` — confirmed empty, Python 3.12.7 available).
- [x] Create `PRD.md`, `Architecture.md`, `Database_Design.md`, `Design_System.md`, `Development_Plan.md`, `CHANGELOG.md`.
- [ ] Review and obtain user approval on architecture and folder structure.

## Phase 2: Project Setup
- [ ] Create Python virtual environment (`venv`) and `requirements.txt`.
- [ ] Initialize Django project (`config`) and modular apps (`accounts`, `destinations`, `heritage`, `itineraries`, `tourism_map`, `reviews`, `dashboard`, `resources`).
- [ ] Configure `.env.example`, `.gitignore`, `settings.py` (templates, static, media, SQLite, auth redirects).
- [ ] Verify Django development server runs cleanly on Windows.

## Phase 3: Frontend Foundation
- [ ] Build `templates/base.html`, `includes/navbar.html`, `includes/footer.html`, `includes/messages.html`.
- [ ] Implement `static/css/main.css` with Design System tokens (`Playfair Display`, `Inter`, palette).
- [ ] Build initial responsive homepage layout and shared destination card component.

## Phase 4: Destination Management & Heritage Hub
- [ ] Implement models & migrations for `destinations` (`Region`, `District`, `DestinationCategory`, `Destination`, `DestinationImage`, `Favorite`) and `heritage` (`HeritageArticle`).
- [ ] Build destination listing (search, region/category filters, pagination) and destination detail pages.
- [ ] Build Culture & Heritage Hub article list and detail views.
- [ ] Create a management command (`seed_data`) to populate 10+ authentic Maharashtra destinations, regions, districts, categories, heritage articles, and visitor resources.

## Phase 5: Interactive Features
- [ ] Integrate Leaflet.js + OpenStreetMap in `tourism_map` (markers, popups, map/list toggle, geolocation).
- [ ] Build `itineraries` Smart Itinerary Planner (multi-stop selection, day-wise organization, reordering, approximate Haversine distance calculation, authenticated save/edit).
- [ ] Implement `Favorite` toggle and `resources` Visitor Information & Resources pages.

## Phase 6: User & Admin Modules
- [ ] Implement `accounts` registration, login, logout, and `UserProfile` (saved destinations, itineraries, reviews).
- [ ] Implement `reviews` submission, star ratings, ownership checks, and moderation workflow.
- [ ] Build `dashboard` (staff-only KPIs, Chart.js analytics, full CRUD for all models, review moderation).

## Phase 7: Testing & Refinement
- [ ] Write unit and integration tests across apps (`accounts`, `destinations`, `itineraries`, `reviews`, `dashboard`, `tourism_map`).
- [ ] Run `python manage.py test` and `python manage.py check`.
- [ ] Verify responsive layouts, accessibility, CSRF, permissions, and zero broken links.

## Phase 8: Competition Preparation
- [ ] Finalize `README.md` with Windows setup instructions, credentials/seed command, and ER/architecture overview.
- [ ] Update `CHANGELOG.md` and verify clean repository state.
