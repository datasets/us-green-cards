# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
y={int(r['fiscal_year']): int(r['persons']) for r in csv.DictReader(open('data/green-cards-by-year.csv'))}
print(sorted(((v, k) for k, v in y.items()), reverse=True)[:4])
c=list(csv.DictReader(open('data/green-cards-by-country-of-birth.csv')))
print(sorted(((int(x['persons']), x['area']) for x in c if x['year']=='2024' and x['area_type']=='country' and x['persons']), reverse=True)[:5], [x['persons'] for x in c if x['area']=='Cuba' and x['year']=='2020'])
k=list(csv.DictReader(open('data/green-cards-by-class.csv')))
print([(x['type'], x['class'], x['persons']) for x in k if x['year']=='2024' and x['level']!='subclass' and x['class'] in ('Total','Immediate relatives of U.S. citizens','Employment-based preferences','Refugees')])
PY
```

Expected: 1991 1,826,600; 1990 1,535,870; 2024 1,364,090 (third); 1907 1,285,350. 2024 by birth: Mexico 202,600; Cuba 184,040 (2020: 16,370); China 71,470; Dominican Republic 69,630; India 66,800. 2024 classes (all): immediate relatives 672,240 (49%, "half"); employment 171,120; refugees 178,200. Adjustments 782,800 of 1,364,090 (57%) - "about half go to people already living in the US" (README caveat; 57% is "more than half").
