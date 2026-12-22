# Project Context Export — Maharashtra Heritage Explorer

**Project Name:** Maharashtra Heritage Explorer  
**Tagline:** *Discover Maharashtra. Explore Its Heritage.*  
**Workspace Path:** `e:\Project`  
**GitHub Remote (`origin`):** `https://github.com/sidd1711/Maharashtra_Heritage_Explorer.git`  
**Latest Verified Commit (`main`):** `8d1be5f`  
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
  - HTML5, CSS3 (`static/css/main.css`), Vanilla ES6 JS (`static/js/main.js`, `map.js`, `itinerary.js`)
  - Bootstrap `5.3.3` (CDN)
  - Font Awesome `6.5.2` (CDN)
  - Google Fonts: `Playfair Display` (headings) + `Inter` (body/UI)
  - Leaflet.js `1.9.4` + OpenStreetMap (with automatic CARTO Voyager fallback)
  - Chart.js `4.4.3` (Admin dashboard analytics)

---

## 2. Design System Tokens (`static/css/main.css`)
- Deep Heritage Indigo: `#18243A` (`--color-indigo`)
- Royal Saffron: `#D97732` (`--color-saffron`)
- Antique Gold: `#C6A15B` (`--color-gold`)
- Warm Ivory: `#F8F5EF` (`--color-ivory`)
- Charcoal: `#252525` (`--color-charcoal`)
- Muted Grey: `#747474` (`--color-muted`)
- White: `#FFFFFF` (`--color-white`)

---

## 3. Repository & Application Structure

```text
e:\Project\
├── config/
│   ├── settings.py          # Env config, IS_VERCEL, WhiteNoise, CSP/HTTPS/HSTS, Logging
│   ├── urls.py              # Root URL routing + media serving
│   ├── wsgi.py              # WSGI entrypoint + Vercel /tmp/db.sqlite3 bootstrap + app alias
│   ├── middleware.py        # SecurityHeadersMiddleware (CSP, Permissions-Policy)
│   ├── validators.py        # validate_image_file (ext, 5 MB limit, Pillow verify)
│   └── tests_security.py    # Automated security hardening tests
├── accounts/                # User registration, rate-limited login, logout, UserProfile
├── destinations/            # Region, District, DestinationCategory, Destination, DestinationImage, Favorite + seed_data
├── heritage/                # HeritageArticle (Culture & Heritage Hub)
├── itineraries/             # TravelItinerary, ItineraryDay, ItineraryStop + Haversine distance
├── tourism_map/             # Interactive Leaflet map view & /map/api/destinations/ JSON endpoint
├── reviews/                 # DestinationReview (star rating, comment, pending/approved/rejected)
├── resources/               # VisitorResource (guidelines, safety, transport, emergency, FAQs)
├── dashboard/               # Staff-only Admin Dashboard (KPIs, Chart.js, CRUD, review moderation)
├── templates/               # Base, includes, app templates, 403/404/500, dashboard/base_dashboard.html
├── static/                  # css/main.css, js/(main.js, map.js, itinerary.js), images/hero-maharashtra.jpg
├── media/                   # Optimized destination cover & gallery photos (~16.60 MB)
├── vercel.json              # @vercel/python routing to config/wsgi.py
├── seed_db.sqlite3          # Pre-seeded SQLite snapshot for Vercel serverless bootstrap
├── requirements.txt
├── .env.example
├── .gitignore
├── PRD.md / Architecture.md / Database_Design.md / Design_System.md
├── Development_Plan.md / CHANGELOG.md / Prompts.md / README.md
```

---

