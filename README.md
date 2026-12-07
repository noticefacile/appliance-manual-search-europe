# Appliance manual search in Europe (aggregated data)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24956811.svg)](https://doi.org/10.5281/zenodo.24956811)

Open data behind the study **"The manuals Europe searches for most"** by Notice Facile (published 6 December 2026):
https://www.notice-facile.com/en/blog/notices-les-plus-recherchees-europe-etude/
(French original: https://www.notice-facile.com/blog/notices-les-plus-recherchees-europe-etude/)

Notice Facile (https://www.notice-facile.com) indexes more than 8 million user manuals.

## Contents

| File | Content |
|---|---|
| `data/country_totals.csv` | manual-search volume and sample size per country (7 countries) |
| `data/volumes_country_device.csv` | monthly searches for manuals, by country x appliance type |
| `data/volumes_country_brand.csv` | monthly searches for manuals, by country x brand (42 brands tracked) |
| `data/product_line_magnifica.csv` | De'Longhi Magnifica manual searches per country |
| `data/multilingual_global.csv`, `data/multilingual_by_category.csv` | statistics on multilingual manuals (share of French pages, etc.) |
| `data/sonicare_case.csv` | one hand-counted multilingual manual (940 pages, 37 languages) |
| `data/DATA_DICTIONARY.md` | column dictionary |
| `scripts/make_figures.py`, `reproduce_figures.ipynb` | reproduce the charts (`figures/`) |
| `scripts/check_numbers.py` | checks the CSV files against the figures verified for the study (99 checks) |
| `kaggle/README_kaggle.md` | description for the Kaggle dataset page |

Quick start: `pip install -r requirements.txt && python scripts/check_numbers.py && python scripts/make_figures.py`

## Methodology

**Search volumes.** Source: Semrush keyword positions of the manual websites tracked in each country (notice-facile.com and
competitors: FR 6 sites, DE 4, IT 3, ES 3, UK 4, NL 4, PL 4), extracted 18-22 November 2026. One row per (country, query) with
the maximum monthly volume. A query counts as a "manual" query when it contains notice, mode d'emploi, manuel, manual,
instruction(s), (bedienungs)anleitung, handleiding, gebruiksaanwijzing, istruzioni, manuale, libretto, instrukcja,
instrucciones or user guide. Sample: FR 4,941 queries (837,340 searches/month), DE 4,975 (965,100), IT 2,717 (495,350),
ES 2,865 (264,110), UK 2,829 (613,700), NL 2,439 (282,470), PL 2,536 (219,490).

**Appliance types.** A query is assigned to the first appliance type whose keyword list matches (one query, one type).
Between 31% (NL) and 55% (FR) of the volume names an appliance type. By convention a gap under 20% between two types is not commented.

**Multilingual manuals.** From the language inventory of the Notice Facile database (automatic splitting of each PDF into
language page ranges). Of 162,090 manuals whose original PDF contains at least 5 languages including French, French
represents a median of 13.2% of pages (mean 14.1%); for 33.2% of them it is under 10%. 17,344 manuals contain 20 languages or more.
Lowest medians: high-pressure washers 6.2% (n = 842), lawn mowers 7.6% (n = 2,196), vacuum cleaners 10.0% (n = 5,740).
The Philips Sonicare HX9691 case was counted by hand: 940 pages, 37 languages, French pages 178-202 (25 pages, 2.7%).

## Limitations

- Semrush only records queries on which the tracked sites rank, not all queries of a country; volumes are estimates.
- Query variants ("magnifica s notice", "notice magnifica s") are summed as Semrush counts them separately.
- Brand volumes count "manual searches", not brand popularity. Samsung in particular is under-estimated (model numbers typed without the brand or the word "manual").
- Brand lists are not exhaustive and are not mutually exclusive.
- Language page ranges come from automatic splitting: errors are possible; the total is the last page attributed to a language.
- Figures for languages other than French were not computed.
- Notice Facile visitors are not the population: no figure here comes from internal visitor behaviour.

## Privacy

The repository only contains aggregates. No personal data, no raw user question, no identifier.

## Licence and citation

CC BY 4.0. Attribution: **"Notice Facile, notice-facile.com"** with a link to the study above. See `LICENSE` and `CITATION.cff`.

### How to cite

Notice Facile (2026). *Which appliance manuals does Europe search for most? Aggregated data (7 countries, November 2026)* (version 1.0.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24956811

This DOI always points to the latest version; the DOI of version 1.0.0 is https://doi.org/10.5281/zenodo.24956812.
