# Kaggle Dataset card

**Title:** Appliance Manual Searches in Europe (7 countries, 2026)

**Subtitle:** Monthly Google searches for user manuals by country, appliance type and brand, plus how much of multilingual manuals is in French

**License:** CC BY 4.0 (attribution: "Notice Facile, notice-facile.com")

**Tags:** europe, consumer products, home appliances, search trends, seo, user manuals, multilingual, google trends

## Description

This dataset contains the aggregated data behind the Notice Facile study "The manuals Europe searches for most"
(published 6 December 2026, https://www.notice-facile.com/en/blog/notices-les-plus-recherchees-europe-etude/).

Notice Facile (https://www.notice-facile.com) indexes more than 3 million user manuals. For seven countries (France,
Germany, Italy, Spain, United Kingdom, Netherlands, Poland) the dataset gives the estimated monthly Google search volume
of manual queries ("notice", "manual", "Bedienungsanleitung", "istruzioni", ...), extracted from Semrush on 18-22 November 2026.

### Files
- `country_totals.csv`: sample size and total volume per country (23,302 manual queries in total).
- `volumes_country_device.csv`: volume by country x appliance type (dishwasher, oven, washing machine, coffee machine, ...).
- `volumes_country_brand.csv`: volume by country x brand (42 brands tracked).
- `product_line_magnifica.csv`: De'Longhi Magnifica manual searches per country.
- `multilingual_global.csv` and `multilingual_by_category.csv`: share of French pages in multilingual manual PDFs
  (median 13.2% over 162,090 manuals with at least 5 languages including French; 17,344 manuals have 20 languages or more).
- `sonicare_case.csv`: one hand-counted manual (940 pages, 37 languages).
- `DATA_DICTIONARY.md`: column definitions.

### Example findings
- In France the top three appliances are close: dishwasher 61,310, oven 59,610, heating/thermostat 57,350 monthly searches.
- In Germany coffee machines come first (64,300), and the De'Longhi Magnifica line alone totals 25,010 monthly searches in Germany and 27,000 in France.
- In the multilingual manuals, French is a median 13.2% of pages.

### Limitations
Semrush volumes are estimates and only cover queries on which the tracked manual websites rank. Brand volumes measure
"manual searches", not brand popularity (Samsung is under-estimated). One query is assigned to one appliance type only.
Page ranges per language come from automatic splitting of PDFs. No personal data and no raw user query is included.

### Code
Charts are reproduced by `scripts/make_figures.py` in the GitHub repository (notebook included).
