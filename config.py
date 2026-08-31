"""Project configuration kept separately from scraping and analysis logic."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

DOU_VACANCIES_URL = "https://jobs.dou.ua/vacancies/"
REQUEST_TIMEOUT = 20
DEFAULT_DELAY_SECONDS = 1.0
DEFAULT_VACANCY_LIMIT = 20
USER_AGENT = (
    "python-technologies-statistics/1.0 "
    "(educational project; public vacancies only)"
)

EXPERIENCE_LEVELS = {
    "0-1": "Junior (< 1 year)",
    "1-3": "Middle (1-3 years)",
    "3-5": "Senior (3-5 years)",
    "5plus": "Expert (5+ years)",
}

# A technology is counted once per vacancy. Aliases are matched case-insensitively.
TECHNOLOGIES = {
    "Python": ("python",),
    "Django": ("django", "django rest framework", "drf"),
    "Flask": ("flask",),
    "FastAPI": ("fastapi", "fast api"),
    "SQL": ("sql",),
    "PostgreSQL": ("postgresql", "postgres"),
    "MySQL": ("mysql",),
    "MongoDB": ("mongodb", "mongo db"),
    "Redis": ("redis",),
    "Docker": ("docker",),
    "Kubernetes": ("kubernetes", "k8s"),
    "AWS": ("aws", "amazon web services"),
    "Azure": ("azure",),
    "GCP": ("gcp", "google cloud platform"),
    "Git": ("git",),
    "Linux": ("linux",),
    "Celery": ("celery",),
    "RabbitMQ": ("rabbitmq", "rabbit mq"),
    "Kafka": ("kafka",),
    "REST API": ("rest api", "restful api"),
    "GraphQL": ("graphql",),
    "Pytest": ("pytest",),
    "Pandas": ("pandas",),
    "NumPy": ("numpy",),
    "Airflow": ("airflow",),
    "Terraform": ("terraform",),
    "React": ("react", "react.js", "reactjs"),
}
