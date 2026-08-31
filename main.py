"""Command-line entry point for scraping and independent data analysis."""

from __future__ import annotations

import argparse
from pathlib import Path

from analysis.reporting import write_report
from analysis.statistics import count_technologies
from config import (
    DATA_DIR,
    DEFAULT_DELAY_SECONDS,
    DEFAULT_VACANCY_LIMIT,
    EXPERIENCE_LEVELS,
    RESULTS_DIR,
    TECHNOLOGIES,
)
from scraper.dou import DouScraper
from scraper.storage import load_vacancies, save_vacancies


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Analyze technologies mentioned in public DOU Python vacancies."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    scrape_parser = subparsers.add_parser("scrape", help="Save raw vacancies")
    _add_scrape_arguments(scrape_parser)

    analyze_parser = subparsers.add_parser(
        "analyze", help="Analyze an existing JSON snapshot"
    )
    analyze_parser.add_argument("snapshot", type=Path)

    run_parser = subparsers.add_parser("run", help="Scrape and analyze")
    _add_scrape_arguments(run_parser)
    return parser


def _add_scrape_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--experience",
        choices=EXPERIENCE_LEVELS,
        default="1-3",
        help="DOU experience filter (default: 1-3)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=DEFAULT_VACANCY_LIMIT,
        help=f"maximum vacancy descriptions (default: {DEFAULT_VACANCY_LIMIT})",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=DEFAULT_DELAY_SECONDS,
        help=f"delay between detail requests (default: {DEFAULT_DELAY_SECONDS}s)",
    )


def scrape(experience: str, limit: int, delay: float) -> Path:
    vacancies = DouScraper(delay_seconds=delay).scrape(experience, limit)
    path = save_vacancies(vacancies, DATA_DIR)
    print(f"Saved {len(vacancies)} vacancies to {path}")
    return path


def analyze(snapshot: Path) -> tuple[Path, Path]:
    metadata, vacancies = load_vacancies(snapshot)
    results = count_technologies(vacancies, TECHNOLOGIES)
    csv_path, chart_path = write_report(
        results=results,
        output_dir=RESULTS_DIR,
        captured_at=metadata["captured_at"],
        experience=metadata["experience"],
        total_vacancies=len(vacancies),
    )
    print(f"Saved report to {csv_path}")
    print(f"Saved chart to {chart_path}")
    return csv_path, chart_path


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "scrape":
        scrape(args.experience, args.limit, args.delay)
    elif args.command == "analyze":
        analyze(args.snapshot)
    else:
        analyze(scrape(args.experience, args.limit, args.delay))


if __name__ == "__main__":
    main()
