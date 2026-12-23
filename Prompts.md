# Project Prompts & Major Changes Log
## Maharashtra Heritage Explorer
*Discover Maharashtra. Explore Its Heritage.*

This document records all major prompts and corresponding architectural, functional, and UI/UX changes implemented from project initialization through final refinements.

---

## 1. Master Project Development Prompt (Phase 1 — Planning & Architecture)
**Prompt Summary:**
- Design and build **Maharashtra Heritage Explorer**, a full-stack, database-driven tourism and cultural heritage web application for a college-level technical project competition.
- **Mandatory Tech Stack:** Python Django (MVT), SQLite, HTML5, CSS3, Bootstrap 5, Vanilla JavaScript, Leaflet.js + OpenStreetMap, Chart.js, Font Awesome 6.
- **Design System:** Deep Heritage Indigo (`#18243A`), Royal Saffron (`#D97732`), Antique Gold (`#C6A15B`), Warm Ivory (`#F8F5EF`), `Playfair Display` + `Inter`.
- **First Action:** Inspect workspace (`e:\Project`) and create Phase 1 planning documentation before coding.

**Changes Implemented:**
- Confirmed empty project directory (`e:\Project`) and Python `3.12.7`.
- Created [PRD.md](PRD.md), [Architecture.md](Architecture.md), [Database_Design.md](Database_Design.md), [Design_System.md](Design_System.md), [Development_Plan.md](Development_Plan.md), and [CHANGELOG.md](CHANGELOG.md).

---

## 2. Architecture Approval & Tabbed Professional Layout (Phases 2–7)
**Prompt Summary:**
- *"ok make the page layout should be proffesional and each information tab should have the topic lile a place information and there images and all"*

**Changes Implemented:**
- **Project Setup:** Created Python virtual environment (`venv`), [requirements.txt](requirements.txt), [.env.example](.env.example), [.gitignore](.gitignore), Django `config` project, and 8 modular apps: `accounts`, `destinations`, `heritage`, `itineraries`, `tourism_map`, `reviews`, `dashboard`, `resources`.
- **Database Models & Migrations:** Implemented normalized models (`UserProfile`, `Region`, `District`, `DestinationCategory`, `Destination`, `DestinationImage`, `Favorite`, `HeritageArticle`, `TravelItinerary`, `ItineraryDay`, `ItineraryStop`, `DestinationReview`, `VisitorResource`) and applied migrations.
- **Frontend Foundation:** Created [base.html](templates/base.html), [navbar.html](templates/includes/navbar.html), [footer.html](templates/includes/footer.html), [destination_card.html](templates/includes/destination_card.html), [pagination.html](templates/includes/pagination.html), and [main.css](static/css/main.css).
- **Tabbed Destination Detail Page ([detail.html](templates/destinations/detail.html)):** Organized into dedicated topic tabs:
  1. *Place Information* (Historical background, cultural importance, coordinates, source reference)
  2. *Photos & Gallery* (Cover & gallery images)
  3. *Visitor Information* (Timings, entry fees, best season, accessibility, travel tips, nearby attractions)
  4. *Location & Map* (Embedded Leaflet.js map)
  5. *Reviews* (Approved reviews & authenticated submission)
- **Interactive Modules:** Built Leaflet.js [map.html](templates/tourism_map/map.html), Smart Itinerary Planner ([planner.html](templates/itineraries/planner.html)) with Haversine distance calculation, Culture & Heritage Hub ([heritage/list.html](templates/heritage/list.html)), Visitor Resources ([resources/index.html](templates/resources/index.html)), User Auth/Profile, and Staff Admin Dashboard ([overview.html](templates/dashboard/overview.html)) with Chart.js analytics.
- **Seed Data & Tests:** Created [seed_data.py](destinations/management/commands/seed_data.py) and automated tests across apps.

---

## 3. Running the Project Locally
**Prompt Summary:**
- *"run project"*

**Changes Implemented:**
- Started the Django development server on `http://127.0.0.1:8000/`.
- Provided login credentials for the demo staff account (`admin` / `Admin@12345`).

---

## 4. Destination Photo Carousel & Visual Attractiveness
**Prompt Summary:**
- *"the distinations should have corousal of the place photos and attractive ness"*

**Changes Implemented:**
- Added a Bootstrap 5 interactive photo carousel (`#destinationPhotoCarousel`) with indicators, prev/next controls, and editorial gradient captions in [detail.html](templates/destinations/detail.html) and [main.css](static/css/main.css).
- Added a quick-highlights strip below the carousel showing timings, best season, entry fee, and region.

---

## 5. Expanding Locations, Categories & Wikipedia-Sourced Information
**Prompt Summary:**
- *"all more lacation and locations categories with proper informaation and High quality images take Location informatio from wikipedia"*

