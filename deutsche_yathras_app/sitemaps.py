"""
sitemaps.py  (place next to models.py in your app)

Sitemap classes for the Deutsche Yathras website.
URL paths are hardcoded, so no URL names are needed.
"""
from django.contrib.sitemaps import Sitemap

from .models import Blog, Destination, TourPackage

DOMAIN = "deutscheyathras.com"  # no https://, no trailing slash  # <-- change to your real domain (no https://, no trailing slash)


class DeutscheYathrasSitemap(Sitemap):
    """Base sitemap class"""
    protocol = "https"

    def get_domain(self, site=None):
        return DOMAIN


# --------- Static Pages ---------
class StaticViewSitemap(DeutscheYathrasSitemap):
    priority = 0.6
    changefreq = "weekly"

    def items(self):
        return [
            "/",
            "/about/",
            "/packages/",
            "/destinations/",
            "/gallery/",
            "/blogs/",
            "/contact/",
        ]

    def location(self, item):
        return item


# --------- Tour Packages ---------
class TourPackageSitemap(DeutscheYathrasSitemap):
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return TourPackage.objects.all()

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return f"/packages/{obj.slug}/"


# --------- Destinations ---------
class DestinationSitemap(DeutscheYathrasSitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Destination.objects.all()

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return f"/destinations/{obj.slug}/"


# --------- Blog ---------
class BlogSitemap(DeutscheYathrasSitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Blog.objects.all()

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return f"/blogs/{obj.slug}/"