"""
Project : Anemia among pregnant women, Bant Health Center, Gezira, Sudan 2025
Script  : cleaning.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/raw/raw_data.xlsx
Output  : 1_data/cleaned/cleaned_data.xlsx
"""

from pathlib import Path

import numpy as np
import pandas as pd

RAW_PATH = "1_data/raw/raw_data.xlsx"
OUTPUT_PATH = "1_data/cleaned/cleaned_data.xlsx"

HEADERS = {
    "age": "1. Age",
    "marital_status": "2. Marital",
    "education": "3. Education",
    "occupation": "4. Occupation",
    "residence": "5. Residence",
    "income": "6. What is the monthly",
    "gravida": "7. Gravida",
    "gestational_age_weeks": "8. Current gestational",
    "trimester": "9. Current trimester",
    "anc_attended": "10. Did you attend",
    "anc_visits": "11. If yes, how many",
    "hx_anemia": "12. Do you have a history",
    "complications": "13. Have you had any complications",
    "prev_abortion": "14. Have you had any previous",
    "prev_stillbirth": "15. Have you had a previous",
    "malaria_this_preg": "16. Have you had malaria",
    # The red meat sub-label was lost in the form export
    "freq_red_meat": "17. Frequency",
    "freq_eggs": "Eggs",
    "freq_white_meat": "White meat",
    "freq_vegetables": "Vegetables",
    "freq_fruit": "Fruit",
    "freq_milk": "Milk",
    "iron_supplements": "18. Do you take",
    "tea_coffee": "19. Do you consume",
    "last_child_age": "What is the age of your last",
    "meals_per_day": "How many meal",
    "war_food_access": "21.",
    "war_displaced": "22.",
    "war_income_affected": "23.",
    "war_safe_health": "24.",
    "war_med_difficulty": "25.",
    "hemoglobin": "26. Hemoglobin",
    "anemia_status": "27. Anemia status",
    "heard_of_anemia": "28.",
    "causes_anemia_raw": "29.",
    "anemia_serious": "30.",
    "willing_prevention": "31.",
}

RELABEL = {
    "income": {
        "Less than 50,000": "Less than 50,000 SDG",
        "50,000 – 100,000": "50,000-100,000 SDG",
        "100,001 – 200,000": "100,001-200,000 SDG",
        "More than 200,000": "More than 200,000 SDG",
    },
    "gravida": {"First": "1"},
    "anc_visits": {"1st": "1", "Ist": "1"},
    "hemoglobin": {"10 9": "10.9", "10 2": "10.2"},
    "anemia_status": {
        "Mild - 10–10.9 g/dL": "Mild (Hb 10-10.9)",
        "Moderate - 7–9.9 g/dL": "Moderate (Hb 7-9.9)",
        "Not Anemic - Hb ≥ 11 g/dL": "Not Anemic (Hb >= 11)",
    },
    "trimester": {
        "First trimester - first 3 months": "First trimester",
        "Second trimester - middle 3 months": "Second trimester",
        "Third trimester - last 3 months": "Third trimester",
    },
    "last_child_age": {
        "1 – 2 years": "1-2 years",
        "2 – 3 years": "2-3 years",
        "Not applicable / No previous child": "Not applicable",
    },
    "anemia_serious": {"I Dont No": "Don't know"},
}

