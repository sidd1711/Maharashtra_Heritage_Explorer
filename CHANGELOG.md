# Changelog
All notable changes to **Maharashtra Heritage Explorer** will be documented in this file.

## [1.0.0] - 2026-12-22
### Added
- Initialized Django 5.1.15 project (`config`) with 8 modular apps: `accounts`, `destinations`, `heritage`, `itineraries`, `tourism_map`, `reviews`, `dashboard`, and `resources`.
- Implemented normalized relational models and migrations across all apps.
- Built editorial Design System (`static/css/main.css`) with Deep Heritage Indigo (`#18243A`), Royal Saffron (`#D97732`), Antique Gold (`#C6A15B`), Warm Ivory (`#F8F5EF`), `Playfair Display`, and `Inter`.
- Built tabbed Destination Detail layout (Place Information, Photos & Gallery, Visitor Information, Location & Map, Reviews).
- Integrated Leaflet.js + OpenStreetMap interactive map, Smart Itinerary Planner with Haversine distance calculation, Culture & Heritage Hub, Visitor Resources, and Staff-only Admin Dashboard with Chart.js analytics.
- Added `seed_data` management command with 12 authentic Maharashtra destinations, cultural articles, and visitor resources.
- Verified with 12 automated Django tests (`python manage.py test`).

## [0.1.0] - 2026-12-22
### Added
- Created Phase 1 planning and architecture documentation: `PRD.md`, `Architecture.md`, `Database_Design.md`, `Design_System.md`, and `Development_Plan.md`.
