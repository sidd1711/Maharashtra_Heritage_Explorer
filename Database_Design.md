# Database Design
## Maharashtra Heritage Explorer

---

## 1. Design Principles
- **Normalized Relational Schema:** Eliminates duplicate region, district, and category strings via foreign keys.
- **Auditability:** All primary domain models include `created_at` and `updated_at` timestamps.
- **Integrity:** Explicit `on_delete` behaviors, `UniqueConstraint`s, and model-level `clean()` / validator checks.
- **Performance:** Database indexes on frequently filtered/searched fields (`slug`, `is_featured`, `status`, `category`, `district`).

---

## 2. Entity-Relationship Overview

```text
User (Django Auth)
 ├── 1:1 ── UserProfile
 ├── 1:N ── TravelItinerary ── 1:N ── ItineraryDay ── 1:N ── ItineraryStop ── N:1 ── Destination
 ├── 1:N ── Favorite ── N:1 ── Destination
 └── 1:N ── DestinationReview ── N:1 ── Destination

Region ── 1:N ── District ── 1:N ── Destination
DestinationCategory ── 1:N ── Destination
Destination ── 1:N ── DestinationImage
```

---

## 3. Table / Model Specifications

### 3.1 `accounts.UserProfile`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `user` | OneToOneField(`auth.User`) | `on_delete=CASCADE`, `related_name='profile'` |
| `bio` | TextField | `blank=True` |
| `city` | CharField(100) | `blank=True` |
| `avatar` | ImageField | `upload_to='avatars/'`, `blank=True`, `null=True` |
| `created_at` | DateTimeField | `auto_now_add=True` |
| `updated_at` | DateTimeField | `auto_now=True` |

### 3.2 `destinations.Region`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `name` | CharField(100) | `unique=True` (e.g., Konkan, Western Maharashtra, Marathwada, Vidarbha, Khandesh) |
| `slug` | SlugField(120) | `unique=True`, indexed |
| `description` | TextField | `blank=True` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.3 `destinations.District`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `region` | ForeignKey(`Region`) | `on_delete=PROTECT`, `related_name='districts'` |
| `name` | CharField(100) | `unique=True` |
| `slug` | SlugField(120) | `unique=True`, indexed |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.4 `destinations.DestinationCategory`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `name` | CharField(100) | `unique=True` |
| `slug` | SlugField(120) | `unique=True`, indexed |
| `icon_class` | CharField(60) | Font Awesome class (e.g., `fa-solid fa-fort-awesome`) |
| `description` | TextField | `blank=True` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.5 `destinations.Destination`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `name` | CharField(200) | Indexed |
| `slug` | SlugField(220) | `unique=True`, indexed |
| `category` | ForeignKey(`DestinationCategory`) | `on_delete=PROTECT`, `related_name='destinations'` |
| `district` | ForeignKey(`District`) | `on_delete=PROTECT`, `related_name='destinations'` |
| `short_description` | CharField(350) | Summary for cards and map popups |
| `historical_background` | TextField | Verified historical context |
| `cultural_importance` | TextField | Cultural & architectural significance |
| `cover_image` | ImageField | `upload_to='destinations/covers/'`, `blank=True`, `null=True` |
| `latitude` | DecimalField(9, 6) | Validated `[-90, 90]` |
| `longitude` | DecimalField(9, 6) | Validated `[-180, 180]` |
| `visiting_hours` | CharField(200) | `blank=True` (UI displays `"Information not available"` if empty) |
| `entry_fee` | CharField(200) | `blank=True` (UI displays `"Information not available"` if empty) |
| `estimated_cost_inr` | PositiveIntegerField | `null=True, blank=True` (used only when verified) |
| `accessibility_info` | TextField | `blank=True` |
| `best_season` | CharField(150) | `blank=True` |
| `travel_tips` | TextField | `blank=True` |
| `nearby_attractions` | TextField | `blank=True` |
| `source_reference` | CharField(300) | `blank=True` |
| `is_featured` | BooleanField | `default=False`, indexed |
| `is_popular` | BooleanField | `default=False`, indexed |
| `views_count` | PositiveIntegerField | `default=0` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.6 `destinations.DestinationImage`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `destination` | ForeignKey(`Destination`) | `on_delete=CASCADE`, `related_name='images'` |
| `image` | ImageField | `upload_to='destinations/gallery/'` |
| `caption` | CharField(200) | `blank=True` |
| `alt_text` | CharField(200) | Accessibility alt text |
| `display_order` | PositiveSmallIntegerField | `default=0` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.7 `destinations.Favorite`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `user` | ForeignKey(`auth.User`) | `on_delete=CASCADE`, `related_name='favorites'` |
| `destination` | ForeignKey(`Destination`) | `on_delete=CASCADE`, `related_name='favorited_by'` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |
| **Constraint** | `UniqueConstraint(fields=['user', 'destination'])` | Prevents duplicate favorites |

