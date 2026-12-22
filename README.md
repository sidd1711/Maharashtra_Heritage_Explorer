# Maharashtra Heritage Explorer
**Tagline:** *Discover Maharashtra. Explore Its Heritage.*

A full-stack, database-driven cultural heritage and tourism web application built with **Python Django**, **Bootstrap 5**, **SQLite**, **Leaflet.js + OpenStreetMap**, **Chart.js**, and **Font Awesome 6**.

---

## Key Features
1. **Editorial Landing Page & Destination Discovery** — Hero search, category tiles, featured & popular destinations, region/category filtering, and pagination.
2. **Tabbed Heritage Explorer (`Destination Detail`)** — Organized into dedicated topic tabs:
   - *Place Information* (Historical background, cultural importance, coordinates, source reference)
   - *Photos & Gallery* (Cover image + uploaded gallery images)
   - *Visitor Information* (Hours, entry fees, accessibility, best season, travel tips, nearby attractions — displaying `"Information not available"` where unverified)
   - *Location & Map* (Embedded Leaflet.js map)
   - *Reviews & Feedback* (Approved visitor reviews & authenticated submission)
3. **Interactive Tourism Map** — Full-page Leaflet.js + OpenStreetMap explorer with category/region filters, map/list toggle, and optional browser geolocation.
4. **Smart Itinerary Planner** — Multi-day trip builder with day-wise stop assignment, reordering, approximate straight-line (Haversine) distance calculation, and authenticated save/edit/delete.
5. **Culture & Heritage Hub** — Categorized articles on Maratha history, rock-cut architecture, festivals, and conservation.
6. **User Accounts & Profile** — Registration, login/logout, saved favorites, saved itineraries, and review history.
7. **Staff-Only Administration Dashboard** — Separate dashboard UI with KPI cards, Chart.js analytics, full CRUD for destinations, categories, gallery images, articles, and visitor resources, plus review moderation.
8. **Visitor Information & Resources** — Tabbed guide for travel guidelines, monsoon safety, transport, official links, verified emergency contacts, and FAQs.

---

## Windows Local Setup

```powershell
# 1. Navigate to project root
cd e:\Project

# 2. Activate virtual environment (already created)
.\venv\Scripts\Activate.ps1

# 3. Install dependencies (if setting up fresh)
pip install -r requirements.txt

# 4. Configure environment variables
copy .env.example .env

# 5. Run migrations & seed demonstration data
python manage.py migrate
python manage.py seed_data

# 6. Start the development server
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

### Demo Admin Credentials (from `seed_data`)
- **Username:** `admin`
- **Password:** `Admin@12345`
- **Staff Dashboard URL:** `http://127.0.0.1:8000/dashboard/`

---

## Running Automated Tests

```powershell
python manage.py test -v 2
```

---

## Project Documentation
- [PRD.md](PRD.md)
- [Architecture.md](Architecture.md)
- [Database_Design.md](Database_Design.md)
- [Design_System.md](Design_System.md)
- [Development_Plan.md](Development_Plan.md)
- [CHANGELOG.md](CHANGELOG.md)
