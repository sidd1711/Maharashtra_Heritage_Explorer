# Product Requirements Document (PRD)
## Maharashtra Heritage Explorer
**Tagline:** *Discover Maharashtra. Explore Its Heritage.*  
**Version:** 1.0  
**Status:** Phase 1 — Planning & Architecture  

---

## 1. Executive Summary
**Maharashtra Heritage Explorer** is a centralized, database-driven tourism and cultural heritage web application built with Python Django. Designed for a college-level technical project competition, it bridges the gap between scattered tourism data, historical education, interactive geographical discovery, and practical multi-stop trip planning across Maharashtra.

### Mission
Preserve, promote, and digitally showcase Maharashtra's historical and cultural heritage while making verified, structured tourism information easily accessible to travelers, students, and researchers.

---

## 2. Problem Statement & Proposed Solution

| Problem | Proposed Solution |
|---|---|
| Tourism information is scattered across disconnected platforms. | Centralize destinations, visitor info, and resources in one structured platform. |
| Historical context is often inaccessible or poorly organized. | Provide dedicated Heritage Explorer pages and a Culture & Heritage Hub with sourced articles. |
| Lesser-known destinations receive limited digital visibility. | Support region-based, district-based, and category-based discovery alongside featured sites. |
| Visitors struggle to organize multi-destination trips. | Provide a Smart Itinerary Planner with day-wise organization and approximate Haversine distances. |
| Local cultural heritage needs better digital documentation. | Document Maratha history, forts, caves, architecture, festivals, and conservation efforts. |
| Visitors need organized geographical and practical information. | Integrate an interactive Leaflet.js + OpenStreetMap explorer with verified coordinates and visitor guidance. |

---

## 3. Target Users
1. **Travelers & Tourists:** Discover destinations, inspect maps, read verified visitor info, and build multi-day itineraries.
2. **Students & Heritage Enthusiasts:** Read well-structured historical and cultural articles with references.
3. **Registered Members:** Save favorite destinations, create/edit personal itineraries, and submit moderated reviews.
4. **Administrators / Curators:** Manage destinations, categories, articles, media galleries, user accounts, visitor resources, and review moderation via a dedicated analytics-backed admin dashboard.

---

## 4. Functional Requirements (Modules 1–9)

### Module 1: Home & Destination Discovery
- Editorial landing page with hero ("Discover the Soul of Maharashtra."), prominent search bar, featured/popular/recently added destinations, heritage categories, cultural storytelling preview, interactive map preview, itinerary promotion, tourism updates section, and footer.
- Search by keyword, filter by Region, District, and Category, with pagination.
- Categories: Historical Forts, Ancient Caves, Temples & Religious Sites, Cultural Heritage, Nature & Wildlife, Beaches & Coastal Attractions, Museums & Monuments.

### Module 2: Heritage Explorer (Destination Detail)
- Cover photograph, image gallery, historical background, cultural importance, district/region, verified latitude & longitude, visiting hours (or `"Information not available"`), entry fees (or `"Information not available"`), accessibility info, best visiting season, travel tips, nearby attractions, and embedded Leaflet map.
- Strict accuracy policy: never fabricate dates, entry prices, or hours.

### Module 3: Interactive Tourism Map
- Full-page Leaflet.js + OpenStreetMap view of Maharashtra.
- Custom category-coded markers, popups with links to detail pages, synchronized map + list view modes, optional browser geolocation ("Near Me" discovery where permitted), and nearby attraction visualization.

### Module 4: Smart Itinerary Planner
- Select multiple destinations, add/remove stops, reorder stops, set trip duration, and assign stops to specific days (`ItineraryDay` / `ItineraryStop`).
- Calculate approximate straight-line (Haversine) distances between consecutive stops and clearly label them as approximate (never falsely claiming road-routed optimization).
- Display estimated entry expenses only when verified fee data is available.
- Authenticated users can save, view, and edit their itineraries.

### Module 5: Culture & Heritage Hub
- Structured articles covering Maratha history, historical personalities, traditional festivals, regional traditions, local architecture, cultural practices, historical stories, and heritage conservation awareness.
- Includes cover images, headings, reading time/metadata, and references.

### Module 6: User Authentication & Profile
- Registration, login, logout, password management via Django auth.
- Profile page displaying user details, saved/favorite destinations, saved itineraries, and submitted reviews.

### Module 7: Administration Dashboard
- Custom staff/admin-only dashboard separate from public templates.
- KPI overview cards: total destinations, registered users, saved itineraries, review/feedback statistics.
- Chart.js visualizations (e.g., destinations by category, destinations by region, reviews by status/rating, itinerary growth).
- Full CRUD for Destinations, Categories, Regions/Districts, Heritage Articles, Destination Images, Visitor Resources, plus User management and Review moderation.

### Module 8: Visitor Information & Resources
- Travel guidelines, visitor safety, responsible tourism, local transportation guidance, verified accommodation info, official tourism links, verified emergency contacts, and FAQs.

### Module 9: Feedback & Reviews
- Authenticated users can submit a 1–5 star rating and written review per destination.
- Admin moderation workflow (`pending`, `approved`, `rejected`) so only approved reviews appear publicly.
- Strict ownership checks preventing unauthorized edits or deletions.

---

## 5. Non-Functional Requirements
- **Security:** CSRF protection, ORM-only queries, Django form/model validation, role-based access control (`@login_required`, `@user_passes_test` / staff mixins), safe media upload validation, `.env` for secrets, `DEBUG=False` support for production.
- **Responsiveness & Accessibility:** Mobile-first Bootstrap 5 layouts tested across desktop, tablet, and mobile; no horizontal overflow; semantic HTML, `alt` text, keyboard focus states, WCAG-compliant contrast.
- **Performance:** `select_related` / `prefetch_related` to prevent N+1 queries, pagination on list views, lazy loading on gallery/card images, clean empty/loading/error states.
- **Platform:** Runs locally on Windows (Python 3.12+, Django, SQLite).