### 3.8 `heritage.HeritageArticle`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `title` | CharField(220) | Article headline |
| `slug` | SlugField(240) | `unique=True`, indexed |
| `topic` | CharField(50) | Choices: `maratha_history`, `personalities`, `festivals`, `traditions`, `architecture`, `conservation`, `stories` |
| `summary` | CharField(350) | Card excerpt |
| `content` | TextField | Structured body |
| `cover_image` | ImageField | `upload_to='heritage/'`, `blank=True`, `null=True` |
| `references` | TextField | `blank=True` |
| `is_published` | BooleanField | `default=True`, indexed |
| `created_at` / `updated_at` | DateTimeField | Timestamps |

### 3.9 `itineraries.TravelItinerary`, `ItineraryDay`, `ItineraryStop`
- **`TravelItinerary`**: `id`, `user` (FK `User`), `title` (CharField 180), `description` (TextField, blank), `duration_days` (PositiveSmallIntegerField, default 1), `start_date` (DateField, null/blank), `created_at`, `updated_at`.
- **`ItineraryDay`**: `id`, `itinerary` (FK `TravelItinerary`, CASCADE, `related_name='days'`), `day_number` (PositiveSmallIntegerField), `title` (CharField 150, blank), `notes` (TextField, blank), `created_at`, `updated_at`. `UniqueConstraint(['itinerary', 'day_number'])`.
- **`ItineraryStop`**: `id`, `day` (FK `ItineraryDay`, CASCADE, `related_name='stops'`), `destination` (FK `Destination`, CASCADE), `stop_order` (PositiveSmallIntegerField), `notes` (CharField 250, blank), `created_at`, `updated_at`. Ordered by `stop_order`.

### 3.10 `reviews.DestinationReview`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `destination` | ForeignKey(`Destination`) | `on_delete=CASCADE`, `related_name='reviews'` |
| `user` | ForeignKey(`auth.User`) | `on_delete=CASCADE`, `related_name='reviews'` |
| `rating` | PositiveSmallIntegerField | Validated `1 <= rating <= 5` |
| `title` | CharField(150) | `blank=True` |
| `comment` | TextField | Review text |
| `status` | CharField(20) | Choices: `pending`, `approved`, `rejected`; default `pending`, indexed |
| `created_at` / `updated_at` | DateTimeField | Timestamps |
| **Constraint** | `UniqueConstraint(fields=['destination', 'user'])` | One review per user per destination |

### 3.11 `resources.VisitorResource`
| Field | Type | Constraints / Notes |
|---|---|---|
| `id` | BigAutoField (PK) | Auto-generated |
| `title` | CharField(200) | Resource title |
| `resource_type` | CharField(40) | Choices: `guideline`, `safety`, `responsible_tourism`, `transport`, `accommodation`, `official_link`, `emergency`, `faq` |
| `content` | TextField | Detailed guidance |
| `external_url` | URLField | `blank=True` |
| `contact_info` | CharField(150) | `blank=True` (for verified official helplines) |
| `display_order` | PositiveSmallIntegerField | `default=0` |
| `is_active` | BooleanField | `default=True` |
| `created_at` / `updated_at` | DateTimeField | Timestamps |
