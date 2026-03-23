"""
Django Admin configuration for Pooja Jewellers.
Full control over all models.
"""

from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Category,
    ContactMessage,
    Gallery,
    Metal,
    OpeningHour,
    Product,
    ShopDetails,
    Testimonial,
)

# ─── Admin Site Branding ───────────────────────────────────────────────────────
admin.site.site_header = "Pooja Jewellers Admin"
admin.site.site_title = "Pooja Jewellers"
admin.site.index_title = "Shop Management Dashboard"


# ─── Category ─────────────────────────────────────────────────────────────────
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("icon", "name", "slug", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)
    ordering = ("sort_order",)
    fieldsets = (
        (None, {"fields": ("icon", "name", "slug", "image", "sort_order", "is_active")}),
        ("Description (English)", {"fields": ("description",)}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("name_hi", "description_hi"), "classes": ("collapse",)}),
    )


# ─── Metal ────────────────────────────────────────────────────────────────────
@admin.register(Metal)
class MetalAdmin(admin.ModelAdmin):
    list_display = ("name", "color_preview", "slug", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    prepopulated_fields = {"slug": ("name",)}
    fieldsets = (
        (None, {"fields": ("name", "slug", "color_hex", "sort_order", "is_active")}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("name_hi",), "classes": ("collapse",)}),
    )

    def color_preview(self, obj):
        return format_html(
            '<span style="background:{};width:20px;height:20px;display:inline-block;'
            'border-radius:50%;border:1px solid #ccc;"></span> {}',
            obj.color_hex,
            obj.color_hex,
        )
    color_preview.short_description = "Color"


# ─── Product ──────────────────────────────────────────────────────────────────
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("image_preview", "name", "category", "metal", "formatted_price", "is_featured", "is_active")
    list_editable = ("is_featured", "is_active")
    list_filter = ("category", "metal", "occasion", "is_featured", "is_active")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("image_preview",)
    fieldsets = (
        ("Basic Info", {"fields": ("name", "slug", "image", "image_preview", "price", "category", "metal", "occasion", "weight", "is_featured", "is_active")}),
        ("Description (English)", {"fields": ("description", "short_description")}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("name_hi", "description_hi", "short_description_hi"), "classes": ("collapse",)}),
    )

    def image_preview(self, obj):
        if obj.image_url:
            return format_html('<img src="{}" style="max-height:60px;border-radius:6px;" />', obj.image_url)
        return "—"
    image_preview.short_description = "Preview"


# ─── Shop Details ──────────────────────────────────────────────────────────────
class OpeningHourInline(admin.TabularInline):
    model = OpeningHour
    extra = 1
    ordering = ("sort_order",)


@admin.register(ShopDetails)
class ShopDetailsAdmin(admin.ModelAdmin):
    inlines = [OpeningHourInline]
    fieldsets = (
        ("Identity", {"fields": ("name", "logo", "tagline", "description", "since_year")}),
        ("Contact", {"fields": ("address", "phone", "whatsapp", "email")}),
        ("Map", {"fields": ("map_embed_url",)}),
        ("📊 Gold Prices", {"fields": ("gold_price_22k", "gold_price_24k", "gold_price_date", "gold_price_date_hi")}),
        ("🔗 Social Links", {"fields": ("social_instagram", "social_facebook", "social_youtube", "social_pinterest")}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("tagline_hi", "description_hi"), "classes": ("collapse",)}),
    )

    def has_add_permission(self, request):
        # Only allow one ShopDetails record
        return not ShopDetails.objects.exists()


# ─── Testimonial ──────────────────────────────────────────────────────────────
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("customer_name", "location", "rating", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    fieldsets = (
        (None, {"fields": ("customer_name", "location", "avatar", "rating", "message", "is_active", "sort_order")}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("message_hi",), "classes": ("collapse",)}),
    )


# ─── Gallery ──────────────────────────────────────────────────────────────────
@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ("image_preview", "title", "type", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    list_filter = ("type",)
    fieldsets = (
        (None, {"fields": ("image", "title", "type", "sort_order", "is_active")}),
        ("हिन्दी अनुवाद / Hindi Translation", {"fields": ("title_hi",), "classes": ("collapse",)}),
    )

    def image_preview(self, obj):
        if obj.image_url:
            return format_html('<img src="{}" style="max-height:60px;border-radius:6px;" />', obj.image_url)
        return "—"
    image_preview.short_description = "Preview"


# ─── Contact Messages ─────────────────────────────────────────────────────────
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "mobile", "email", "product", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "mobile", "email")
    readonly_fields = ("name", "mobile", "email", "product", "message", "created_at")
    list_editable = ("is_read",)
    ordering = ("-created_at",)
