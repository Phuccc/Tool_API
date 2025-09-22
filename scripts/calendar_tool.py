"""Command line interface for the calendar scraper tool."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict
from datetime import date, datetime
from typing import Iterable, List, Optional

from apps.tools.calendar_scraper.services import (
    CalendarFetchOptions,
    EconomicEvent,
    ensure_utf8_stdout,
    fetch_events,
)


def parse_args(argv: Optional[Iterable[str]] = None) -> argparse.Namespace:
    today = date.today().strftime("%Y-%m-%d")
    parser = argparse.ArgumentParser(
        description="Fetch the economic calendar from Investing.com (Vietnamese locale) and export as JSON or CSV.",
    )
    parser.add_argument("--date-from", default=today, help="Start date (YYYY-MM-DD), defaults to today")
    parser.add_argument("--date-to", default=today, help="End date (YYYY-MM-DD), defaults to same as start date")
    parser.add_argument(
        "--time-zone",
        default="110",
        help="Investing.com time zone code (default 110 - Asia/Ho_Chi_Minh)",
    )
    parser.add_argument(
        "--time-filter",
        default="timeRemain",
        choices=["timeRemain", "timeOnly", "excludePassed"],
        help="Investing.com time filter (default: timeRemain)",
    )
    parser.add_argument(
        "--importance",
        nargs="*",
        type=int,
        choices=[1, 2, 3],
        help="Filter by importance level (1-3). Leave blank for all levels.",
    )
    parser.add_argument(
        "--countries",
        nargs="*",
        help="List of Investing.com country IDs. Leave blank to include all countries.",
    )
    parser.add_argument(
        "--format",
        default="json",
        choices=["json", "csv"],
        help="Output format (default: json)",
    )
    parser.add_argument(
        "--skip-holidays",
        action="store_true",
        help="Exclude entries categorised as holidays.",
    )
    parser.add_argument(
        "--output",
        help="Optional path to save the output. Defaults to stdout.",
    )
    return parser.parse_args(argv)


def validate_date(value: str) -> datetime:
    try:
        return datetime.strptime(value, "%Y-%m-%d")
    except ValueError as exc:
        raise SystemExit(f"Invalid date: {value}. Expected format YYYY-MM-DD") from exc


def build_options(args: argparse.Namespace) -> CalendarFetchOptions:
    start = validate_date(args.date_from)
    end = validate_date(args.date_to)
    if end < start:
        raise SystemExit("date-to must be greater than or equal to date-from")

    return CalendarFetchOptions(
        date_from=start.date(),
        date_to=end.date(),
        time_zone=args.time_zone,
        time_filter=args.time_filter,
        importance=args.importance or None,
        countries=args.countries or None,
        skip_holidays=args.skip_holidays,
    )


def output_json(events: List[EconomicEvent], output_path: Optional[str] = None) -> None:
    payload = [asdict(event) for event in events]
    if output_path:
        with open(output_path, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
    else:
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")


def output_csv(events: List[EconomicEvent], output_path: Optional[str] = None) -> None:
    fieldnames = list(asdict(events[0]).keys()) if events else [
        "date",
        "time",
        "all_day",
        "country",
        "country_code",
        "currency",
        "importance",
        "title",
        "actual",
        "forecast",
        "previous",
        "source_url",
        "event_id",
        "event_datetime",
        "category",
    ]
    handle = sys.stdout
    close_handle = False
    if output_path:
        handle = open(output_path, "w", encoding="utf-8", newline="")
        close_handle = True
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    try:
        writer.writeheader()
        for event in events:
            writer.writerow(asdict(event))
    finally:
        if close_handle:
            handle.close()


def main(argv: Optional[Iterable[str]] = None) -> None:
    ensure_utf8_stdout()
    args = parse_args(argv)
    options = build_options(args)
    events = fetch_events(options)
    if args.format == "json":
        output_json(events, args.output)
    else:
        output_csv(events, args.output)


if __name__ == "__main__":
    main()
