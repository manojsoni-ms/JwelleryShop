"""
URL patterns for the shop app.
All routes follow the spec:
  /             → home
  /products     → products listing
  /category/<slug>  → filtered by category
  /products/<slug>  → product detail
  /gallery      → gallery / lookbook
  /shop         → shop details / about
  /contact      → enquiry form
  /api/quick-view/<slug>  → AJAX quick view data
"""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.products, name="products"),
    path("category/<slug:slug>/", views.category_view, name="category"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"),
    path("gallery/", views.gallery, name="gallery"),
    path("shop/", views.shop_details, name="shop_details"),
    path("contact/", views.contact, name="contact"),
    # AJAX endpoint for quick view modal
    path("api/quick-view/<slug:slug>/", views.product_quick_view, name="quick_view"),
    # Language switcher
    path("set-language/", views.set_language, name="set_language"),
]
