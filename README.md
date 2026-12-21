# The Fiscal Burden of New Residents

Why a new resident is a fiscal burden on the local authority, and how this holds back residential construction and pushes commercial construction.

Author: Yishai Coorsh · December 2026

The full article, with all charts (Hebrew, PDF): [מאמר_מסכם_נטל_פיסקלי.pdf](%E2%80%8E%E2%81%A8%D7%9E%D7%90%D7%9E%D7%A8_%D7%9E%D7%A1%D7%9B%D7%9D_%D7%A0%D7%98%D7%9C_%D7%A4%D7%99%D7%A1%D7%A7%D7%9C%D7%99%E2%81%A9.pdf)

## Abstract

This study examines the balance between income and expenditure of Israeli local authorities per resident. It is based on the audited financial reports of local authorities for 2023–2024 and on building-start data from the Central Bureau of Statistics (CBS).

The main finding: **every resident costs the authority more than they bring in.** At the median, services cost about ₪7,100 per resident per year, income attributed to the resident is about ₪5,700, and the deficit is about ₪1,300 per resident per year. Residential arnona (property tax) covers only 16.7% of the cost of services, and the betterment levy, which is paid once, does not close the gap.

This creates a built-in incentive. From the authority's budget point of view, every new residential neighborhood keeps the authority in deficit, while a square meter of commercial or office space brings in high arnona and uses no education or welfare services. The data show that the deeper the deficit per resident, **the smaller the residential share of building starts**, and **the larger the commercial construction (commerce, hospitality and industry) per resident**.

## Research questions and answers

### Main question: why is a new resident a fiscal burden on the local authority, and how does this stop construction?

The services a resident uses cost more than the income they bring, and the arnona they pay directly covers only about one sixth of that cost. Most of the gap comes from services that grow with every new family: education (median ≈ ₪816 per resident) and sanitation (≈ ₪634). The education deficit alone is about 54% of the deficit per resident. The authority carries this deficit every year, so it has a budgetary incentive to slow down approval of housing. The data support this: in authorities with a deeper deficit, housing makes up a smaller share of building starts (Spearman ρ = −0.29, p < 0.001).

### Sub-question 1: how does residential construction lose money for local authorities?

- Each new apartment adds about 3.1 residents. At the median deficit, that is about ₪4,000 of additional deficit every year.
- Arnona from the new apartments does not turn the deficit into a surplus in any authority: after the new residents move in, 100% of authorities remain in deficit, and the deficit per resident falls by a median of only 1.9%. This is an upper bound, because building-start areas are gross (≈213 m² per apartment), so they overstate the billable arnona area. At half that area, the change is about zero.
- The betterment levy covers a median of only about 16% of the annual deficit per resident, and only about 12% of authorities in deficit cover the full deficit with it. The levy is also one-off, while the deficit recurs every year.

### Sub-question 2: how does this drive commercial construction with no economic need?

- Arnona per m² of offices is on average 256% of the residential rate, and per m² of workshops 138%.
- Authorities with a deeper deficit start more commercial square meters (commerce, hospitality and industry; public buildings excluded), both per 100 m² of housing (ρ = 0.23) and per resident (ρ = 0.25, p < 0.001).
- The link is significant for hospitality and industry, but weak and not significant for commerce and business services (ρ = 0.11, p = 0.07). This suggests construction is driven by the arnona rate rather than by residents' needs.

### Limitations

- The data cover only two years. The findings are correlations between authorities, not proof of causation.
- The claim that the commercial construction is not needed rests on its link to the deficit. Establishing it directly requires an occupancy measure, such as arnona exemptions for vacant properties, which is not in the current data.

## Key findings

| Measure | Value (median) | Chart |
|---|---|---|
| Service expenditure per resident per year | ≈ ₪7,100 | 1_1 |
| Income per resident per year | ≈ ₪5,700 | 1_1 |
| Deficit per resident per year | ≈ ₪1,300 | 1_1 |
| Education's share of the deficit per resident | 54% | 2_3 |
| Share of service cost covered by residential arnona | 16.7% | 3_2 |
| Persons per apartment | 3.1 | 4_1 |
| Office vs. residential arnona per m² (mean) | 256% | 5_1 |
| Share of deficit covered by betterment levy | 16% | 7_1 |
| Authorities whose levy covers the full deficit | ≈ 12% | 7_1 |
| Correlation: deficit vs. residential share of building | ρ = −0.29 | 9_1 |
| Change in deficit per resident after new residents move in | −1.9% (100% stay in deficit) | 6_1 |
| Correlation: deficit vs. commercial building per 100 m² of housing | ρ = 0.23 | 8_1 |
| Correlation: deficit vs. commercial building per resident | ρ = 0.25 | 9_2 |

## Folder structure

```
data/clean/Data.csv        Clean data: one row per authority and year (2023–2024), amounts in thousands of ₪
data/clean/city_info.csv   Building starts by locality and use
src/data_biled.py          Builds the clean data from the PostgreSQL database (credentials in .env, not committed)
src/Analysis.ipynb         The analysis and all charts, one section per question
plot/                      Charts: <section>_<chart>.png
מאמר_מסכם_נטל_פיסקלי.pdf   The summary article (Hebrew)
```

## Regenerating the charts

Run `src/Analysis.ipynb` from inside the `src` folder. The notebook reads `../data/clean/Data.csv` and saves the charts to `../plot/`.

Required libraries: pandas, numpy, scipy, matplotlib, seaborn, scikit-learn, statsmodels.
