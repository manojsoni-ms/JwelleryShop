"""
Models for Pooja Jewellers shop.
All models are admin-manageable via Django Admin.
"""

from django.db import models

from .middleware import get_current_language


class Category(models.Model):
    """Jewellery categories: Rings, Earrings, Necklaces, Bangles, etc."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    icon = models.CharField(max_length=10, default="💍", help_text="Emoji icon for the category")
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0, help_text="Lower = shown first")
    is_active = models.BooleanField(default=True)
    name_hi = models.CharField(max_length=100, blank=True, verbose_name="Name (Hindi)")
    description_hi = models.TextField(blank=True, verbose_name="Description (Hindi)")

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

    @property
    def display_name(self):
        if get_current_language() == 'hi' and self.name_hi:
            return self.name_hi
        return self.name

    @property
    def display_description(self):
        if get_current_language() == 'hi' and self.description_hi:
            return self.description_hi
        return self.description


class Metal(models.Model):
    """Metal types: Gold, Silver, Platinum, Diamond."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    color_hex = models.CharField(
        max_length=7, default="#D4AF37", help_text="Hex color for UI badge (e.g. #D4AF37)"
    )
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    name_hi = models.CharField(max_length=100, blank=True, verbose_name="Name (Hindi)")

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

    @property
    def display_name(self):
        if get_current_language() == 'hi' and self.name_hi:
            return self.name_hi
        return self.name


