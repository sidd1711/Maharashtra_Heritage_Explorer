# Changelog
All notable changes to **Maharashtra Heritage Explorer** will be documented in this file.

## [1.2.0] - 2026-12-22
### Added & Hardened
- Fixed `.heritage-card` CSS containment (`position: relative;`) so `.stretched-link` overlays no longer block search, category, or favorite buttons.
- Added instant auto-submit filtering on `/destinations/` and clickable category badges on destination detail pages.
- Added production security systems: `SecurityHeadersMiddleware` (`CSP`, `Permissions-Policy`), login brute-force rate limiting (`429` after 5 failures), `logs/security.log` audit logging, `validate_image_file` (Pillow verification + 5 MB cap), `url_has_allowed_host_and_scheme` open-redirect guard, HTTPS/HSTS production settings, custom `403`/`404`/`500` error pages, and `config/tests_security.py`.
- Added 7 natural & waterfall destinations (**Kalu Waterfall**, **Thoseghar Waterfalls**, **Randha Falls**, **Lingmala Waterfall**, **Amboli Waterfall**, **Vajrai Waterfall**, and **Sanjay Gandhi National Park**) bringing total catalog to **30 destinations**, **13 districts**, **9 categories**, and **196 gallery images**.
- Verified all **17/17 automated tests** passing.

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
