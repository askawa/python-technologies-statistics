# Python Technologies Statistics

A small project that scrapes public Python vacancies from [DOU](https://jobs.dou.ua/), counts technology mentions, and saves CSV/PNG reports plus historical results.

![Example report](results/example_technology_demand.png)

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Scrape and analyze up to 20 vacancies (1 second between detail requests):

```bash
python main.py run --experience 1-3 --limit 20
```

Available experience filters: `0-1`, `1-3`, `3-5`, `5plus`.

The two stages can also run independently:

```bash
python main.py scrape --experience 0-1 --limit 10
python main.py analyze data/vacancies_YYYYMMDD_HHMMSS_0-1.json
```

Raw snapshots are saved to `data/`. Charts, CSV reports, and appended `history.csv` are saved to `results/`. Edit technology names and aliases in `config.py`.

Only public vacancy pages are requested. The scraper does not log in and uses a configurable delay; follow the website's current rules when running it.
