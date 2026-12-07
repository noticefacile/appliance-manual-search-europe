# Data dictionary

All files are aggregates. They contain no personal data, no raw user question and no identifier.
Volumes are monthly Google searches (Semrush estimates, maximum volume per query), summed over the queries
that match the rule described in the README. Extraction: 18-22 November 2026.

## country_totals.csv (7 rows)
| column | meaning |
|---|---|
| country_code | ISO 3166 code (GB = United Kingdom) |
| country | country name |
| manual_queries | number of distinct "manual" queries in the sample |
| monthly_search_volume | sum of monthly searches of these queries |
| share_of_volume_naming_a_device_pct | % of that volume that names an appliance type (integer, rounded) |
| tracked_sites | number of manual websites tracked in that country (3 to 6) |

## volumes_country_device.csv
| column | meaning |
|---|---|
| country_code, country | as above |
| device_type | appliance type (English slug). One query is assigned to one type only (first matching rule) |
| monthly_search_volume | summed monthly searches of the manual queries naming that type |
| n_queries | number of distinct queries summed |
| rank_in_country | rank by volume inside the country |

## volumes_country_brand.csv
| column | meaning |
|---|---|
| country_code, country | as above |
| brand | one of 42 brands/names tracked (not an exhaustive list of brands) |
| monthly_search_volume | summed monthly searches of manual queries containing the brand name. Brands are not mutually exclusive (a query naming two brands counts for both) |
| n_queries | number of distinct queries summed |

Reservation: some brands (Samsung in particular) are under-estimated, because many people type a model number without the word "manual" or the brand. Read it as "manual searches", not as brand popularity.

## product_line_magnifica.csv
Monthly manual searches for queries containing "magnifica" (De'Longhi Magnifica coffee machines), per country. `n_queries` known for FR and DE only.

## multilingual_global.csv
| metric | meaning |
|---|---|
| notices_with_5plus_languages_including_french | manuals (PDFs) whose original file contains at least 5 languages including French |
| median_french_page_share_pct / mean_... | median / mean share of pages written in French in those PDFs |
| share_of_notices_with_french_below_10pct_pct | % of those manuals where French is under 10% of pages |
| notices_with_20plus_languages_in_same_pdf | manuals with 20 languages or more in the same PDF (all manuals, not only with French) |

## multilingual_by_category.csv
Median per product category with at least 300 qualifying manuals.
`product_category_fr` (category name in French as in the Notice Facile catalogue), `n_notices`, `median_french_page_share_pct`, `median_total_pages`, `median_n_languages`.

## sonicare_case.csv
Hand-counted case: Philips Sonicare 7000 ExpertClean HX9691 manual, 940 pages, 37 languages. Page counts per language (`pages`), `page_range` when known, `share_of_total_pct` = pages / 940. Only 8 languages are listed.
