"""Create CSV reports, history rows and PNG charts."""

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from analysis.statistics import TechnologyResult
from config import EXPERIENCE_LEVELS


def write_report(
    results: list[TechnologyResult],
    output_dir: Path,
    captured_at: str,
    experience: str,
    total_vacancies: int,
    name: str | None = None,
) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.fromisoformat(captured_at).strftime("%Y%m%d_%H%M%S")
    stem = name or f"technology_demand_{timestamp}_{experience}"
    csv_path = output_dir / f"{stem}.csv"
    chart_path = output_dir / f"{stem}.png"

    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["technology", "vacancies", "percentage"])
        for result in results:
            writer.writerow(
                [result.technology, result.vacancies, result.percentage]
            )

    _save_chart(results, chart_path, experience, total_vacancies)
    _append_history(
        results,
        output_dir / "history.csv",
        captured_at,
        experience,
        total_vacancies,
    )
    return csv_path, chart_path


def _save_chart(
    results: list[TechnologyResult],
    path: Path,
    experience: str,
    total_vacancies: int,
) -> None:
    if not results:
        raise ValueError("Cannot create a chart without technology results")

    technologies = [result.technology for result in results]
    values = [result.vacancies for result in results]
    figure_width = max(10, len(results) * 0.55)
    figure, axis = plt.subplots(figsize=(figure_width, 6))
    bars = axis.bar(technologies, values, color="#1683b6")
    axis.set_title(
        "Python technology demand — "
        f"{EXPERIENCE_LEVELS.get(experience, experience)} "
        f"({total_vacancies} vacancies)"
    )
    axis.set_ylabel("Vacancies mentioning technology")
    axis.set_xlabel("Technology")
    axis.grid(axis="y", alpha=0.2)
    axis.tick_params(axis="x", rotation=60)
    axis.bar_label(bars, padding=3, fontsize=8)
    figure.tight_layout()
    figure.savefig(path, dpi=160)
    plt.close(figure)


def _append_history(
    results: list[TechnologyResult],
    path: Path,
    captured_at: str,
    experience: str,
    total_vacancies: int,
) -> None:
    write_header = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if write_header:
            writer.writerow(
                [
                    "captured_at",
                    "experience",
                    "total_vacancies",
                    "technology",
                    "vacancies",
                    "percentage",
                ]
            )
        for result in results:
            writer.writerow(
                [
                    captured_at,
                    experience,
                    total_vacancies,
                    result.technology,
                    result.vacancies,
                    result.percentage,
                ]
            )
