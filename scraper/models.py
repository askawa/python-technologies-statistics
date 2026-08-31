"""Data models shared by the scraper and storage layer."""

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class VacancyPreview:
    title: str
    company: str
    url: str


@dataclass(frozen=True)
class Vacancy:
    title: str
    company: str
    url: str
    experience: str
    description: str

    def to_dict(self) -> dict[str, str]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Vacancy":
        return cls(**data)
