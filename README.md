# Pooja Jewellers — Django Web Application

A premium, fully responsive jewellery shop website built with Django + Tailwind CSS.

---

## 🚀 Quick Start (Local Development)

```bash
# 1. Navigate to project
cd JwelleryShop

# 2. Activate virtual environment
source venv/bin/activate         # macOS / Linux
# OR
venv\Scripts\activate            # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Seed demo data (products, categories, testimonials)
python manage.py seed_data

# 6. Create admin user
python manage.py createsuperuser

# 7. Start development server
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**
Admin: **http://127.0.0.1:8000/admin/** (username: admin, password: admin123)

---

## 📁 Project Structure

```
JwelleryShop/
├── JwelleryShop/
│   ├── settings.py          ← All config including business values
│   ├── urls.py
│   └── wsgi.py
├── shop/
│   ├── models.py            ← Category, Metal, Product, ShopDetails, etc.
│   ├── views.py             ← All page views + AJAX quick-view
│   ├── urls.py              ← URL routing
│   ├── admin.py             ← Full admin setup
│   ├── context_processors.py← Global template context
│   └── management/commands/
│       └── seed_data.py     ← Demo data seeder
├── templates/
│   ├── base.html            ← Navbar, Footer, Modals, FABs
│   └── shop/
│       ├── home.html
│       ├── products.html
│       ├── product_detail.html
│       ├── gallery.html
│       ├── shop_details.html
│       ├── contact.html
│       └── partials/
│           └── product_card.html  ← Reusable product card
├── static/
│   ├── css/custom.css       ← All custom styles
│   ├── js/
│   │   ├── main.js          ← Dark mode, navbar, scroll reveal
│   │   ├── filters.js       ← Live client-side product filtering
│   │   ├── wishlist.js      ← localStorage wishlist
│   │   └── modal.js         ← Quick view AJAX modal
│   └── images/              ← Place hero-bg.mp4 & static images here
├── media/                   ← Uploaded images (admin-managed)
├── db.sqlite3               ← SQLite database
└── requirements.txt
```

---

## ⚙️ Configuration — Easy Value Changes

All business config lives in `JwelleryShop/settings.py`:

```python
SHOP_NAME     = "Pooja Jewellers"
SHOP_TAGLINE  = "Timeless Elegance, Crafted with Love"
SHOP_PHONE    = "+91 98765 43210"
SHOP_WHATSAPP = "919876543210"      # For wa.me link
SHOP_EMAIL    = "info@poojajewellers.com"
SHOP_ADDRESS  = "123, Gold Street..."
SHOP_MAP_EMBED = "https://maps.google.com/..."  # Your Google Maps embed URL

GOLD_PRICE_22K = "₹6,450 / gram"   # Update daily or connect to price API
GOLD_PRICE_24K = "₹7,020 / gram"
GOLD_PRICE_DATE = "20 March 2026"

SOCIAL_LINKS = {
    "instagram": "https://instagram.com/...",
    "facebook": "https://facebook.com/...",
    ...
}
```

---

## 🎬 Adding a Hero Video

Place a video file in `static/images/` named `hero-bg.mp4`.
**Recommended**: 10–30 second looping jewellery/luxury lifestyle clip, 720p.

If no video is available, add a static hero image and update `templates/shop/home.html`:
```html
<!-- Replace the <video> tag with: -->
<img src="{% static 'images/hero-bg.jpg' %}" class="absolute inset-0 w-full h-full object-cover" />
```

---

## 🖼️ Adding Products & Gallery Images

1. Go to **http://127.0.0.1:8000/admin/**
2. Navigate to **Shop → Products** → Add/Edit products with images
3. Navigate to **Shop → Gallery Images** → Upload gallery photos
4. All uploads are stored in `/media/` directory

---

## 📊 URL Routes

| URL | Page |
|-----|------|
| `/` | Home |
| `/products/` | Product listing with filters |
| `/products/<slug>/` | Product detail |
| `/category/<slug>/` | Products by category |
| `/gallery/` | Gallery & Lookbook |
| `/shop/` | About / Shop details |
| `/contact/` | Contact & Enquiry form |
| `/api/quick-view/<slug>/` | AJAX quick view data |
| `/admin/` | Django admin |

---

## 🌐 Production Deployment (Render / Railway / VPS)

### Environment Variables
```bash
DEBUG=False
SECRET_KEY=your-secure-random-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
```

### Collect Static Files
```bash
python manage.py collectstatic --noinput
```

### Using Gunicorn
```bash
pip install gunicorn
gunicorn JwelleryShop.wsgi:application --bind 0.0.0.0:8000
```

### Procfile (for Heroku/Render)
```
web: gunicorn JwelleryShop.wsgi:application --bind 0.0.0.0:$PORT
release: python manage.py migrate
```

---

## ✅ Features Checklist

- [x] Home page with video hero, categories, occasions, products, testimonials
- [x] Products page with live filtering (no page reload)
- [x] Quick View modal (AJAX)
- [x] Product detail page with image zoom
- [x] Gallery / Lookbook with lightbox
- [x] Contact / Enquiry form (saved to DB)
- [x] Shop details / About page with Google Maps
- [x] Dark / Light mode toggle
- [x] WhatsApp + Call floating buttons
- [x] Wishlist with localStorage (no login)
- [x] Gold price ticker
- [x] Fully responsive (mobile-first)
- [x] SEO: meta tags, Open Graph, JSON-LD
- [x] Django Admin with image previews
- [x] BIS/trust badges
- [x] Smooth scroll reveal animations

---

## 🔧 Admin Credentials (Development)

- **URL**: http://127.0.0.1:8000/admin/
- **Username**: admin
- **Password**: admin123

> ⚠️ Change these before deploying to production!
