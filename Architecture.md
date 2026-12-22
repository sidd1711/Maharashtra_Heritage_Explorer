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
├── config/                     # Project configuration (settings, root urls, wsgi/asgi)
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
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
│   │   ├── main.js
│   │   ├── map.js              # Leaflet map & geolocation logic
│   │   ├── itinerary.js        # Itinerary builder & Haversine distance calculator
│   │   └── dashboard_charts.js # Chart.js initialization
│   └── images/                 # Local hero/category/brand fallback assets
├── media/                      # User & admin uploaded destination/article images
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
└── Development_Plan.md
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
- All sensitive settings (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`) loaded from environment variables via `.env` with `.env.example` documented.
- CSRF tokens required on all POST forms and fetch/AJAX mutations.
- Uploaded images validated for file extension and size; stored under `MEDIA_ROOT`.
- Public users never see `dashboard` routes or unapproved reviews.
