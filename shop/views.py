"""
Views for Pooja Jewellers shop.
All views are function-based for simplicity and readability.
"""

import json

from django.contrib import messages
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Category, ContactMessage, Gallery, Metal, Product, ShopDetails, Testimonial


def home(request):
    """Home page — hero, featured categories, occasions, products, testimonials."""
    featured_products = Product.objects.filter(is_featured=True, is_active=True).select_related("category", "metal")[:8]
    categories = Category.objects.filter(is_active=True)
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    latest_products = Product.objects.filter(is_active=True).select_related("category", "metal")[:12]

    context = {
        "page_title": "Home",
        "featured_products": featured_products,
        "categories": categories,
        "testimonials": testimonials,
        "latest_products": latest_products,
        # Occasion filter buckets for "Shop by Occasion"
        "occasions": [
            {"key": "wedding", "label": "Wedding", "icon": "💒", "desc": "Bridal & groom jewellery"},
            {"key": "daily", "label": "Daily Wear", "icon": "☀️", "desc": "Light & comfortable"},
            {"key": "festive", "label": "Festive", "icon": "🪔", "desc": "Celebrate in style"},
            {"key": "party", "label": "Party", "icon": "✨", "desc": "Make a statement"},
        ],
    }
    return render(request, "shop/home.html", context)


def products(request):
    """Products listing page with filter support via query params (JS handles no-reload)."""
    qs = Product.objects.filter(is_active=True).select_related("category", "metal")

    # ── Filters ──────────────────────────────────────────────────────────────
    metal_slug = request.GET.get("metal", "")
    category_slug = request.GET.get("category", "")
    occasion = request.GET.get("occasion", "")
    search = request.GET.get("q", "").strip()

    if metal_slug:
        qs = qs.filter(metal__slug=metal_slug)
    if category_slug:
        qs = qs.filter(category__slug=category_slug)
    if occasion:
        qs = qs.filter(occasion=occasion)
    if search:
        qs = qs.filter(name__icontains=search)

    # ── Pagination ────────────────────────────────────────────────────────────
    paginator = Paginator(qs, 12)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.filter(is_active=True)
    metals = Metal.objects.filter(is_active=True)

    context = {
        "page_title": "Our Collection",
        "products": page_obj,
        "categories": categories,
        "metals": metals,
        "active_metal": metal_slug,
        "active_category": category_slug,
        "active_occasion": occasion,
        "search_query": search,
        "total_count": qs.count(),
        "occasions": [
            {"key": "wedding", "label": "Wedding"},
            {"key": "daily", "label": "Daily Wear"},
            {"key": "festive", "label": "Festive"},
            {"key": "party", "label": "Party"},
        ],
    }
    return render(request, "shop/products.html", context)


def category_view(request, slug):
    """Filter products by category — reuses products template."""
    category = get_object_or_404(Category, slug=slug, is_active=True)
    qs = Product.objects.filter(category=category, is_active=True).select_related("category", "metal")

    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get("page", 1))

    categories = Category.objects.filter(is_active=True)
    metals = Metal.objects.filter(is_active=True)

    context = {
        "page_title": f"{category.name} Collection",
        "products": page_obj,
        "categories": categories,
        "metals": metals,
        "active_category": slug,
        "active_metal": "",
        "current_category": category,
        "total_count": qs.count(),
    }
    return render(request, "shop/products.html", context)


def product_detail(request, slug):
    """Single product detail page + enquiry form."""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related = (
        Product.objects.filter(category=product.category, is_active=True)
        .exclude(pk=product.pk)
        .select_related("category", "metal")[:4]
    )
    context = {
        "page_title": product.name,
        "product": product,
        "related_products": related,
    }
    return render(request, "shop/product_detail.html", context)


def product_quick_view(request, slug):
    """AJAX endpoint — returns JSON data for quick-view modal."""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    data = {
        "id": product.pk,
        "name": product.name,
        "description": product.description,
        "short_description": product.short_description,
        "price": product.formatted_price,
        "category": product.category_name,
        "metal": product.metal_name,
        "weight": product.weight,
        "image": product.image_url,
        "slug": product.slug,
    }
    return JsonResponse(data)


def gallery(request):
    """Gallery / Lookbook page."""
    gallery_type = request.GET.get("type", "")
    qs = Gallery.objects.filter(is_active=True)
    if gallery_type:
        qs = qs.filter(type=gallery_type)

    context = {
        "page_title": "Gallery & Lookbook",
        "gallery_items": qs,
        "active_type": gallery_type,
        "type_choices": Gallery.TYPE_CHOICES,
    }
    return render(request, "shop/gallery.html", context)


def shop_details(request):
    """Shop information / About Us page."""
    shop = ShopDetails.objects.prefetch_related("hours").first()
    context = {
        "page_title": "About & Visit Us",
        "shop_obj": shop,
    }
    return render(request, "shop/shop_details.html", context)


def contact(request):
    """Contact / Enquiry form."""
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        mobile = request.POST.get("mobile", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        product_slug = request.POST.get("product_slug", "").strip()

        # Basic validation
        errors = {}
        if not name:
            errors["name"] = "Name is required."
        if not mobile or len(mobile) < 10:
            errors["mobile"] = "Valid mobile number is required."
        if not message:
            errors["message"] = "Message is required."

        if not errors:
            product_obj = None
            if product_slug:
                product_obj = Product.objects.filter(slug=product_slug).first()

            ContactMessage.objects.create(
                name=name,
                mobile=mobile,
                email=email,
                message=message,
                product=product_obj,
            )
            messages.success(request, "Thank you! We'll get back to you shortly. 🙏")
            return redirect("contact")

        enquiry_product = None
        if product_slug:
            enquiry_product = Product.objects.filter(slug=product_slug, is_active=True).select_related("category", "metal").first()

        context = {
            "page_title": "Contact Us",
            "errors": errors,
            "form_data": {"name": name, "mobile": mobile, "email": email, "message": message},
            "enquiry_product": enquiry_product,
            "product_slug": product_slug,
        }
        return render(request, "shop/contact.html", context)

    # Pre-load product if ?product=<slug> in GET params
    enquiry_product = None
    product_slug_get = request.GET.get("product", "").strip()
    if product_slug_get:
        enquiry_product = Product.objects.filter(slug=product_slug_get, is_active=True).select_related("category", "metal").first()

    context = {
        "page_title": "Contact Us",
        "enquiry_product": enquiry_product,
    }
    return render(request, "shop/contact.html", context)


def set_language(request):
    """Switch UI language and redirect back."""
    lang = request.GET.get('lang', 'en')
    if lang not in ('en', 'hi'):
        lang = 'en'
    request.session['lang'] = lang
    next_url = request.GET.get('next', '/')
    from django.http import HttpResponseRedirect
    return HttpResponseRedirect(next_url)
