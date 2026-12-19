from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("extras/", include("extras.urls")),
    path("", include("core.urls")),
]