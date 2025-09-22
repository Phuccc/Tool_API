from __future__ import annotations

from ninja import NinjaAPI

from .calendar_scraper.api import router as calendar_router

api = NinjaAPI(title="Tools API", urls_namespace="tools-api")
api.add_router("calendar/", calendar_router)
