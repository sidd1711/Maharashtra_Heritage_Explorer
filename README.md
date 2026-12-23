# Maharashtra Heritage Explorer

**Tagline:** *Discover Maharashtra. Explore Its Heritage.*

**Maharashtra Heritage Explorer** is a full-stack, database-driven tourism and cultural heritage web platform built with **Python Django** for a college-level technical project competition. It centralizes historical documentation, verified geographical coordinates, real-life destination photography, interactive mapping, and multi-day itinerary planning across Maharashtra.

---

## 1. Project Mission & Objectives
- **Centralize Tourism Information:** Bring scattered historical, cultural, and practical visitor data into one structured platform.
- **Showcase Living & Built Heritage:** Highlight Maharashtra's hill forts, sea forts, UNESCO rock-cut caves, temples, hill stations, wildlife sanctuaries, and cultural precincts.
- **Interactive Discovery & Planning:** Enable users to explore destinations on an interactive map and organize multi-day trips with approximate distance and entry-cost estimates.
- **Curated Administration:** Provide staff administrators with a dedicated analytics dashboard and full CRUD + review moderation tools.

---

## 2. Software, Frameworks & Libraries Used

### Backend & Python Packages (`requirements.txt`)
| Software / Package | Version | Purpose |
|---|---|---|
| **Python** | 3.12.7 | Core runtime |
| **Django** | 5.1.15 | MVT web framework, ORM, authentication, forms, admin |
| **Pillow** | 13.0.0 | Image upload handling (`ImageField`) |
| **python-dotenv** | 1.2.4 | Environment variable loading from `.env` |
| **SQLite 3** | Built-in | Relational database (`db.sqlite3`) |

### Frontend & External Libraries (CDN / Static)
| Software / Library | Version | Purpose |
|---|---|---|
| **HTML5 & CSS3** | — | Semantic structure & custom editorial Design System (`static/css/main.css`) |
| **Bootstrap** | 5.3.3 | Responsive grid, carousels, tabs, accordions, forms, modals |
| **Vanilla JavaScript (ES6)** | — | Hover card carousels, itinerary builder, map & chart initialization |
| **Leaflet.js** | 1.9.4 | Interactive geographical maps, custom popups, route polylines, geolocation |
| **OpenStreetMap & CARTO Voyager** | — | Map tile layers (with automatic fallback on tile error) |
| **Chart.js** | 4.4.3 | Admin dashboard bar & doughnut analytics charts |
| **Font Awesome** | 6.5.2 | Consistent UI & category iconography |
| **Google Fonts** | — | `Playfair Display` (headings) and `Inter` (body & UI) |

---

## 3. Modular Django Architecture

```text
e:\Project\
├── config/                     # Project settings, root URLs, WSGI/ASGI, security middleware & validators
│   ├── middleware.py           # Content-Security-Policy & Permissions-Policy headers
│   ├── validators.py           # Uploaded image extension, 5 MB size & Pillow integrity checks
│   └── tests_security.py       # Automated security hardening tests
├── accounts/                   # Registration, login/logout, UserProfile, My Favorites
├── destinations/               # Regions, Districts, Categories, Destinations, Gallery Images, Favorites
├── heritage/                   # Culture & Heritage Hub articles and references
├── itineraries/                # Smart Itinerary Planner (TravelItinerary, ItineraryDay, ItineraryStop)
├── tourism_map/                # Interactive Leaflet.js map view & JSON geo-API (/map/api/destinations/)
├── reviews/                    # Star ratings, written reviews & moderation workflow
├── dashboard/                  # Staff-only Admin Dashboard (Chart.js analytics, CRUD, moderation)
├── resources/                  # Travel guidelines, safety, transport, emergency contacts, FAQs
├── templates/                  # Shared public templates & separate dashboard templates
├── static/                     # Custom CSS, vanilla JS (main.js, map.js, itinerary.js), hero image
├── media/                      # Uploaded destination covers & gallery photographs (gitignored)
├── manage.py
└── requirements.txt
```

---

## 4. Key Implemented Features

1. **Editorial Landing Page & Destination Discovery (`/`, `/destinations/`)**
   - Hero section (*"Discover the Soul of Maharashtra."*) with integrated search by keyword, region, and category, plus an animated **Heritage Stats Strip** and **Discover by Region** quick pills.
   - **30 Maharashtra destinations** across **9 categories**, **13 districts**, and **5 regions**.
   - **Full-bleed rectangular showcase cards** with bottom 1/3 linear-blend overlays, **hover-activated photo carousels**, and **skeleton shimmer loading**.

