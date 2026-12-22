# Changelog
All notable changes to **Maharashtra Heritage Explorer** will be documented in this file.

## [1.1.0] - 2026-12-22
### Added & Improved
- Upgraded Destination Detail pages with a Bootstrap 5 photo carousel (`#destinationPhotoCarousel`) and quick-highlights strip.
- Expanded catalog to **23 Wikipedia-sourced Maharashtra destinations** across **9 categories** and **5 regions**.
- Downloaded real-life photographs from Wikipedia/Wikimedia Commons (23 cover images + 154 place-specific gallery images) and removed generic/navbox images.
- Updated all 23 destinations with standard opening/closing timings and entry ticket prices.
- Added interactive **hover-activated photo carousels** with slide indicator dots to all destination cards (`static/js/main.js`, `static/css/main.css`).
- Updated **Add to Itinerary** to preload the selected destination into Day 1 (`/itineraries/planner/?add=<id>`).
- Renamed the profile favorites tab to **My Favorites** with heart icon and prefetched carousel images.
- Added OpenStreetMap `Referer` meta tag and automatic CARTO Voyager fallback tile layer in `static/js/map.js`.
- Added `Prompts.md` and expanded `README.md` with exact software/library versions and setup instructions.
- Verified with `python manage.py test -v 2` (**13/13 tests passing**) and route/media smoke checks.

## [1.0.0] - 2026-12-22
### Added
- Initialized Django 5.1.15 project (`config`) with 8 modular apps: `accounts`, `destinations`, `heritage`, `itineraries`, `tourism_map`, `reviews`, `dashboard`, and `resources`.
- Implemented normalized relational models and migrations across all apps.
- Built editorial Design System (`static/css/main.css`) and tabbed Destination Detail layout.
- Integrated Leaflet.js + OpenStreetMap interactive map, Smart Itinerary Planner, Culture & Heritage Hub, Visitor Resources, and Staff-only Admin Dashboard with Chart.js analytics.

## [0.1.0] - 2026-12-22
### Added
- Created Phase 1 planning and architecture documentation: `PRD.md`, `Architecture.md`, `Database_Design.md`, `Design_System.md`, and `Development_Plan.md`.
