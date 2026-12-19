#!/bin/sh
# Download the DHS OHSS Yearbook of Immigration Statistics 2024, Lawful Permanent Residents tables (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o lpr-fy2024.xlsx \
  https://ohss.dhs.gov/system/files/2026-06/2026_0604_ohss_yearbook_lawful_permanent_residents_fy2024.xlsx
shasum -a 256 lpr-fy2024.xlsx > SHA256SUMS
