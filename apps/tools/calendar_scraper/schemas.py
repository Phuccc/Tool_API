from __future__ import annotations

from datetime import date
from typing import Optional

from ninja import Schema
from pydantic import Field


class CalendarFilters(Schema):
    date_from: Optional[date] = Field(
        None,
        example="2025-09-22",
    )
    date_to: Optional[date] = Field(
        None,
        example="2025-09-25",
    )


class EconomicEventSchema(Schema):
    date: str
    time: Optional[str]
    all_day: bool
    country: Optional[str]
    country_code: Optional[str]
    currency: Optional[str]
    importance: Optional[int]
    title: str
    actual: Optional[str]
    forecast: Optional[str]
    previous: Optional[str]
    source_url: Optional[str]
    event_id: Optional[str]
    event_datetime: Optional[str]
    category: str
