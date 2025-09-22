"""Project URL configuration."""
from __future__ import annotations

from django.contrib import admin
from django.urls import path

from apps.tools.api import api as tools_api

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/tools/", tools_api.urls),
]