YES_NO = ["No", "Yes"]
FOOD = ["Never", "Rarely", "A few times a week", "Daily"]
# new column: (source column, ordered levels, first code)
CODES = {
    "age_n": ("age", ["15–25", "26–35", "36–45", "45–50"], 1),
    "marital_n": ("marital_status", ["Married", "Divorced", "Widowed"], 1),
    "edu_n": (
        "education",
        ["No formal education", "Primary", "Secondary", "University", "Postgraduate"],
        1,
    ),
    "occ_n": ("occupation", ["Housewife", "Employed", "Self-employed", "Student"], 1),
    "res_n": ("residence", ["Urban", "Rural", "Displaced due to war"], 1),
    "income_n": ("income", list(RELABEL["income"].values()), 1),
    "gravida_n": ("gravida", ["1", "2", "3", "4", "5", "More than 5"], 1),
    "trimester_n": ("trimester", list(RELABEL["trimester"].values()), 1),
    "anc_attended_n": ("anc_attended", YES_NO, 0),
    "hx_anemia_n": ("hx_anemia", YES_NO, 0),
    "complications_n": ("complications", YES_NO, 0),
    "prev_abortion_n": ("prev_abortion", YES_NO, 0),
    "prev_stillbirth_n": ("prev_stillbirth", YES_NO, 0),
    "malaria_n": ("malaria_this_preg", YES_NO, 0),
    "war_food_n": ("war_food_access", YES_NO, 0),
    "displaced_n": ("war_displaced", YES_NO, 0),
    "war_income_n": ("war_income_affected", YES_NO, 0),
    "war_safe_n": ("war_safe_health", YES_NO, 0),
    "war_med_n": ("war_med_difficulty", YES_NO, 0),
    "heard_anemia_n": ("heard_of_anemia", YES_NO, 0),
    "serious_n": ("anemia_serious", ["No", "Yes", "Don't know"], 0),
    "willing_n": ("willing_prevention", YES_NO, 0),
    "freq_red_meat_n": ("freq_red_meat", FOOD, 1),
    "freq_eggs_n": ("freq_eggs", FOOD, 1),
    "freq_white_meat_n": ("freq_white_meat", FOOD, 1),
    "freq_veg_n": ("freq_vegetables", FOOD, 1),
    "freq_fruit_n": ("freq_fruit", FOOD, 1),
    "freq_milk_n": ("freq_milk", FOOD, 1),
    "suppl_n": ("iron_supplements", ["No", "Sometimes", "Yes, regularly"], 1),
    "tea_n": ("tea_coffee", ["No", "Sometimes", "Yes"], 1),
    "meals_n": ("meals_per_day", ["1", "2", "3", "More than 3"], 1),
}

CAUSES = {
    "cause_poor_diet": "Poor diet",
    "cause_malaria": "Malaria",
    "cause_blood_loss": "Blood loss",
    "cause_frequent_preg": "Frequent or closely spaced",
    "cause_war": "War conditions",
    "cause_dont_know": "I don’t know",
    "cause_other": "Other",
}


def find_column(frame, prefix):
    hits = [col for col in frame.columns if col.strip(" *").startswith(prefix)]
    assert len(hits) == 1, f"{prefix!r} matched {len(hits)} columns"
    return frame[hits[0]]


def clean_text(value):
    if pd.isna(value):
        return np.nan
    return str(value).replace("[ ]", "").strip(" '")


raw = pd.read_excel(RAW_PATH, sheet_name=0)
df = pd.DataFrame({"ID": range(1, len(raw) + 1)})

for name, prefix in HEADERS.items():
    df[name] = find_column(raw, prefix).map(clean_text)
    df[name] = df[name].replace(RELABEL.get(name, {}))

for name in ["gestational_age_weeks", "anc_visits", "hemoglobin"]:
    df[name] = pd.to_numeric(df[name])

for name, (source, levels, start) in CODES.items():
    df[name] = df[source].map({level: i for i, level in enumerate(levels, start)})
    assert df[name].notna().all(), f"{source}: unmapped value"
df["age"] = df["age"].str.replace("–", "-") + " years"

for name, label in CAUSES.items():
    df[name] = df["causes_anemia_raw"].str.contains(label, regex=False).astype(int)

df["anemic"] = (df["hemoglobin"] < 11).astype(int)
food = [name for name in CODES if name.startswith("freq_")]
df["diet_diversity"] = (df[food] >= 3).sum(axis=1)
df["war_burden"] = (
    df[["war_food_n", "displaced_n", "war_income_n", "war_med_n"]].sum(axis=1)
    + 1
    - df["war_safe_n"]
)
# Some non-attenders have a visit count entered; they are set to zero visits
df.loc[df["anc_attended_n"] == 0, "anc_visits"] = 0
df["anc_adequate"] = (df["anc_visits"] >= 4).astype(int)
df["gravida_cat"] = pd.cut(df["gravida_n"], [0, 1, 4, 6], labels=[1, 2, 3]).astype(int)

Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)
df.to_excel(OUTPUT_PATH, sheet_name="cleaned_data", index=False)
prevalence = df["anemic"].mean()
print(f"Saved {OUTPUT_PATH}: {df.shape}, anemia prevalence {prevalence:.1%}")
