import unittest

from analysis.statistics import count_technologies
from scraper.models import Vacancy


class TechnologyStatisticsTests(unittest.TestCase):
    def test_counts_each_technology_once_per_vacancy(self) -> None:
        vacancies = [
            Vacancy(
                title="Python Developer",
                company="Acme",
                url="https://example.com/1",
                experience="1-3",
                description="Django, Django REST Framework, PostgreSQL and AWS",
            ),
            Vacancy(
                title="Backend Engineer",
                company="Beta",
                url="https://example.com/2",
                experience="1-3",
                description="FastAPI, Postgres and Docker",
            ),
        ]
        technologies = {
            "Django": ("django", "django rest framework"),
            "FastAPI": ("fastapi",),
            "PostgreSQL": ("postgresql", "postgres"),
            "AWS": ("aws",),
        }

        results = count_technologies(vacancies, technologies)
        counts = {result.technology: result.vacancies for result in results}

        self.assertEqual(
            counts,
            {"PostgreSQL": 2, "AWS": 1, "Django": 1, "FastAPI": 1},
        )

    def test_does_not_match_alias_inside_another_word(self) -> None:
        vacancy = Vacancy(
            title="Engineer",
            company="Acme",
            url="https://example.com/1",
            experience="1-3",
            description="We use digital tools.",
        )

        results = count_technologies([vacancy], {"Git": ("git",)})

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