2. **Tabbed Heritage Explorer (`/destinations/<slug>/`)**
   - Top **Bootstrap 5 photo carousel** showcasing real-life Wikimedia Commons & Wikipedia photographs (**196 gallery photos** + 30 verified covers) and a quick-highlights strip.
   - **Live Local Weather & Sunrise/Sunset badges** via the free **Open-Meteo API**, **Share** button (Web Share API + clipboard fallback), **Save Favorite**, and **Add to Itinerary** (`?add=<id>`).
   - **Photos & Gallery** tab with a **Fullscreen Photo Lightbox** (keyboard `←`/`→`/`Esc` + mobile touch swipe).
   - **Location & Map** tab with embedded Leaflet map plus direct **Open in Google Maps** & **Get Directions** buttons.

3. **Interactive Tourism Map (`/map/`)**
   - Full-page Leaflet.js map with category and region filters, synchronized Map/List view toggle, direct **Google Maps** links, skeleton loading cards, and browser geolocation (*Discover Near Me*).

4. **Smart Itinerary Planner (`/itineraries/planner/`)**
   - Multi-day trip builder with **3 one-click Curated Maharashtra Circuits**, day-wise stop assignment, reordering, approximate straight-line (**Haversine**) inter-stop distances, verified entry cost estimates, **Print / Save PDF**, and authenticated save/edit/delete.

5. **Culture & Heritage Hub (`/heritage/`)**
   - **9 categorized editorial articles** with cover photos across all 7 cultural topics (*Maratha History*, *Historical Personalities*, *Traditional Festivals*, *Regional Traditions*, *Local Architecture*, *Historical Stories*, *Heritage Conservation*).

6. **Glassmorphism UI, Rich Dark Mode & Unified Navbar Menu**
   - `css.glass` frosted glassmorphism across both Light Mode (*Royal Alabaster & Burnished Copper*) and **Rich Obsidian Heritage Dark Mode** (`[data-theme="dark"]`), controlled from a single unified Account & Settings navbar dropdown with zero-flash `localStorage` persistence.

7. **User Authentication & Profile (`/accounts/profile/`)**
   - User registration, login/logout, editable profile, **My Favorites** tab, saved itineraries, and review status tracking.

8. **Staff-Only Administration Dashboard (`/dashboard/`)**
   - Protected by staff permissions (`403 Forbidden` for non-staff).
   - KPI cards, Chart.js analytics (*Destinations by Category* and *Destinations by Region*), full CRUD for destinations, categories, gallery images, cultural articles, and visitor resources, plus review moderation (`pending` / `approved` / `rejected`).

9. **Security & Hardening Systems**
   - `SecurityHeadersMiddleware` enforcing Content-Security-Policy (`CSP`), `Permissions-Policy`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, and `Referrer-Policy: strict-origin-when-cross-origin`.
   - Brute-force login rate limiting (locks after 5 failed attempts for 5 minutes with HTTP `429`) and security event logging (`logs/security.log`).
   - Pillow-backed image upload validation (`.jpg`/`.jpeg`/`.png`/`.webp`, 5 MB max), open-redirect validation (`url_has_allowed_host_and_scheme`), `HttpOnly`/`SameSite` cookies, custom `403`/`404`/`500` pages, and automatic HTTPS/HSTS when `DEBUG=False`.

---

## 5. Windows Local Setup

```powershell
# 1. Clone the repository
git clone https://github.com/sidd1711/Maharashtra_Heritage_Explorer.git
cd Maharashtra_Heritage_Explorer

# 2. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
copy .env.example .env

# 5. Apply migrations and seed sample destinations, articles & resources
python manage.py migrate
python manage.py seed_data

# 6. Start the local development server
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

### Demo Admin Credentials (created by `seed_data`)
- **Username:** `admin`
- **Password:** `Admin@12345`
- **Admin Dashboard:** `http://127.0.0.1:8000/dashboard/`

---

## 6. Running Automated Tests

```powershell
python manage.py test -v 2
```

Verified **18 automated tests** covering authentication, destination discovery, Vercel session-backed reviews, favorites, Haversine distance & itinerary persistence, review moderation, map JSON API, staff-only dashboard access control, and security hardening.

---

## 7. Project Documentation
- [PRD.md](PRD.md) — Product requirements & module specifications
- [Architecture.md](Architecture.md) — System & Django MVT architecture
- [Database_Design.md](Database_Design.md) — Normalized schema & relationships
- [Design_System.md](Design_System.md) — Color palette, typography & UI standards
- [Development_Plan.md](Development_Plan.md) — Phase-wise development roadmap
- [CHANGELOG.md](CHANGELOG.md) — Version history
- [Prompts.md](Prompts.md) — Complete log of development prompts & changes
