from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.http import HttpResponse
from django.urls import include, path
from django.views.decorators.http import require_GET

from deutsche_yathras_app.sitemaps import (
    BlogSitemap,
    DestinationSitemap,
    StaticViewSitemap,
    TourPackageSitemap,
    DOMAIN,
)

sitemaps = {
    "static": StaticViewSitemap,
    "packages": TourPackageSitemap,
    "destinations": DestinationSitemap,
    "blogs": BlogSitemap,
}


@require_GET
def robots_txt(request):
    lines = [
        "User-agent: *",
        "Disallow: /django-admin/",
        "Disallow: /admin/",        # change/remove to match your custom admin URL
        "Disallow: /media/private/",  # optional, remove if unused
        "Allow: /",
        "",
        f"Sitemap: https://{DOMAIN}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


urlpatterns = [
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps},
         name="django.contrib.sitemaps.views.sitemap"),

    path("django-admin/", admin.site.urls),

    path("", include("deutsche_yathras_app.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "deutsche_yathras_app.views.custom_404"