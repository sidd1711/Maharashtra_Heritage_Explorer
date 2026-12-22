# Design System
## Maharashtra Heritage Explorer

---

## 1. Aesthetic Direction
A **premium tourism and cultural heritage editorial** aesthetic—combining the clarity of an international travel platform with the warmth and authority of a cultural publication. Clean whitespace, strong photographic storytelling, disciplined color usage, and zero visual clutter.

---

## 2. Color Palette

| Token | Name | Hex | Usage |
|---|---|---|---|
| `--color-indigo` | Deep Heritage Indigo | `#18243A` | Primary headers, navbar/footer surfaces, primary text accents |
| `--color-saffron` | Royal Saffron | `#D97732` | Primary CTAs, active highlights, key badges |
| `--color-gold` | Antique Gold | `#C6A15B` | Editorial dividers, subtle borders, star ratings, heritage accents |
| `--color-ivory` | Warm Ivory | `#F8F5EF` | Page background canvas, alternating editorial sections |
| `--color-charcoal` | Charcoal | `#252525` | Primary body copy |
| `--color-muted` | Muted Grey | `#747474` | Secondary captions, metadata, form helper text |
| `--color-white` | Pure White | `#FFFFFF` | Cards, elevated containers, input fields |

### Color Rules
- Maintain high contrast (WCAG AA minimum) on all text/background pairs.
- Avoid neon gradients, rainbow badges, or decorative glow effects.

---

## 3. Typography

| Role | Font Family | Weights | Scale |
|---|---|---|---|
| Headings (`h1`–`h4`, editorial titles) | `Playfair Display`, serif | 600, 700 | `h1`: 2.5rem–3.5rem; `h2`: 2rem; `h3`: 1.35rem |
| Body & UI (`p`, inputs, nav, tables) | `Inter`, sans-serif | 400, 500, 600 | Base: `16px` (`1rem`), line-height `1.65` |
| Supporting labels & badges | `Inter`, sans-serif | 500, 600 | `0.75rem`–`0.875rem`, subtle letter-spacing |

---

## 4. UI Components & Layout Standards
- **Navigation Bar:** Sticky/clean top bar in `#18243A` (or `#FFFFFF` with `#18243A` text & saffron active underline), brand mark + concise links (Destinations, Map, Itinerary Planner, Culture Hub, Visitor Info, Auth/Profile).
- **Hero Section:** Full-width Maharashtra heritage photography with subtle dark indigo scrim (`rgba(24, 36, 58, 0.58)`), `Playfair Display` headline *"Discover the Soul of Maharashtra."*, supporting subtitle, and integrated search bar + Explore CTA.
- **Destination Cards:** Pure white (`#FFFFFF`) surface, `14px` border-radius, `16:10` cover image with `object-fit: cover`, category pill, district/region label, title, 2-line excerpt, subtle elevation on hover (`translateY(-4px)`), and an interactive **hover-activated photo carousel** with indicator dots cycling through the destination's gallery photos.
- **Destination Detail Carousel:** Full-width `460px` desktop (`280px` mobile) Bootstrap 5 carousel with dark indigo gradient caption overlay, prev/next controls, and slide indicators above the topic tabs.
- **Buttons:**
  - Primary: `#D97732` background, `#FFFFFF` text, `8px` radius.
  - Secondary / Outline: `1px solid #18243A`, `#18243A` text.
  - Accent / Gold: `#C6A15B` for editorial tags/links.
- **Icons:** Font Awesome 6 icons only. Never use emojis as UI icons.
- **Empty, Loading & Error States:** Dedicated clean cards with actionable guidance when filters return zero results or user lists are empty.
- **Admin Dashboard UI:** Separate `base_dashboard.html` with collapsible left sidebar (`#18243A`), top bar, KPI summary cards, responsive tables, and Chart.js canvases.