## 4. Database & Content Inventory (Verified)
- **Regions:** `5` (Western Maharashtra, Konkan, Marathwada, Vidarbha, Khandesh)
- **Districts:** `13` (Raigad, Mumbai, Sindhudurg, Thane, Pune, Satara, Kolhapur, Ahmednagar, Chhatrapati Sambhajinagar, Chandrapur, Buldhana, Nashik, Jalgaon)
- **Categories:** `9` (Historical Forts, Ancient Caves, Temples and Religious Sites, Museums and Monuments, Beaches and Coastal Attractions, Nature and Wildlife, Cultural Heritage, Hill Stations and Scenic Plateaus, Waterfalls and Lakes)
- **Destinations:** `30` (including Raigad Fort, Shivneri Fort, Sinhagad Fort, Shaniwar Wada, Ajanta Caves, Ellora Caves, Elephanta Caves, Pratapgad Fort, Daulatabad Fort, Kolhapur Mahalaxmi Temple, Sindhudurg Fort, Tadoba-Andhari Tiger Reserve, Bibi Ka Maqbara, Lonar Crater Lake, Kaas Plateau, Trimbakeshwar Shiva Temple, Tarkarli Beach, Mahabaleshwar, Aga Khan Palace, Panhala Fort, Matheran, Bhimashankar Wildlife Sanctuary, Kala Ghoda Art Precinct, Kalu Waterfall, Thoseghar Waterfalls, Randha Falls, Lingmala Waterfall, Amboli Waterfall, Vajrai Waterfall, Sanjay Gandhi National Park)
- **Gallery Images:** `196` real-life Wikimedia Commons/Wikipedia photos (`0` missing cover images)
- **Heritage Articles:** `3`
- **Visitor Resources:** `10` (including emergency helplines `112`, `1800-11-1363`)
- **Demo Superuser (from `seed_data`):** `admin` / `Admin@12345`

---

## 5. Key URL Routes
- `/` — Editorial Homepage (`destinations:home`)
- `/destinations/` — Search & Filter Directory (`destinations:list`)
- `/destinations/<slug>/` — Tabbed Destination Detail + Carousel (`destinations:detail`)
- `/destinations/<slug>/favorite/` — POST Favorite Toggle (`destinations:toggle_favorite`)
- `/map/` & `/map/api/destinations/` — Interactive Tourism Map & JSON API
- `/itineraries/planner/` (`?add=<id>`) & `/itineraries/` — Smart Itinerary Planner & Saved Trips
- `/heritage/` & `/heritage/<slug>/` — Culture & Heritage Hub
- `/resources/` — Visitor Information & Resources
- `/accounts/login/`, `/accounts/register/`, `/accounts/profile/` — Auth & My Favorites/Itineraries/Reviews
- `/dashboard/` — Staff-only Admin Dashboard (`403` for non-staff)

---

## 6. Security Systems Implemented
1. **Headers (`config/middleware.py` & `settings.py`):** `Content-Security-Policy`, `Permissions-Policy` (`geolocation=(self)`), `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`.
2. **Cookies & Production HTTPS:** `SESSION_COOKIE_HTTPONLY`, `CSRF_COOKIE_HTTPONLY`, `SameSite='Lax'`, `CSRF_TRUSTED_ORIGINS`; when `DEBUG=False`, enables `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS=31536000`, `SECURE_PROXY_SSL_HEADER`.
3. **Brute-Force Login Protection (`accounts/views.py`):** Locks out after 5 failed attempts per IP+username for 5 minutes (HTTP `429`) and logs to `heritage.security`.
4. **Upload Validation (`config/validators.py`):** Enforces `.jpg/.jpeg/.png/.webp`, 5 MB max, and Pillow `Image.verify()`.
5. **Open-Redirect Protection (`destinations/views.py`):** Uses `url_has_allowed_host_and_scheme` on `next` redirects.
6. **Custom Error Pages:** `templates/403.html`, `404.html`, `500.html`.

---

## 7. Key Commands & Verification Status
- **Automated Tests:** `17` tests across `accounts`, `config`, `dashboard`, `destinations`, `itineraries`, `reviews`, and `tourism_map` (all 17 passed prior to docs/Vercel commit; run `.\venv\Scripts\python.exe manage.py test -v 2` to re-verify anytime).
- **Run Locally:**
  ```powershell
  cd e:\Project
  .\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
  ```
- **Re-seed Database:**
  ```powershell
  .\venv\Scripts\python.exe manage.py seed_data
  ```
- **Vercel Environment Variables Required:** `SECRET_KEY` (strong random value), `DEBUG=False` (Production & Preview).

---

## 8. Recent Git History (`main`)
- `8d1be5f` — Configure Vercel deployment: `vercel.json`, WhiteNoise, `/tmp` SQLite, and read-only safe logging
- `b90481d` — Update all documentation files to `v1.2.0` with 30 destinations and security systems
- `cb5c217` — Add Kalu Waterfall and 6 natural/waterfall destinations to `seed_data`
- `8876640` — Add production security hardening, CSP, rate limiting, upload validation, and security tests
- `d009aa5` — Fix stretched-link overlay blocking search, category, and favorite buttons
