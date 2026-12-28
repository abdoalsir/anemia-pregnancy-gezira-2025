"""
Project : Anemia among pregnant women, Bant Health Center, Gezira, Sudan 2025
Script  : figures.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/cleaned/cleaned_data.xlsx
Output  : 5_figures/
    fig01_sociodemographics.png
    fig02_anemia_severity.png
    fig03_hemoglobin_distribution.png
    fig04_obstetric_history.png
    fig05_food_frequency.png
    fig06_perceived_causes.png
    fig07_war_factors.png
    fig08_hemoglobin_by_trimester_and_supplements.png
    fig09_anemia_by_war_factors.png
    fig10_anemia_by_selected_determinants.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = "1_data/cleaned/cleaned_data.xlsx"
FIGURES_DIR = Path("5_figures")
NAVY = "#1B3A6B"
FOOD = ["Never", "Rarely", "A few times a week", "Daily"]
TRIMESTERS = ["First trimester", "Second trimester", "Third trimester"]
SUPPLEMENTS = ["No", "Sometimes", "Yes, regularly"]

sns.set_theme(style="ticks")
plt.rcParams.update(
    {
        "font.family": "Times New Roman",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / name, dpi=300, bbox_inches="tight")
    plt.close(fig)


def bar(ax, counts, title):
    bars = ax.barh(counts.index.astype(str), counts.values, color=NAVY)
    ax.bar_label(bars, padding=3)
    ax.invert_yaxis()
    ax.set_xlim(0, counts.max() * 1.2)
    ax.set(title=title, xlabel="Participants")


def anemia_rate(ax, data, column, title, order=None):
    table = data.groupby(column)["anemic"].agg(["sum", "count"])
    if order:
        table = table.reindex(order)
    percent = table["sum"] / table["count"] * 100
    labels = [f"{a:.0f}/{b:.0f}" for a, b in zip(table["sum"], table["count"])]
    bars = ax.bar(table.index.astype(str), percent, color=NAVY)
    ax.bar_label(bars, labels, padding=3)
    ax.set_ylim(0, 112)
    ax.set(title=title, xlabel="", ylabel="Anemic (%)")


FIGURES_DIR.mkdir(exist_ok=True)
df = pd.read_excel(DATA_PATH)
n = len(df)

panels = {
    "age": "Age group",
    "education": "Education",
    "residence": "Residence",
    "income": "Monthly household income",
}
fig, axes = plt.subplots(2, 2, figsize=(13, 8))
for ax, (column, title) in zip(axes.flat, panels.items()):
    bar(ax, df[column].value_counts(), title)
save(fig, "fig01_sociodemographics.png")

severity = df["anemia_status"].value_counts()
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(
    severity.values,
    labels=severity.index,
    autopct="%1.1f%%",
    pctdistance=0.8,
    startangle=90,
    wedgeprops={"width": 0.4, "edgecolor": "white"},
)
ax.set_title(f"Anemia severity (n = {n})")
save(fig, "fig02_anemia_severity.png")

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["hemoglobin"], bins=20, color=NAVY, edgecolor="white")
ax.axvline(11, color="#B2182B", linestyle="--", label="Anemia cut-off (11 g/dL)")
ax.legend(frameon=False)
ax.set(title="Hemoglobin distribution", xlabel="g/dL", ylabel="Participants")
save(fig, "fig03_hemoglobin_distribution.png")

history = {
    "Attended ANC": "anc_attended_n",
    "Adequate ANC (4+ visits)": "anc_adequate",
    "Previous anemia": "hx_anemia_n",
    "Complications": "complications_n",
    "Previous abortion": "prev_abortion_n",
    "Previous stillbirth": "prev_stillbirth_n",
    "Malaria this pregnancy": "malaria_n",
}
fig, ax = plt.subplots(figsize=(8, 5))
bar(
    ax,
    pd.Series({label: df[col].sum() for label, col in history.items()}),
    f"Obstetric and medical history (n = {n})",
)
save(fig, "fig04_obstetric_history.png")

foods = {
    "Red meat": "freq_red_meat",
    "Eggs": "freq_eggs",
    "White meat": "freq_white_meat",
    "Vegetables": "freq_vegetables",
    "Fruit": "freq_fruit",
    "Milk": "freq_milk",
}
table = pd.DataFrame(
    [df[col].value_counts(normalize=True) * 100 for col in foods.values()],
    index=foods.keys(),
)
table = table.reindex(columns=FOOD).fillna(0)
fig, ax = plt.subplots(figsize=(10, 5))
table.plot.barh(stacked=True, color=sns.color_palette("Blues", 4), ax=ax, width=0.75)
ax.invert_yaxis()
ax.set(title="Food consumption frequency", xlabel="Participants (%)", xlim=(0, 100))
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=4, frameon=False)
save(fig, "fig05_food_frequency.png")

causes = {
    "Poor diet": "cause_poor_diet",
    "Blood loss": "cause_blood_loss",
    "War conditions": "cause_war",
    "Malaria": "cause_malaria",
    "Frequent pregnancies": "cause_frequent_preg",
    "Does not know": "cause_dont_know",
}
fig, ax = plt.subplots(figsize=(8, 5))
bar(
    ax,
    pd.Series({label: df[col].sum() for label, col in causes.items()}),
    "Perceived causes of anemia (multiple response)",
)
save(fig, "fig06_perceived_causes.png")

war = {
    "Food access affected": df["war_food_n"].sum(),
    "Income affected": df["war_income_n"].sum(),
    "Difficulty getting medication": df["war_med_n"].sum(),
    "Feels unsafe accessing care": n - df["war_safe_n"].sum(),
    "Displaced from home": df["displaced_n"].sum(),
}
fig, ax = plt.subplots(figsize=(8, 5))
bar(ax, pd.Series(war), f"War-related factors (n = {n})")
save(fig, "fig07_war_factors.png")

fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=True)
for ax, column, order, title in zip(
    axes,
    ["trimester", "iron_supplements"],
    [TRIMESTERS, SUPPLEMENTS],
    ["Trimester", "Iron or folic acid supplements"],
):
    sns.boxplot(data=df, x=column, y="hemoglobin", order=order, color="#9ECAE1", ax=ax)
    ax.axhline(11, color="#B2182B", linestyle="--", linewidth=1)
    ax.set(title=title, xlabel="", ylabel="Hemoglobin (g/dL)")
save(fig, "fig08_hemoglobin_by_trimester_and_supplements.png")

war_columns = {
    "war_displaced": "Displaced from home",
    "war_med_difficulty": "Medication difficulty",
    "war_safe_health": "Feels safe accessing care",
}
fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), sharey=True)
for ax, (column, title) in zip(axes, war_columns.items()):
    anemia_rate(ax, df, column, title, ["No", "Yes"])
save(fig, "fig09_anemia_by_war_factors.png")

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
anemia_rate(axes[0, 0], df, "residence", "Residence")
anemia_rate(axes[0, 1], df, "iron_supplements", "Supplement use", SUPPLEMENTS)
anemia_rate(axes[1, 0], df, "malaria_this_preg", "Malaria this pregnancy")
anemia_rate(
    axes[1, 1],
    df,
    "gravida",
    "Gravida",
    ["1", "2", "3", "4", "5", "More than 5"],
)
save(fig, "fig10_anemia_by_selected_determinants.png")

print(f"Saved 10 figures to {FIGURES_DIR} (N = {n})")
