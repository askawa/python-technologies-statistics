"""JSON persistence for raw vacancy snapshots."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from scraper.models import Vacancy


def save_vacancies(
    vacancies: list[Vacancy],
    directory: Path,
    captured_at: datetime | None = None,
) -> Path:
    captured_at = captured_at or datetime.now().astimezone()
    directory.mkdir(parents=True, exist_ok=True)
    experience = vacancies[0].experience if vacancies else "unknown"
    path = directory / (
        f"vacancies_{captured_at:%Y%m%d_%H%M%S}_{experience}.json"
    )
    payload = {
        "captured_at": captured_at.isoformat(timespec="seconds"),
        "source": "https://jobs.dou.ua/",
        "experience": experience,
        "vacancies": [vacancy.to_dict() for vacancy in vacancies],
    }
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return path


def load_vacancies(path: Path) -> tuple[dict[str, str], list[Vacancy]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    metadata = {
        "captured_at": payload["captured_at"],
        "source": payload["source"],
        "experience": payload["experience"],
    }
    vacancies = [Vacancy.from_dict(item) for item in payload["vacancies"]]
    return metadata, vacancies
