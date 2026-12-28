* Anemia and its determinants among pregnant women, Bant Health Center, 2025.
* Analyst: Abdulrahman Sirelkhatim.
* Numeric codes and derived scores are produced by 2_cleaning/cleaning.py.

* NOTE: Update the FILE path below before running.
GET DATA
  /TYPE=XLSX
  /FILE="1_data/cleaned/cleaned_data.xlsx"
  /SHEET=NAME "cleaned_data"
  /CELLRANGE=FULL
  /READNAMES=ON
  /ASSUMEDSTRWIDTH=200.
EXECUTE.
DATASET NAME anemia_data WINDOW=FRONT.

VALUE LABELS
  age_n 1 "15-25" 2 "26-35" 3 "36-45" 4 "45-50"
  /marital_n 1 "Married" 2 "Divorced" 3 "Widowed"
  /edu_n 1 "None" 2 "Primary" 3 "Secondary" 4 "University" 5 "Postgraduate"
  /occ_n 1 "Housewife" 2 "Employed" 3 "Self-employed" 4 "Student"
  /res_n 1 "Urban" 2 "Rural" 3 "Displaced"
  /income_n 1 "< 50k" 2 "50-100k" 3 "100-200k" 4 "> 200k"
  /gravida_cat 1 "Primigravida" 2 "Multigravida" 3 "Grand multipara"
  /trimester_n 1 "First" 2 "Second" 3 "Third"
  /freq_red_meat_n freq_eggs_n freq_white_meat_n freq_veg_n freq_fruit_n
    freq_milk_n 1 "Never" 2 "Rarely" 3 "Few times a week" 4 "Daily"
  /suppl_n 1 "No" 2 "Sometimes" 3 "Yes, regularly"
  /tea_n 1 "No" 2 "Sometimes" 3 "Yes"
  /meals_n 1 "1" 2 "2" 3 "3" 4 "More than 3"
  /serious_n 0 "No" 1 "Yes" 2 "Don't know"
  /anc_attended_n hx_anemia_n complications_n prev_abortion_n prev_stillbirth_n
    malaria_n war_food_n displaced_n war_income_n war_safe_n war_med_n
    heard_anemia_n willing_n cause_poor_diet cause_malaria cause_blood_loss
    cause_frequent_preg cause_war cause_dont_know cause_other anemic
    anc_adequate
    0 "No" 1 "Yes".

* Tables 4.1 to 4.6: descriptives.
FREQUENCIES VARIABLES=age_n marital_n edu_n occ_n res_n income_n gravida
  gravida_cat trimester_n anc_attended_n anc_adequate hx_anemia_n complications_n
  prev_abortion_n prev_stillbirth_n malaria_n.
FREQUENCIES VARIABLES=freq_red_meat_n freq_eggs_n freq_white_meat_n freq_veg_n
  freq_fruit_n freq_milk_n suppl_n tea_n meals_n war_food_n displaced_n
  war_income_n war_safe_n war_med_n.
FREQUENCIES VARIABLES=heard_anemia_n serious_n willing_n cause_poor_diet
  cause_blood_loss cause_war cause_malaria cause_frequent_preg cause_dont_know
  cause_other anemic anemia_status.
DESCRIPTIVES VARIABLES=hemoglobin gestational_age_weeks anc_visits diet_diversity
  war_burden
  /STATISTICS=MEAN STDDEV MIN MAX.

* Table 4.7: sociodemographic determinants.
CROSSTABS
  /TABLES=anemic BY age_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY marital_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY edu_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY occ_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY res_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY income_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.

* Table 4.8: obstetric and clinical determinants.
CROSSTABS
  /TABLES=anemic BY gravida_cat
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY trimester_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY anc_attended_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY anc_adequate
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY hx_anemia_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY complications_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY prev_abortion_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY malaria_n
  /STATISTICS=CHISQ RISK
  /CELLS=COUNT ROW EXPECTED.

* Table 4.9: mean hemoglobin.
ONEWAY hemoglobin BY gravida_cat
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /POSTHOC=TUKEY ALPHA(0.05).
ONEWAY hemoglobin BY trimester_n
  /STATISTICS DESCRIPTIVES HOMOGENEITY.
T-TEST GROUPS=malaria_n(0 1)
  /VARIABLES=hemoglobin.
T-TEST GROUPS=hx_anemia_n(0 1)
  /VARIABLES=hemoglobin.

* Table 4.10: nutritional determinants.
CROSSTABS
  /TABLES=anemic BY suppl_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY tea_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY meals_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY war_food_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_red_meat_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_eggs_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_white_meat_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_veg_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_fruit_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY freq_milk_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.

* Table 4.11 and supplement comparison.
NONPAR CORR
  /VARIABLES=hemoglobin diet_diversity suppl_n meals_n
  /PRINT=SPEARMAN TWOTAIL SIG.
T-TEST GROUPS=suppl_n(1 3)
  /VARIABLES=hemoglobin.

* Table 4.12: war-related determinants.
CROSSTABS
  /TABLES=anemic BY displaced_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY war_income_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY war_safe_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=anemic BY war_med_n
  /STATISTICS=CHISQ RISK
  /CELLS=COUNT ROW EXPECTED.
NONPAR CORR
  /VARIABLES=hemoglobin war_burden displaced_n war_income_n war_med_n
  /PRINT=SPEARMAN TWOTAIL SIG.

* NOTE: Update the SAVE OUTFILE path below before running.
SAVE OUTFILE="1_data/cleaned/cleaned_data.sav".
