import unittest

from scraper.dou import DouScraper, ScrapingError


LISTING_HTML = """
<ul>
  <li class="l-vacancy">
    <a class="vt" href="https://jobs.dou.ua/companies/acme/vacancies/1/?from=list">
      Python Developer
    </a>
    <a class="company">Acme</a>
  </li>
  <li class="l-vacancy">
    <a class="vt" href="https://jobs.dou.ua/companies/acme/vacancies/1/">
      Duplicate
    </a>
  </li>
</ul>
"""


class DouScraperParsingTests(unittest.TestCase):
    def test_parse_listing_extracts_and_deduplicates_vacancies(self) -> None:
        vacancies = DouScraper.parse_listing(LISTING_HTML)

        self.assertEqual(len(vacancies), 1)
        self.assertEqual(vacancies[0].title, "Python Developer")
        self.assertEqual(vacancies[0].company, "Acme")
        self.assertEqual(
            vacancies[0].url,
            "https://jobs.dou.ua/companies/acme/vacancies/1/",
        )

    def test_parse_description_returns_plain_text(self) -> None:
        html = '<div class="b-typo vacancy-section"><p>Django &amp; SQL</p></div>'

        self.assertEqual(
            DouScraper.parse_description(html),
            "Django & SQL",
        )

    def test_parse_description_rejects_missing_section(self) -> None:
        with self.assertRaises(ScrapingError):
            DouScraper.parse_description("<html></html>")


if __name__ == "__main__":
    unittest.main()