class Product(models.Model):
    """Individual jewellery product."""

    OCCASION_CHOICES = [
        ("wedding", "Wedding"),
        ("daily", "Daily Wear"),
        ("festive", "Festive"),
        ("party", "Party"),
        ("office", "Office"),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    description = models.TextField()
    short_description = models.CharField(max_length=255, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name="products")
    metal = models.ForeignKey(Metal, on_delete=models.SET_NULL, null=True, related_name="products")
    occasion = models.CharField(max_length=20, choices=OCCASION_CHOICES, blank=True)
    weight = models.CharField(max_length=50, blank=True, help_text="e.g. 5.2g")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    name_hi = models.CharField(max_length=200, blank=True, verbose_name="Name (Hindi)")
    description_hi = models.TextField(blank=True, verbose_name="Description (Hindi)")
    short_description_hi = models.CharField(max_length=255, blank=True, verbose_name="Short Description (Hindi)")

    class Meta:
        ordering = ["-is_featured", "-created_at"]

    def __str__(self):
        return self.name

    @property
    def formatted_price(self):
        return f"₹{self.price:,.0f}"

    @property
    def image_url(self):
        """Safe image URL — returns empty string if no image is set."""
        if self.image and self.image.name:
            return self.image.url
        return ""

    @property
    def display_name(self):
        if get_current_language() == 'hi' and self.name_hi:
            return self.name_hi
        return self.name

    @property
    def display_description(self):
        if get_current_language() == 'hi' and self.description_hi:
            return self.description_hi
        return self.description

    @property
    def display_short_description(self):
        if get_current_language() == 'hi' and self.short_description_hi:
            return self.short_description_hi
        return self.short_description

    @property
    def category_name(self):
        return self.category.display_name if self.category else ""

    @property
    def metal_name(self):
        return self.metal.display_name if self.metal else ""


class ShopDetails(models.Model):
    """
    Singleton model — only one row expected.
    All shop info editable from admin.
    """

    name = models.CharField(max_length=200, default="Pooja Jewellers")
    logo = models.ImageField(upload_to="shop/", blank=True, null=True)
    tagline = models.CharField(max_length=255, default="Timeless Elegance, Crafted with Love")
    description = models.TextField(blank=True)
    since_year = models.PositiveIntegerField(default=1995, help_text="Year established")
    address = models.TextField()
    phone = models.CharField(max_length=20)
    whatsapp = models.CharField(max_length=20, blank=True, help_text="Number only, no spaces (for wa.me link)")
    email = models.EmailField()
    map_embed_url = models.TextField(blank=True, help_text="Google Maps embed iframe src URL")

    # ── Gold prices (updated by admin) ──────────────────────────────────
    gold_price_22k = models.CharField(max_length=50, default="₹6,450 / gram", verbose_name="Gold Price 22K")
    gold_price_24k = models.CharField(max_length=50, default="₹7,020 / gram", verbose_name="Gold Price 24K")
    gold_price_date = models.CharField(max_length=100, default="20 March 2026", verbose_name="Gold Price Date")
    gold_price_date_hi = models.CharField(max_length=100, blank=True, verbose_name="Gold Price Date (Hindi)", help_text="e.g. 20 मार्च 2026")

    # ── Social links ─────────────────────────────────────────────────────
    social_instagram = models.URLField(blank=True, verbose_name="Instagram URL")
    social_facebook = models.URLField(blank=True, verbose_name="Facebook URL")
    social_youtube = models.URLField(blank=True, verbose_name="YouTube URL")
    social_pinterest = models.URLField(blank=True, verbose_name="Pinterest URL")

    # ── Hindi translations ───────────────────────────────────────────────
    tagline_hi = models.CharField(max_length=255, blank=True, verbose_name="Tagline (Hindi)")
    description_hi = models.TextField(blank=True, verbose_name="Description (Hindi)")

    class Meta:
        verbose_name = "Shop Details"
        verbose_name_plural = "Shop Details"

    def __str__(self):
        return self.name

    @property
    def display_tagline(self):
        if get_current_language() == 'hi' and self.tagline_hi:
            return self.tagline_hi
        return self.tagline

    @property
    def display_description(self):
        if get_current_language() == 'hi' and self.description_hi:
            return self.description_hi
        return self.description

    @property
    def display_gold_price_date(self):
        if get_current_language() == 'hi' and self.gold_price_date_hi:
            return self.gold_price_date_hi
        return self.gold_price_date

    @property
    def social_links(self):
        """Return social links dict (same shape as the old settings.SOCIAL_LINKS)."""
        return {
            'instagram': self.social_instagram,
            'facebook':  self.social_facebook,
            'youtube':   self.social_youtube,
            'pinterest': self.social_pinterest,
        }


class OpeningHour(models.Model):
    """Shop opening hours — multiple rows for different days."""

    shop = models.ForeignKey(ShopDetails, on_delete=models.CASCADE, related_name="hours")
    day_label = models.CharField(max_length=50, help_text="e.g. Monday – Saturday")
    open_time = models.TimeField()
    close_time = models.TimeField()
    is_closed = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order"]

    def __str__(self):
        if self.is_closed:
            return f"{self.day_label}: Closed"
        return f"{self.day_label}: {self.open_time.strftime('%I:%M %p')} – {self.close_time.strftime('%I:%M %p')}"


class Testimonial(models.Model):
    """Customer testimonials shown on home page."""

    customer_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)
    avatar = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    message = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5, help_text="1–5 stars")
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    message_hi = models.TextField(blank=True, verbose_name="Message (Hindi)")

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return f"{self.customer_name} ({self.rating}★)"

    @property
    def star_range(self):
        return range(self.rating)

    @property
    def empty_star_range(self):
        return range(5 - self.rating)

    @property
    def display_message(self):
        if get_current_language() == 'hi' and self.message_hi:
            return self.message_hi
        return self.message


class Gallery(models.Model):
    """Gallery / Lookbook images."""

    TYPE_CHOICES = [
        ("product", "Product Shot"),
        ("lifestyle", "Lifestyle / Model"),
        ("store", "Store / Interior"),
        ("event", "Event"),
    ]

    image = models.ImageField(upload_to="gallery/")
    title = models.CharField(max_length=200, blank=True)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="product")
    sort_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    title_hi = models.CharField(max_length=200, blank=True, verbose_name="Title (Hindi)")

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ["sort_order", "-id"]

    @property
    def image_url(self):
        if self.image and self.image.name:
            return self.image.url
        return ""

    def __str__(self):
        return self.title or f"Gallery #{self.pk}"

    @property
    def display_title(self):
        if get_current_language() == 'hi' and self.title_hi:
            return self.title_hi
        return self.title


class ContactMessage(models.Model):
    """Enquiry / contact form submissions."""

    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    product = models.ForeignKey(
        Product, on_delete=models.SET_NULL, null=True, blank=True, help_text="Product enquired about (if any)"
    )
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.name} – {self.mobile} ({self.created_at.strftime('%d %b %Y')})"
