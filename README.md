# Anemia and Its Determinants Among Pregnant Women During Wartime

## Bant Health Center, Greater Wad Madani, Gezira State, Sudan – 2025

**Study type:** Facility-based descriptive cross-sectional study

**Degree level:** MD (Clinical Medical Doctorate — Family Medicine, Sudan Medical Specializations Board)

**Institution:** Bant Health Center, Greater Wad Madani Locality, Gezira State

**Sample size:** N = 95 pregnant women

**Data analyst:** Abdulrahman Sirelkhatim

---

## Background

Anemia in pregnancy is a major public health problem in low-resource settings and is associated with maternal
morbidity, preterm birth, low birth weight and perinatal mortality.

The war in Sudan has disrupted health services and worsened food insecurity and displacement. This study
measured the burden of anemia among pregnant women attending antenatal care at Bant Health Center and
examined the factors associated with it.

## Objectives

- Assess the prevalence of anemia among pregnant women attending Bant Health Center
- Identify the major determinants contributing to anemia

## Study Design & Methods

| Component | Detail |
|-----------|--------|
| Design | Facility-based descriptive cross-sectional |
| Setting | Bant Health Center antenatal clinic |
| Population | Pregnant women in any trimester attending antenatal care |
| Sample size | N = 95 (Yamane formula, population 124) |
| Sampling | Simple random sampling |
| Data collection | Structured questionnaire, antenatal records and hemoglobin testing |
| Outcome | Anemia defined as hemoglobin below 11 g/dL |

**Technical suite:**

| Tool | Purpose |
|------|---------|
| IBM SPSS Statistics | Reported statistical analysis |
| Python (pandas) | Data cleaning |
| Python (matplotlib, seaborn) | Figure generation |
| Jupyter Notebook | Data quality review and exploratory analysis |

**Statistical methods:**

- Frequencies, percentages, means and standard deviations
- Chi-square and Fisher's exact tests
- Unadjusted odds ratios
- Independent-samples t-test and one-way ANOVA with Tukey HSD
- Spearman rank correlation

## Dataset

| File | Description |
|------|-------------|
| `1_data/raw/raw_data.xlsx` | Google Form export (not published) |
| `1_data/cleaned/cleaned_data.xlsx` | One row per participant with labels, numeric codes and derived scores |

> **Privacy note:** Raw data and timestamps are not published. Participants are identified by sequential ID only.

## Repository Structure

```text
anemia-pregnancy-gezira-2025/
├── README.md
├── .gitignore
├── .ls-lint.yml
├── .markdownlint.yml
├── .markdownlintignore
├── .github/
│   └── workflows/
│       └── ci-checks.yml
├── 1_data/
│   ├── raw/                  (excluded from version control)
│   └── cleaned/
│       └── cleaned_data.xlsx
├── 2_cleaning/
│   └── cleaning.py
├── 3_notebooks/
│   └── exploratory_analysis.ipynb
├── 4_analysis/
│   ├── full_analysis.sps
│   └── figures.py
├── 5_figures/
└── 6_docs/
    └── results_chapter.docx
```

## Key Results

### Prevalence and severity

| Measure | Result |
|---------|--------|
| Anemia (hemoglobin below 11 g/dL) | 85 (89.5%) |
| Mild | 45 (47.4%) |
| Moderate | 40 (42.1%) |
| Severe | 0 (0.0%) |
| Mean hemoglobin (SD) | 10.02 g/dL (0.92) |

### Factors associated with anemia

| Factor | Test statistic | p-value |
|--------|----------------|---------|
| Education level | χ²(4) = 25.228 | < 0.001 |
| Meals per day | χ²(2) = 16.456 | < 0.001 |
| Fruit frequency | χ²(2) = 16.841 | < 0.001 |
| Monthly household income | χ²(3) = 14.580 | 0.002 |
| Iron/folic acid supplement use | χ²(2) = 14.398 | 0.001 |
| Malaria in current pregnancy (OR 17.38, 95% CI 2.10–143.94) | χ²(1) = 11.642 | 0.001 |
| Difficulty obtaining medication (OR 7.43, 95% CI 1.69–32.72) | χ²(1) = 8.818 | 0.003 |
| Gravida category | χ²(2) = 8.857 | 0.012 |
| Tea or coffee with meals | χ²(2) = 8.935 | 0.011 |
| History of anemia | χ²(1) = 5.677 | 0.017 |
| Egg frequency | χ²(2) = 18.061 | < 0.001 |
| White meat frequency | χ²(2) = 10.481 | 0.005 |
| Red meat frequency | χ²(2) = 8.472 | 0.014 |

### Correlation with hemoglobin (Spearman)

| Indicator | ρ | p-value |
|-----------|---|---------|
| Iron/folic acid supplement level | 0.621 | < 0.001 |
| Dietary diversity score | 0.471 | < 0.001 |
| Meals per day | 0.434 | < 0.001 |
| Difficulty obtaining medication | -0.229 | 0.026 |

## Selected Figures

**Anemia severity**
![Anemia severity](5_figures/fig02_anemia_severity.png)

**Hemoglobin by trimester and supplement use**
![Hemoglobin](5_figures/fig08_hemoglobin_by_trimester_and_supplements.png)

**Anemia by selected determinants**
![Determinants](5_figures/fig10_anemia_by_selected_determinants.png)

## Limitations

- **Design:** A cross-sectional study at a single health center cannot establish causes or be generalised widely.
- **Confounding:** All associations are unadjusted.
- **Sparse data:** Only 10 women were not anemic, so many chi-square tests have small expected counts and the
  odds ratios have wide confidence intervals.
- **War food and income items:** Only one woman answered "No" to each, and these cannot be meaningfully compared.
  The recomputed count for that woman is 1/1 anemic, while the results chapter tables show 0/1.
- **Antenatal visits:** Ten women who reported no antenatal care had a visit count entered. They are counted as
  zero visits, which gives the reported mean of 2.56.
- **Consistency:** A few obstetric answers contradict each other, such as previous pregnancy anemia in a woman
  reporting her first pregnancy.

## Files

| Script | Purpose |
|--------|---------|
| `2_cleaning/cleaning.py` | Cleans the raw export, codes variables and derives scores |
| `3_notebooks/exploratory_analysis.ipynb` | Data quality checks and exploratory analysis |
| `4_analysis/figures.py` | Generates the 10 figures |
| `4_analysis/full_analysis.sps` | SPSS syntax for the reported analyses |

---

**Data analyst:** *Abdulrahman Sirelkhatim | Analysis conducted 2026*
