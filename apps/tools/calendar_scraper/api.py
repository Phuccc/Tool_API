from __future__ import annotations

from dataclasses import asdict
from datetime import date
from typing import List

from ninja import Query, Router
from ninja.errors import HttpError

from .schemas import CalendarFilters, EconomicEventSchema
from .services import CalendarFetchOptions, fetch_events

router = Router(tags=["Economic Calendar"])


@router.get("events", response=List[EconomicEventSchema])
def list_events(request, filters: Query[CalendarFilters]) -> List[EconomicEventSchema]:
    date_from = filters.date_from or date.today()
    date_to = filters.date_to or date_from
    if date_to < date_from:
        raise HttpError(400, "date_to must be greater than or equal to date_from")

    options = CalendarFetchOptions(
        date_from=date_from,
        date_to=date_to,
        skip_holidays=True,
    )
    events = fetch_events(options)
    return [EconomicEventSchema(**asdict(event)) for event in events]
