# System Architecture
## Maharashtra Heritage Explorer

---

## 1. Architectural Pattern
The application follows **Django's MVT (Model–View–Template)** architecture with modular, domain-focused Django apps:
- **Models (`models.py`):** Normalized relational data layer using Django ORM with SQLite (`db.sqlite3`) for local development.
- **Views (`views.py`):** Class-based and function-based views enforcing authentication, permissions, pagination, and query optimization (`select_related`, `prefetch_related`).
- **Templates (`templates/`):** Server-rendered HTML5 + Bootstrap 5 templates with strict separation between public-facing templates and the staff-only `dashboard` templates.
- **Static & Media (`static/`, `media/`):** Organized CSS, vanilla JavaScript (Leaflet, Chart.js, itinerary interactions), static brand assets, and Django `ImageField` media uploads.

---

## 2. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Backend | Python 3.12 + Django 5.x | Core web framework, ORM, auth, routing, forms |
| Database | SQLite 3 | Relational storage (easily portable to PostgreSQL) |
| Frontend UI | HTML5, CSS3, Bootstrap 5 | Responsive grid, accessible components, modals, forms |
| Client Logic | Vanilla JavaScript (ES6) | Search/filter UX, itinerary builder, map & chart init |
| Maps | Leaflet.js + OpenStreetMap | Interactive Maharashtra map, markers, popups, geolocation |
| Analytics | Chart.js | Admin dashboard charts (categories, regions, reviews) |
| Icons | Font Awesome 6 | Consistent iconography (no emojis) |
| Typography | Google Fonts (`Playfair Display`, `Inter`) | Editorial heritage headings + clean UI body text |
| Config | `python-dotenv` | Environment variable management (`SECRET_KEY`, `DEBUG`) |

---

## 3. Modular Django Application Structure

```text
e:\Project\
├── config/                     # Project configuration (settings, root urls, wsgi/asgi, security)
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   ├── middleware.py           # CSP & Permissions-Policy security headers
│   ├── validators.py           # Image upload validation (extension, size, Pillow verify)
│   └── tests_security.py       # Security hardening tests
├── accounts/                   # Authentication, registration, UserProfile, saved items
├── destinations/               # Regions, Districts, Categories, Destinations, Images
├── heritage/                   # Culture & Heritage Hub articles and references
├── itineraries/                # Smart Itinerary Planner (TravelItinerary, Day, Stop)
├── tourism_map/                # Interactive Leaflet map views & JSON geo-endpoints
├── reviews/                    # Destination ratings, written reviews & moderation
├── dashboard/                  # Staff-only Admin Dashboard, CRUD & Chart.js analytics
├── resources/                  # Visitor info, safety, transport, emergency contacts, FAQs
├── templates/                  # Shared & app templates
│   ├── base.html
│   ├── 403.html / 404.html / 500.html # Branded error templates
│   ├── includes/               # Navbar, footer, destination_card, pagination, alerts
│   ├── home.html
│   ├── accounts/
│   ├── destinations/
│   ├── heritage/
│   ├── itineraries/
│   ├── tourism_map/
│   ├── reviews/
│   ├── resources/
│   └── dashboard/              # Separate base_dashboard.html & admin templates
├── static/
│   ├── css/
│   │   └── main.css            # Design system tokens, typography, editorial styles
│   ├── js/
│   │   ├── main.js             # Newsletter & hover card carousel logic
│   │   ├── map.js              # Leaflet map, CARTO fallback & geolocation logic
│   │   └── itinerary.js        # Itinerary builder & Haversine distance calculator
│   └── images/                 # Local hero/brand assets
├── media/                      # Uploaded destination & article images
├── logs/                       # Security audit logs (gitignored)
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── CHANGELOG.md
├── PRD.md
├── Architecture.md
├── Database_Design.md
├── Design_System.md
├── Development_Plan.md
└── Prompts.md
```

---

## 4. App Responsibilities & Boundaries

1. **`accounts`**: Custom registration/login/logout views, `UserProfile` auto-creation via signals, profile dashboard showing favorites, itineraries, and reviews.
2. **`destinations`**: Core catalog (`Region`, `District`, `DestinationCategory`, `Destination`, `DestinationImage`), homepage view, search/filter list view, destination detail view, and `Favorite` toggle endpoint.
3. **`heritage`**: `HeritageArticle` list, category/topic filter, and article detail pages with sourced references.
4. **`itineraries`**: Interactive planner UI + authenticated CRUD for `TravelItinerary`, `ItineraryDay`, and `ItineraryStop`. Computes approximate Haversine distances between stops.
5. **`tourism_map`**: Renders the interactive Maharashtra map and serves a clean JSON endpoint (`/map/api/destinations/`) with coordinates, category metadata, and popup summaries.
6. **`reviews`**: Handles review submission (`DestinationReview`), enforces one-review-per-user-per-destination (or clean validation), and restricts edits/deletions to review owners.
7. **`resources`**: Renders `VisitorResource` entries grouped by type (Guidelines, Safety, Transport, Accommodation, Official Links, Emergency Contacts, FAQs).
8. **`dashboard`**: Protected by `@staff_member_required` / `StaffRequiredMixin`. Provides KPI metrics, Chart.js JSON data, full CRUD for all domain models, and review approval/rejection actions.

---

## 5. Security & Configuration Strategy
- All sensitive settings (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SECURE_SSL_REDIRECT`) loaded from environment variables via `.env` with `.env.example` documented.
- CSRF tokens required on all POST forms; `SESSION_COOKIE_HTTPONLY`, `CSRF_COOKIE_HTTPONLY`, and `SameSite='Lax'` enforced.
- `SecurityHeadersMiddleware` applies `Content-Security-Policy` and `Permissions-Policy`, paired with `X-Frame-Options: DENY` and `X-Content-Type-Options: nosniff`.
- Login brute-force protection (`HeritageLoginView`) limits failed attempts to 5 per 5 minutes (HTTP `429`) and logs security events to `logs/security.log`.
- Uploaded images validated via `validate_image_file` (extension, 5 MB limit, and Pillow image verification); stored under `MEDIA_ROOT`.
- Safe redirect checks (`url_has_allowed_host_and_scheme`) prevent open-redirect vulnerabilities.
- Production HTTPS/HSTS settings activate automatically when `DEBUG=False`.
- Public users never see `dashboard` routes (`403`) or unapproved reviews.
