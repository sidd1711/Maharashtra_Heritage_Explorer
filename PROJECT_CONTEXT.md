# Project Context Export — Maharashtra Heritage Explorer

**Project Name:** Maharashtra Heritage Explorer  
**Tagline:** *Discover Maharashtra. Explore Its Heritage.*  
**Workspace Path:** `e:\Project`  
**GitHub Remote (`origin`):** `https://github.com/sidd1711/Maharashtra_Heritage_Explorer.git`  
**Latest Verified Code Commit (`main`):** `c17c805`  
**Live Vercel Domain:** `https://maharashtra-heritage-explorer.vercel.app/`

---

## 1. Environment & Technology Stack
- **Python:** `3.12.7` (virtual environment at `e:\Project\venv`)
- **Backend Framework:** `Django 5.1.15` (MVT architecture, ORM, Django Auth)
- **Packages (`requirements.txt`):**
  - `Django>=5.0,<5.2` (`5.1.15`)
  - `Pillow>=10.4.0` (`13.0.0`)
  - `python-dotenv>=1.0.1` (`1.2.4`)
  - `whitenoise>=6.7.0` (`6.12.0`)
- **Database:** SQLite 3 (`db.sqlite3` locally; `seed_db.sqlite3` copied to `/tmp/db.sqlite3` on Vercel cold start)
- **Frontend UI & JS Libraries:**
  - HTML5, CSS3 (`static/css/main.css` with `css.glass` Glassmorphism & `[data-theme="dark"]`), Vanilla ES6 JS (`static/js/main.js`, `map.js`, `itinerary.js`)
  - Bootstrap `5.3.3` (CDN)
  - Font Awesome `6.5.2` (CDN)
  - Google Fonts: `Playfair Display` + `Inter`
  - Leaflet.js `1.9.4` + OpenStreetMap (with automatic CARTO Voyager fallback) & Google Maps deep links
  - Open-Meteo API (free client-side Live Weather + Sunrise/Sunset badges)
  - Chart.js `4.4.3` (Admin dashboard analytics)

---

## 2. Color Palettes (`static/css/main.css`)
- **Light Mode (*Royal Alabaster & Burnished Copper*):**
  - Primary Accent: `#121C2D` / `#0A101B`
  - CTA Highlight: `#C86428` (hover `#AE521B`)
  - Gold Accent: `#D4AF6A`
  - Canvas: `#F7F4EE` with soft ambient radial glow; glass panels `rgba(255, 255, 255, 0.22)` (`blur(6.5px)`)
- **Dark Mode (*Obsidian Velvet & Champagne Gold*):**
  - Canvas: `#070B14` with ambient glow; glass panels `rgba(21, 30, 48, 0.42)` (`blur(6.5px)`)
  - Gold Accent: `#E0BE7B` | CTA Highlight: `#D97330` | Text: `#E4DEC9` / `#9DA8BE`

---

## 3. Database & Content Inventory (Verified)
- **Regions:** `5` | **Districts:** `13` | **Categories:** `9` | **Destinations:** `30`
- **Gallery Images:** `196` real-life Wikimedia Commons/Wikipedia photos (`0` missing cover images)
- **Heritage Articles:** `9` (all 7 topics covered, each with a cover photograph)
- **Visitor Resources:** `10` (including emergency helplines `112`, `1800-11-1363`)
- **Sample Approved Reviews:** `6` (under demo `explorer` user)
- **Demo Credentials (from `seed_data`):**
  - Admin: `admin` / `Admin@12345`
  - Explorer: `explorer` / `Explorer@12345`

---

## 4. Key Features & Routes
- `/` — Hero search, animated Heritage Stats Strip, Categories, Discover by Region pills, Featured & Popular full-bleed `490px` rectangular showcase cards (hover carousels, skeleton shimmer, bottom 1/3 linear blend), Culture Hub preview, Interactive Map preview, Newsletter, Scroll Progress Bar, Back-to-Top button.
- `/destinations/` — Instant auto-submit Category/Region/Sort filters, keyword search, pagination.
- `/destinations/<slug>/` — Carousel + highlights strip + 5 tabs (*Place Information*, *Photos & Gallery* with zero-dependency Fullscreen Lightbox + keyboard/touch swipe, *Visitor Information*, *Location & Map* with Leaflet + **Open in Google Maps** / **Get Directions**, *Reviews*), **Live Weather & Sunrise/Sunset** badges, **Share**, **Save Favorite**, **Add to Itinerary** (`?add=<id>`).
- `/map/` & `/map/api/destinations/` — Interactive Leaflet map with Google Maps links, skeleton cards in List View, and browser geolocation.
- `/itineraries/planner/` & `/itineraries/<pk>/` — 3 one-click **Curated Maharashtra Circuits**, Haversine distance, entry cost estimate, **Print / Save PDF** (`@media print`), and authenticated CRUD.
- `/heritage/` & `/resources/` — 9 illustrated cultural articles & tabbed visitor resources.
- `/accounts/profile/` — Unified navbar Account & Settings dropdown (with Dark Mode toggle), **My Favorites**, **My Itineraries**, **My Reviews**, and **Display Settings**.
- `/dashboard/` — Staff-only Admin Dashboard (`403` for non-staff) with Chart.js analytics, full CRUD, and review moderation.

---

## 5. Security & Verification
- **Security (`config/middleware.py`, `validators.py`, `settings.py`, `accounts/views.py`):** CSP (`connect-src 'self' https://api.open-meteo.com`), `Permissions-Policy`, `X-Frame-Options: DENY`, `nosniff`, `HttpOnly`/`SameSite` cookies, production HTTPS/HSTS, 5-attempt login rate limiting (`429`), Pillow image upload validation, open-redirect guard, custom `403`/`404`/`500` templates.
- **Vercel Serverless Persistence:** `signed_cookies` session engine + signed-session persistence for Favorites and submitted Reviews across lambda instances.
- **Automated Tests:** `18/18` tests passing (`.\venv\Scripts\python.exe manage.py test -v 2`).
