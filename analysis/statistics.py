"""Count configured technology mentions across vacancy descriptions."""

from __future__ import annotations

import re
from dataclasses import dataclass

from scraper.models import Vacancy


@dataclass(frozen=True)
class TechnologyResult:
    technology: str
    vacancies: int
    percentage: float


def _alias_pattern(alias: str) -> re.Pattern[str]:
    return re.compile(
        rf"(?<![\w]){re.escape(alias)}(?![\w])",
        flags=re.IGNORECASE,
    )


def count_technologies(
    vacancies: list[Vacancy],
    technologies: dict[str, tuple[str, ...]],
) -> list[TechnologyResult]:
    total = len(vacancies)
    patterns = {
        technology: tuple(_alias_pattern(alias) for alias in aliases)
        for technology, aliases in technologies.items()
    }
    counts = dict.fromkeys(technologies, 0)

    for vacancy in vacancies:
        searchable_text = f"{vacancy.title} {vacancy.description}"
        for technology, aliases in patterns.items():
            if any(pattern.search(searchable_text) for pattern in aliases):
                counts[technology] += 1

    results = [
        TechnologyResult(
            technology=technology,
            vacancies=count,
            percentage=round(count / total * 100, 1) if total else 0.0,
        )
        for technology, count in counts.items()
        if count > 0
    ]
    return sorted(results, key=lambda item: (-item.vacancies, item.technology))
