"""
Management command: python manage.py seed_data
Seeds the database with demo products, categories, metals, testimonials & shop details.
Safe to run multiple times — uses get_or_create.
"""

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from shop.models import Category, ContactMessage, Metal, OpeningHour, Product, ShopDetails, Testimonial


class Command(BaseCommand):
    help = "Seed database with demo data for Pooja Jewellers"

    def handle(self, *args, **options):
        self.stdout.write(self.style.MIGRATE_HEADING("🌱 Seeding Pooja Jewellers demo data..."))

        self._seed_metals()
        self._seed_categories()
        self._seed_products()
        self._seed_testimonials()
        self._seed_shop()

        self.stdout.write(self.style.SUCCESS("✅ Seeding complete! Visit http://127.0.0.1:8000/"))

    # ──────────────────────────────────────────────────────────────────────────
    def _seed_metals(self):
        metals = [
            {"name": "Gold", "color_hex": "#D4AF37", "sort_order": 1},
            {"name": "Silver", "color_hex": "#C0C0C0", "sort_order": 2},
            {"name": "Platinum", "color_hex": "#E5E4E2", "sort_order": 3},
            {"name": "Diamond", "color_hex": "#B9F2FF", "sort_order": 4},
            {"name": "Rose Gold", "color_hex": "#B76E79", "sort_order": 5},
        ]
        for m in metals:
            obj, created = Metal.objects.get_or_create(
                slug=slugify(m["name"]),
                defaults={"name": m["name"], "color_hex": m["color_hex"], "sort_order": m["sort_order"]},
            )
            self.stdout.write(f"  {'Created' if created else 'Exists '} metal: {obj.name}")

    def _seed_categories(self):
        cats = [
            {"name": "Rings", "icon": "💍", "sort_order": 1},
            {"name": "Earrings", "icon": "🔮", "sort_order": 2},
            {"name": "Necklaces", "icon": "📿", "sort_order": 3},
            {"name": "Bangles", "icon": "⭕", "sort_order": 4},
            {"name": "Nose Rings", "icon": "✨", "sort_order": 5},
            {"name": "Bracelets", "icon": "🪬", "sort_order": 6},
            {"name": "Pendants", "icon": "🫧", "sort_order": 7},
            {"name": "Anklets", "icon": "🌟", "sort_order": 8},
        ]
        for c in cats:
            obj, created = Category.objects.get_or_create(
                slug=slugify(c["name"]),
                defaults={"name": c["name"], "icon": c["icon"], "sort_order": c["sort_order"]},
            )
            self.stdout.write(f"  {'Created' if created else 'Exists '} category: {obj.name}")

    def _seed_products(self):
        products_data = [
            # Gold Rings
            {"name": "Royal Solitaire Ring", "metal": "Gold", "category": "Rings",
             "price": 45000, "occasion": "wedding", "is_featured": True,
             "short_desc": "Elegant 22K gold ring with solitaire diamond",
             "desc": "A timeless 22K gold solitaire ring crafted with precision. The classic design suits every occasion, from weddings to anniversaries. Features a brilliant-cut diamond centre stone."},
            {"name": "Floral Gold Ring", "metal": "Gold", "category": "Rings",
             "price": 28000, "occasion": "festive", "is_featured": True,
             "short_desc": "Intricate floral pattern in 22K gold",
             "desc": "Inspired by nature's beauty, this floral gold ring features delicate petal motifs handcrafted by our artisans. Perfect for festivals and special occasions."},
            {"name": "Diamond Eternity Band", "metal": "Diamond", "category": "Rings",
             "price": 85000, "occasion": "wedding", "is_featured": True,
             "short_desc": "Full eternity band with channel-set diamonds",
             "desc": "Symbolise eternal love with this stunning eternity band. Channel-set diamonds all around the band create a continuous sparkle. Available in 18K white gold."},
            # Gold Necklaces
            {"name": "Kundan Bridal Necklace", "metal": "Gold", "category": "Necklaces",
             "price": 125000, "occasion": "wedding", "is_featured": True,
             "short_desc": "Traditional Kundan necklace with polki stones",
             "desc": "A magnificent Kundan bridal necklace set featuring polki diamonds and precious stones. Handcrafted by master artisans using centuries-old Rajasthani techniques. Comes with matching earrings."},
            {"name": "Gold Temple Necklace", "metal": "Gold", "category": "Necklaces",
             "price": 78000, "occasion": "festive", "is_featured": True,
             "short_desc": "South Indian temple jewellery in 22K gold",
             "desc": "A magnificent South Indian temple necklace featuring Goddess Lakshmi motifs and traditional patterns. Crafted in 22K gold, this piece is a heritage jewel to be treasured for generations."},
            {"name": "Layered Chain Necklace", "metal": "Gold", "category": "Necklaces",
             "price": 32000, "occasion": "daily", "is_featured": False,
             "short_desc": "Minimal layered chain in 18K gold",
             "desc": "A contemporary layered chain necklace for the modern woman. Three delicate chains at varying lengths create an effortless look. Perfect for daily wear."},
            # Earrings
            {"name": "Jhumka Earrings", "metal": "Gold", "category": "Earrings",
             "price": 18500, "occasion": "festive", "is_featured": True,
             "short_desc": "Classic gold jhumkas with pearl drops",
             "desc": "Traditional Indian jhumka earrings crafted in 22K gold with a single pearl drop. These timeless pieces complement both traditional and fusion outfits beautifully."},
            {"name": "Diamond Drop Earrings", "metal": "Diamond", "category": "Earrings",
             "price": 55000, "occasion": "party", "is_featured": True,
             "short_desc": "Brilliant cut diamond drop earrings",
             "desc": "Luxurious diamond drop earrings set in 18K white gold. Each earring features brilliant-cut diamonds in a cascading design that catches the light with every movement."},
            {"name": "Silver Oxidised Hoops", "metal": "Silver", "category": "Earrings",
             "price": 2800, "occasion": "daily", "is_featured": False,
             "short_desc": "Oxidised silver hoop earrings with tribal motifs",
             "desc": "Handcrafted oxidised silver hoop earrings featuring traditional tribal motifs. Lightweight and comfortable for all-day wear. Perfect with ethnic or boho outfits."},
            # Bangles
            {"name": "Bridal Bangle Set", "metal": "Gold", "category": "Bangles",
             "price": 95000, "occasion": "wedding", "is_featured": True,
             "short_desc": "22K gold bridal bangle set of 8 pieces",
             "desc": "A stunning bridal bangle set of 8 pieces crafted in 22K gold. Featuring intricate filigree work and traditional patterns, these bangles are a staple of every Indian wedding trousseau."},
            {"name": "Kada Gold Bangle", "metal": "Gold", "category": "Bangles",
             "price": 42000, "occasion": "festive", "is_featured": False,
             "short_desc": "Bold gold kada with stone inlay",
             "desc": "A bold and elegant gold kada featuring inlaid precious stones. The thick band with geometric patterns makes this a statement piece for festive occasions."},
            # Silver items
            {"name": "Silver Anklet Pair", "metal": "Silver", "category": "Anklets",
             "price": 3500, "occasion": "daily", "is_featured": False,
             "short_desc": "Delicate silver anklets with ghungroos",
             "desc": "Delicate pure silver anklets with tiny ghungroos (bells) that create a gentle musical sound with every step. A classic and timeless piece for everyday wear."},
            # Platinum
            {"name": "Platinum Love Band", "metal": "Platinum", "category": "Rings",
             "price": 68000, "occasion": "wedding", "is_featured": False,
             "short_desc": "His & hers platinum wedding bands",
             "desc": "A beautifully crafted pair of platinum wedding bands. The subtle brushed finish and polished edges represent the duality of love — rough and smooth, two halves of a whole."},
            # Nose rings
            {"name": "Gold Nath", "metal": "Gold", "category": "Nose Rings",
             "price": 8500, "occasion": "wedding", "is_featured": False,
             "short_desc": "Traditional bridal gold nath with pearls",
             "desc": "A traditional bridal nath crafted in 22K gold, adorned with freshwater pearls and ruby stones. An essential bridal accessory that completes the wedding look."},
            # Rose Gold
            {"name": "Rose Gold Tennis Bracelet", "metal": "Rose Gold", "category": "Bracelets",
             "price": 38000, "occasion": "party", "is_featured": True,
             "short_desc": "Rose gold bracelet with channel-set diamonds",
             "desc": "A stunning rose gold tennis bracelet featuring channel-set diamonds throughout. The warm rose gold tone complements all skin tones and adds a contemporary touch to any look."},
            # Pendants
            {"name": "Ganesh Gold Pendant", "metal": "Gold", "category": "Pendants",
             "price": 12000, "occasion": "festive", "is_featured": False,
             "short_desc": "22K gold Lord Ganesha pendant with chain",
             "desc": "An auspicious 22K gold pendant featuring Lord Ganesha in exquisite detail. Comes with a fine gold chain. Perfect for gifting on religious occasions and new beginnings."},
        ]

        for p in products_data:
            slug = slugify(p["name"])
            metal = Metal.objects.filter(name=p["metal"]).first()
            cat = Category.objects.filter(name=p["category"]).first()
            obj, created = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    "name": p["name"],
                    "price": p["price"],
                    "occasion": p["occasion"],
                    "is_featured": p["is_featured"],
                    "short_description": p["short_desc"],
                    "description": p["desc"],
                    "metal": metal,
                    "category": cat,
                },
            )
            self.stdout.write(f"  {'Created' if created else 'Exists '} product: {obj.name}")

    def _seed_testimonials(self):
        testimonials = [
            {"name": "Priya Sharma", "location": "Mumbai", "rating": 5,
             "message": "I bought my bridal set from Pooja Jewellers and it was absolutely stunning. The craftsmanship is unmatched and the staff was incredibly helpful. Will definitely recommend to all my friends!"},
            {"name": "Ravi Patel", "location": "Ahmedabad", "rating": 5,
             "message": "Excellent quality and fair pricing. My wife loved the Kundan necklace I gifted her for our anniversary. The gold purity is exactly as claimed. Trust worthy shop!"},
            {"name": "Anita Desai", "location": "Pune", "rating": 5,
             "message": "The jhumkas I purchased are exactly as shown online. Beautiful craftsmanship and they arrived safely. Customer service is top notch. Very happy customer!"},
            {"name": "Meera Krishnan", "location": "Chennai", "rating": 5,
             "message": "Been a loyal customer for 10+ years. Pooja Jewellers never disappoints. The temple necklace I bought last Diwali is still receiving compliments. A true heritage brand."},
            {"name": "Sunita Gupta", "location": "Delhi", "rating": 4,
             "message": "Great variety of traditional and modern designs. The bangles I bought for my daughter's wedding were perfect. Reasonable prices for the quality offered."},
            {"name": "Kavitha Nair", "location": "Bangalore", "rating": 5,
             "message": "The platinum bands we chose for our wedding are breathtaking. The engraving was done perfectly. Pooja Jewellers made our special day even more memorable."},
        ]
        for t in testimonials:
            obj, created = Testimonial.objects.get_or_create(
                customer_name=t["name"],
                defaults={
                    "location": t["location"],
                    "rating": t["rating"],
                    "message": t["message"],
                },
            )
            self.stdout.write(f"  {'Created' if created else 'Exists '} testimonial: {obj.customer_name}")

    def _seed_shop(self):
        if ShopDetails.objects.exists():
            self.stdout.write("  Exists  ShopDetails (skipping)")
            return

        shop = ShopDetails.objects.create(
            name="Pooja Jewellers",
            tagline="Timeless Elegance, Crafted with Love",
            description=(
                "Established in 1995, Pooja Jewellers has been the most trusted name in fine jewellery "
                "for over 28 years. We offer an exquisite range of gold, silver, platinum, and diamond "
                "jewellery crafted by skilled artisans with a passion for perfection. Every piece tells "
                "a story of heritage, craftsmanship, and love."
            ),
            since_year=1995,
            address="123, Gold Street, Jewellers Market, Mumbai – 400001, Maharashtra, India",
            phone="+91 98765 43210",
            whatsapp="919876543210",
            email="info@poojajewellers.com",
        )
        # Opening hours
        hours = [
            {"day_label": "Monday – Saturday", "open": "10:00", "close": "20:00", "order": 1},
            {"day_label": "Sunday", "open": "11:00", "close": "18:00", "order": 2},
        ]
        for h in hours:
            from datetime import time
            OpeningHour.objects.create(
                shop=shop,
                day_label=h["day_label"],
                open_time=time(*[int(x) for x in h["open"].split(":")]),
                close_time=time(*[int(x) for x in h["close"].split(":")]),
                sort_order=h["order"],
            )
        self.stdout.write(f"  Created  ShopDetails: {shop.name}")
