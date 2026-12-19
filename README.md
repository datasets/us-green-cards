The US granted 1.36 million green cards in 2024, the most since the 1990-91 peak after the 1986 amnesty. New US green cards (lawful permanent residents) every year since 1820, and by country of birth and class of admission since 2015. From the Department of Homeland Security's Yearbook of Immigration Statistics.

This is a frozen snapshot of the 2024 yearbook, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Near a record.** 1.36 million people obtained green cards in fiscal year 2024, the third-highest total since 1820 after 1991 (1.83 million) and 1990 (1.54 million), when people legalised under the 1986 Immigration Reform and Control Act got their cards.
- **Cuba is second only to Mexico.** Green cards for people born in Cuba rose from 82,000 in 2023 to 184,000 in 2024 (they were 54,000 in 2015), behind Mexico (203,000) and well ahead of China (71,000), the Dominican Republic (70,000) and India (67,000).
- **Family comes first.** Half of the 2024 green cards (672,000) went to spouses, children and parents of US citizens; employment-based green cards were 171,000 and refugees adjusting status 178,000.

## Data

### data/green-cards-by-year.csv

Persons obtaining lawful permanent resident status in each fiscal year, 1820-2024 (205 rows). Fiscal 1976 covers 15 months, because the fiscal year end moved from June to September.

### data/green-cards-by-country-of-birth.csv

By region and country of birth, fiscal 2015-2024 (2,140 rows): `area`, `area_type` (total, region, country, other) and `persons`.

### data/green-cards-by-class.csv

By class of admission, fiscal 2015-2024 (780 rows), for all green cards and separately for adjustments of status (people already in the US) and new arrivals: `type`, `class_path`, `class`, `level` (total, class, subclass), `parent_class` and `persons`.

Values are copied from DHS Tables 1, 3 and 6 unchanged; DHS rounds every cell to the nearest 10, so parts may not add to totals.

## Caveats

- **Fiscal years.** Counts are by US fiscal year (ending 30 September since 1976, when the year covered 15 months; 30 June for 1868-1975; earlier years vary).
- **Early years count arriving immigrants.** The modern green card dates from the 1940s; the 19th-century figures count immigrants admitted.
- **Green cards, not arrivals.** More than half of green cards (57% in 2024) go to people already living in the US who change status, so the counts are not a measure of new immigration in that year.

## Source and licence

Source: US Department of Homeland Security, Office of Homeland Security Statistics, Yearbook of Immigration Statistics 2024, Lawful Permanent Residents tables (https://ohss.dhs.gov/topics/immigration/yearbook), file 2026_0604_ohss_yearbook_lawful_permanent_residents_fy2024.xlsx, retrieved 19 December 2026. `archive/` holds the file as downloaded and `SHA256SUMS`.

Licence: public domain. The data are a work of the US federal government and are not subject to copyright in the United States. Please credit: DHS Office of Homeland Security Statistics, Yearbook of Immigration Statistics.

## Upkeep

Frozen snapshot of the 2024 yearbook. DHS publishes a new yearbook each year under a new file name; to update, change the URL in `scripts/fetch.sh`, run it and `python3 scripts/build.py` (needs `openpyxl`), and update the figures quoted here.
