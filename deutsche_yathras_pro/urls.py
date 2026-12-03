from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.urls import include, path, re_path
from django.views.decorators.http import require_GET
from django.views.static import serve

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

def health_check(request):
    return JsonResponse({
        "status": "ok",
        "message": "Dream Casa is running successfully"
    })


urlpatterns = [
    path("health/", health_check, name="health_check"),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps},
         name="django.contrib.sitemaps.views.sitemap"),

    # Serve uploaded media files even when DEBUG = False
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),

    #path("django-admin/", admin.site.urls),

    path("", include("deutsche_yathras_app.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "deutsche_yathras_app.views.custom_404"