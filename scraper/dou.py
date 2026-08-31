"""Scrape public Python vacancy descriptions from DOU."""

from __future__ import annotations

import time
from collections.abc import Callable
from urllib.parse import urlsplit, urlunsplit

import requests
from bs4 import BeautifulSoup

from config import (
    DEFAULT_DELAY_SECONDS,
    DOU_VACANCIES_URL,
    EXPERIENCE_LEVELS,
    REQUEST_TIMEOUT,
    USER_AGENT,
)
from scraper.models import Vacancy, VacancyPreview


class ScrapingError(RuntimeError):
    """Raised when public vacancy data cannot be retrieved or parsed."""


class DouScraper:
    def __init__(
        self,
        delay_seconds: float = DEFAULT_DELAY_SECONDS,
        session: requests.Session | None = None,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self.delay_seconds = max(0.0, delay_seconds)
        self.session = session or requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self.sleep = sleep

    def scrape(self, experience: str, limit: int) -> list[Vacancy]:
        if experience not in EXPERIENCE_LEVELS:
            raise ValueError(f"Unknown experience level: {experience}")
        if limit < 1:
            raise ValueError("Vacancy limit must be positive")

        listing_html = self._get(
            DOU_VACANCIES_URL,
            params={"category": "Python", "exp": experience},
        )
        previews = self.parse_listing(listing_html)[:limit]
        if not previews:
            raise ScrapingError("DOU listing did not contain any vacancies")

        vacancies: list[Vacancy] = []
        for index, preview in enumerate(previews):
            if index:
                self.sleep(self.delay_seconds)
            try:
                detail_html = self._get(preview.url)
                description = self.parse_description(detail_html)
            except ScrapingError as error:
                print(f"Skipped {preview.url}: {error}")
                continue
            vacancies.append(
                Vacancy(
                    title=preview.title,
                    company=preview.company,
                    url=preview.url,
                    experience=experience,
                    description=description,
                )
            )

        if not vacancies:
            raise ScrapingError("No vacancy descriptions could be downloaded")
        return vacancies

    def _get(self, url: str, params: dict[str, str] | None = None) -> str:
        try:
            response = self.session.get(
                url,
                params=params,
                timeout=REQUEST_TIMEOUT,
            )
            response.raise_for_status()
        except requests.RequestException as error:
            raise ScrapingError(str(error)) from error
        return response.text

    @staticmethod
    def parse_listing(html: str) -> list[VacancyPreview]:
        soup = BeautifulSoup(html, "html.parser")
        previews: list[VacancyPreview] = []
        seen_urls: set[str] = set()

        for item in soup.select("li.l-vacancy"):
            vacancy_link = item.select_one("a.vt")
            if vacancy_link is None or not vacancy_link.get("href"):
                continue
            company_link = item.select_one("a.company")
            clean_url = DouScraper._remove_query(str(vacancy_link["href"]))
            if clean_url in seen_urls:
                continue
            seen_urls.add(clean_url)
            previews.append(
                VacancyPreview(
                    title=vacancy_link.get_text(" ", strip=True),
                    company=(
                        company_link.get_text(" ", strip=True)
                        if company_link is not None
                        else "Unknown"
                    ),
                    url=clean_url,
                )
            )
        return previews

    @staticmethod
    def parse_description(html: str) -> str:
        soup = BeautifulSoup(html, "html.parser")
        section = soup.select_one("div.vacancy-section")
        if section is None:
            raise ScrapingError("vacancy description was not found")
        description = section.get_text(" ", strip=True)
        if not description:
            raise ScrapingError("vacancy description is empty")
        return description

    @staticmethod
    def _remove_query(url: str) -> str:
        parts = urlsplit(url)
        return urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