**Changes Implemented:**
- Expanded `DestinationCategory` to **9 categories** (adding *Hill Stations and Scenic Plateaus* and *Waterfalls and Lakes*).
- Expanded `seed_data.py` to **23 Maharashtra destinations** across all 5 regions with Wikipedia-sourced historical backgrounds, cultural importance, and accurate coordinates (adding *Bibi Ka Maqbara*, *Lonar Crater Lake*, *Kaas Plateau*, *Trimbakeshwar Shiva Temple*, *Tarkarli Beach*, *Mahabaleshwar*, *Aga Khan Palace*, *Panhala Fort*, *Matheran*, *Bhimashankar Wildlife Sanctuary*, and *Kala Ghoda Art Precinct*).

---

## 6. Real-Life Internet Photos for Every Location
**Prompt Summary:**
- *"take real like photos of locations from internate with high quality for each and every location"*

**Changes Implemented:**
- Downloaded real, high-resolution photographs from Wikipedia/Wikimedia Commons into `media/destinations/covers/` for the destinations so every location card and detail page displays authentic photography.

---

## 7. Heritage Map Access Troubleshooting
**Prompt Summary:**
- *"why the Heritage Map acsses is blocked"*

**Changes Implemented:**
- Verified `/map/` and `/map/api/destinations/` return `200 OK` with all 23 destinations.
- Added `<meta name="referrer" content="strict-origin-when-cross-origin">` in [base.html](templates/base.html) for OpenStreetMap tile compatibility.
- Added an automatic CARTO Voyager fallback tile layer on `tileerror` and clearer browser geolocation instructions in [map.js](static/js/map.js).

---

## 8. Place-Specific Photo Galleries, 7–8 Photos Per Site & Timings/Fees
**Prompt Summary:**
- *"why is only two photos in the locatoin gallery and why is the photos are diff placeses"*
- *"add at least 7-8 images from real life for each location with generic and real information about entry ticket price and opening and closing timing of destinaions"*

**Changes Implemented:**
- Removed generic fallback and unrelated Wikipedia navbox images (`Amriteshwar temple`, `Jejuri gadkot`, etc.) using destination-specific keyword filtering.
- Fetched **7–8 real-life, place-specific photos per destination** from Wikimedia Commons (`categorymembers` / `search` APIs) into `media/destinations/gallery/`.
- Updated all 23 destinations with standard, realistic **opening & closing timings** and **entry ticket prices** (including ASI monument rates and `estimated_cost_inr` for itinerary cost estimates).

---

## 9. Save Favorite & Add to Itinerary Button Fixes
**Prompt Summary:**
- *"at the destination tab the save favourite and add to internary button is not working"*

**Changes Implemented:**
- Updated **Add to Itinerary** in [detail.html](templates/destinations/detail.html) to pass `?add={{ destination.id }}` and updated `planner_view` in [itineraries/views.py](itineraries/views.py) to automatically pre-load that destination into **Day 1**.
- Added explicit `next` redirect preservation on the **Save Favorite** form and added `test_planner_preloads_destination_from_add_query` to [itineraries/tests.py](itineraries/tests.py).

---

## 10. Interactive Hover Photo Carousel on Destination Cards
**Prompt Summary:**
- *"hey at the destinations when i hover on the any location card the card should interreaactive and should play image corousal"*
- *"it dosent work at 1st and 2nd card"*

**Changes Implemented:**
- Added multi-slide image layers and indicator dots to [destination_card.html](templates/includes/destination_card.html), crossfade CSS in [main.css](static/css/main.css), and hover slideshow playback in [main.js](static/js/main.js).
- Added `prefetch_related('images')` in [destinations/views.py](destinations/views.py).
- Removed `loading="lazy"` from hidden card slides and added `pointer-events: none` so the 1st and 2nd cards preload and transition immediately on hover.

---

## 11. My Profile — My Favorites Visibility
**Prompt Summary:**
- *"at the my profile the my favourite section i not visible"*

**Changes Implemented:**
- Renamed the first profile tab in [profile.html](templates/accounts/profile.html) to **My Favorites (`<count>`)** with a heart icon and `role="tabpanel"` attributes, and added `prefetch_related('destination__images')` in [accounts/views.py](accounts/views.py).

---

## 12. Prompts & Changes Documentation
**Prompt Summary:**
- *"ok now make a Prompts.md file that will include the All major and major changes prompt from starting to end"*

**Changes Implemented:**
- Created this [Prompts.md](Prompts.md) file documenting the full prompt and change history.

---

## 13. Search, Category & Favorite Button Overlay Fix
**Prompt Summary:**
- *"the destination search buton is not working and the category button is also not working and the favourite button is not working"*

