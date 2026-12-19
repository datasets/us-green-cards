"""Build data/*.csv from archive/lpr-fy2024.xlsx (DHS Office of Homeland Security Statistics,
Yearbook of Immigration Statistics 2024: Lawful Permanent Residents).
    python3 scripts/build.py        (needs openpyxl)

  data/green-cards-by-year.csv               Table 1: persons obtaining LPR status, fiscal years 1820-2024
  data/green-cards-by-country-of-birth.csv   Table 3: by region and country of birth, FY2015-2024
  data/green-cards-by-class.csv              Table 6: by type (all, adjustments of status, new arrivals)
                                             and class of admission, FY2015-2024
Values copied unchanged (DHS rounds to the nearest 10). The build stops if a title or header changes,
a year is missing or repeated, or a value is not a whole number.
"""
import csv, pathlib
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = {"Immediate relatives of U.S. citizens", "Family-sponsored preferences", "Employment-based preferences"}
SECTIONS = {"TOTAL": "all", "ADJUSTMENTS OF STATUS": "adjustment of status", "NEW ARRIVALS": "new arrival"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


wb = openpyxl.load_workbook(ROOT / "archive" / "lpr-fy2024.xlsx", read_only=True, data_only=True)


def sheet(name, title):
    rows = list(wb[name].iter_rows(values_only=True))
    if not any(r and isinstance(r[0], str) and r[0].startswith(title) for r in rows[:6]):
        fail(f"{name}: title changed")
    return rows


# Table 1: four year/number column pairs.
t1 = sheet("Table 1", "PERSONS OBTAINING LAWFUL PERMANENT RESIDENT STATUS: FISCAL YEARS 1820 TO 2024")
years = {}
for r in t1:
    for k in range(0, 8, 2):
        y, n = (r[k], r[k + 1]) if len(r) > k + 1 else (None, None)
        if isinstance(y, (int, float)) and isinstance(n, (int, float)):
            if int(y) in years:
                fail(f"repeated year {y}")
            years[int(y)] = int(n)
        elif isinstance(y, str) and y.strip()[:4].isdigit() and isinstance(n, (int, float)):  # '1976 1' footnote mark
            years[int(y.strip()[:4])] = int(n)
if sorted(years) != list(range(1820, 2025)):
    fail(f"Table 1 years {min(years)}-{max(years)}, {len(years)} values")


def wide(name, title, label):
    rows = sheet(name, title)
    h = [i for i, r in enumerate(rows) if r[0] == label]
    if len(h) != 1 or list(rows[h[0]][1:11]) != list(range(2015, 2025)):
        fail(f"{name}: header changed")
    return rows[h[0] + 1:]


cob = []
area_type = "region"
for r in wide("Table 3", "PERSONS OBTAINING LAWFUL PERMANENT RESIDENT STATUS BY REGION AND COUNTRY OF BIRTH", "Region and country of birth"):
    lab = r[0]
    if lab in ("REGION", "COUNTRY"):
        area_type = lab.lower()
        continue
    if not isinstance(lab, str) or not all(isinstance(v, (int, float)) or v in ("-", "D", None) for v in r[1:11]) or r[1] is None:
        continue
    name = lab.strip().rstrip("1").strip() if lab.strip().endswith("countries1") else lab.strip()
    if area_type == "country" and name in ("Total", "Unknown"):
        continue  # repeated from the region section
    t = "total" if name == "Total" else ("other" if name in ("All other countries", "Unknown") else area_type)
    for y, v in zip(range(2015, 2025), r[1:11]):
        cob.append({"area": name, "area_type": t, "year": y, "persons": int(v) if isinstance(v, (int, float)) else ""})

cls, section, group = [], None, ""
for r in wide("Table 6", "PERSONS OBTAINING LAWFUL PERMANENT RESIDENT STATUS BY TYPE AND MAJOR CLASS OF ADMISSION", "Type and class of admission"):
    lab = r[0]
    if lab in SECTIONS:
        section, group = SECTIONS[lab], ""
        continue
    if not isinstance(lab, str) or section is None or r[1] is None:
        continue
    name = lab.strip().removesuffix("1") if lab.strip() == "Children1" else lab.strip()
    if name in GROUPS or name in ("Total",) or not (name.startswith(("First", "Second", "Third", "Fourth", "Fifth")) or name in ("Spouses", "Children", "Parents")):
        group = name if name in GROUPS else ""
        level, parent = ("total" if name == "Total" else "class"), ""
    else:
        level, parent = "subclass", group
    for y, v in zip(range(2015, 2025), r[1:11]):
        if not isinstance(v, (int, float)):
            fail(f"Table 6 {name} {y}: {v!r}")
        cls.append({"type": section, "class_path": f"{parent} > {name}" if parent else name, "class": name, "level": level, "parent_class": parent, "year": y, "persons": int(v)})


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


write("green-cards-by-year.csv", [{"fiscal_year": y, "persons": years[y], "note": "15 months: July 1975 to September 1976 (fiscal year end moved)" if y == 1976 else ""} for y in sorted(years)])
write("green-cards-by-country-of-birth.csv", cob)
write("green-cards-by-class.csv", cls)
