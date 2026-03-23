"""
Global context processor — injects shop details & categories into every template.
All values are served from the ShopDetails DB record; settings.py values are
used only as a last-resort fallback if the DB record doesn't exist yet.
"""

from django.conf import settings

from .models import Category, Metal, ShopDetails
from .translations import get_translations

AVAILABLE_LANGUAGES = [
    ('en', 'EN'),
    ('hi', 'हि'),
]


def global_context(request):
    try:
        shop = ShopDetails.objects.prefetch_related("hours").first()
    except Exception:
        shop = None

    categories = Category.objects.filter(is_active=True)
    metals     = Metal.objects.filter(is_active=True)

    lang = request.session.get('lang', 'en')
    if lang not in ('en', 'hi'):
        lang = 'en'

    # ── Prefer DB values; fall back to settings ──────────────────────────
    if shop:
        shop_name      = shop.name
        shop_tagline   = shop.display_tagline
        shop_phone     = shop.phone
        shop_whatsapp  = shop.whatsapp
        shop_email     = shop.email
        shop_address   = shop.address
        shop_map_embed = shop.map_embed_url
        gold_22k       = shop.gold_price_22k
        gold_24k       = shop.gold_price_24k
        gold_date      = shop.display_gold_price_date
        social_links   = shop.social_links

        # Build SHOP_HOURS from OpeningHour rows (same shape templates expect)
        shop_hours = []
        for h in shop.hours.all():
            if h.is_closed:
                time_str = "Closed" if lang == 'en' else "बंद"
            else:
                time_str = f"{h.open_time.strftime('%-I:%M %p')} – {h.close_time.strftime('%-I:%M %p')}"
            shop_hours.append({"day": h.day_label, "time": time_str})
        # Fallback to settings hours if no DB rows exist yet
        if not shop_hours:
            shop_hours = getattr(settings, 'SHOP_HOURS', [])
    else:
        shop_name      = getattr(settings, 'SHOP_NAME', '')
        shop_tagline   = getattr(settings, 'SHOP_TAGLINE', '')
        shop_phone     = getattr(settings, 'SHOP_PHONE', '')
        shop_whatsapp  = getattr(settings, 'SHOP_WHATSAPP', '')
        shop_email     = getattr(settings, 'SHOP_EMAIL', '')
        shop_address   = getattr(settings, 'SHOP_ADDRESS', '')
        shop_map_embed = getattr(settings, 'SHOP_MAP_EMBED', '')
        gold_22k       = getattr(settings, 'GOLD_PRICE_22K', '')
        gold_24k       = getattr(settings, 'GOLD_PRICE_24K', '')
        gold_date      = getattr(settings, 'GOLD_PRICE_DATE', '')
        social_links   = getattr(settings, 'SOCIAL_LINKS', {})
        shop_hours     = getattr(settings, 'SHOP_HOURS', [])

    return {
        "shop":          shop,
        "nav_categories": categories,
        "all_metals":    metals,
        # Shop info
        "SHOP_NAME":     shop_name,
        "SHOP_TAGLINE":  shop_tagline,
        "SHOP_PHONE":    shop_phone,
        "SHOP_WHATSAPP": shop_whatsapp,
        "SHOP_EMAIL":    shop_email,
        "SHOP_ADDRESS":  shop_address,
        "SHOP_HOURS":    shop_hours,
        "SHOP_MAP_EMBED": shop_map_embed,
        "SOCIAL_LINKS":  social_links,
        # Gold prices
        "GOLD_PRICE_22K":  gold_22k,
        "GOLD_PRICE_24K":  gold_24k,
        "GOLD_PRICE_DATE": gold_date,
        # Language
        "t":                   get_translations(lang),
        "lang":                lang,
        "available_languages": AVAILABLE_LANGUAGES,
    }