**Changes Implemented:**
- Diagnosed and fixed `.heritage-card` missing `position: relative;` in [main.css](static/css/main.css), which had allowed Bootstrap `.stretched-link::after` overlays to cover buttons above the card grid.
- Added `onchange="this.form.submit()"` on Category/Region/Sort filters in [list.html](templates/destinations/list.html) and made category badges clickable in [detail.html](templates/destinations/detail.html).

---

## 14. Production Security Hardening
**Prompt Summary:**
- *"add all the security features and security systems"*

**Changes Implemented:**
- Created [config/middleware.py](config/middleware.py) (`CSP`, `Permissions-Policy`) and [config/validators.py](config/validators.py) (Pillow image verification, allowed extensions, 5 MB cap).
- Hardened [config/settings.py](config/settings.py) (`HttpOnly`/`SameSite` cookies, `X-Frame-Options: DENY`, `nosniff`, `Referrer-Policy`, `CSRF_TRUSTED_ORIGINS`, automatic HTTPS/HSTS when `DEBUG=False`, `logs/security.log`).
- Added 5-attempt login brute-force rate limiting in [accounts/views.py](accounts/views.py), open-redirect validation in [destinations/views.py](destinations/views.py), custom `403`/`404`/`500` templates, and [config/tests_security.py](config/tests_security.py) (17/17 tests passing).

---

## 15. Natural Wonders & Waterfalls Expansion
**Prompt Summary:**
- *"ok all set now add some natural places like waterfall like kaluwaterfall with proper information and photos like these more locations add more"*

**Changes Implemented:**
- Added **Kalu Waterfall**, **Thoseghar Waterfalls**, **Randha Falls**, **Lingmala Waterfall**, **Amboli Waterfall**, **Vajrai Waterfall**, and **Sanjay Gandhi National Park** (total **30 destinations**, **13 districts**, **196 gallery photos**) with real Wikimedia Commons & Wikipedia photography and verified test coverage.

---

## 16. Vercel Deployment, Serverless Sessions & Mobile Responsiveness
**Prompt Summary:**
- *"why this error"* (Vercel `500 FUNCTION_INVOCATION_FAILED`), *"after clicking to add favourite it erdirect to login page"*, *"after favoriting the location it does not show in the profile"*, *"500 — Temporary Server Error at Ajanta caves"*, *"check all the error for mobile use"*

**Changes Implemented:**
- Added [vercel.json](vercel.json), `WhiteNoiseMiddleware`, `seed_db.sqlite3` `/tmp/db.sqlite3` bootstrap in [config/wsgi.py](config/wsgi.py), `IS_VERCEL` read-only safe logging & `.vercel.app` host/CSRF config in [config/settings.py](config/settings.py), and optimized `media/` (`16.60 MB`).
- Enabled `signed_cookies` sessions on Vercel and persisted Favorites & submitted Reviews in signed sessions across serverless instances; added `reviews:delete_by_destination` and regression test (`18/18` passing).
- Improved mobile responsiveness (horizontally swipeable `.heritage-tabs`, mobile dashboard sidebar `min-height: auto`, `flex-wrap` pagination).

---

## 17. Glassmorphism, Rich Dark Mode, Showcase Cards & Interactive Features
**Prompt Summary:**
- *"add setting section and init add a dark mode togglee"*, *"make our location card look like this"*, *"make website look to glassmorphism"*, *"integrate skeleton loading"*, *"make card more rectangle... strictly at 1/3"*, *"make website more responsive fast and unique"*, *"open google map locations"*, *"merge profile and setting button"*, *"add more articals at cultural hub"*, *"make all this and add more"*, *"5"* (Live Sunrise/Sunset)

**Changes Implemented:**
- Added **Rich Obsidian Heritage Dark Mode** (`[data-theme="dark"]`), `css.glass` glassmorphism (`rgba(255,255,255,0.22)`, `blur(6.5px)`, soft borders), and merged Profile + Settings into one unified navbar dropdown.
- Redesigned destination cards as `490px` rectangular full-bleed showcase cards with bottom 1/3 linear-blend scrim and skeleton shimmer loading.
- Added animated **Heritage Stats Strip**, **Discover by Region** pills, **Scroll Progress Bar**, **Back-to-Top** button, **Open in Google Maps & Get Directions** links, **Share** button, zero-dependency **Fullscreen Photo Lightbox** (with keyboard & mobile touch swipe), **Curated Itinerary Circuits**, **Print / Save PDF**, **9** Culture Hub articles with cover photos, **6** sample approved reviews, and **Live Weather + Sunrise/Sunset** badges via Open-Meteo API.
