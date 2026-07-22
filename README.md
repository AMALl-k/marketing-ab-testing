# Marketing Campaign A/B Testing & Statistical Inference

## 📌 Business Overview
This project evaluates the performance of a digital marketing ad campaign compared to a Public Service Announcement (PSA) control group. Using an analytics dataset of consumer interactions, the objective is to determine whether exposure to advertisements leads to a statistically significant increase in customer conversion rate, justifying a full campaign rollout.

## 📂 Dataset
The dataset used for this analysis is publicly available on Kaggle:
* **Source:** [Marketing A/B Testing Dataset on Kaggle](https://www.kaggle.com/datasets/favi23/marketing-ab-testing)

---

## 🔑 Key Results
* **Ad Conversion Rate:** 2.55%
* **PSA (Control) Conversion Rate:** 1.79%
* **Relative Conversion Lift:** +43.09%
* **Statistical Significance:** $p \approx 0.0000$ (Pearson's Chi-Square Test)
* **Business Outcome:** Reject the null hypothesis ($p < 0.05$). Recommend 100% rollout of the ad campaign.

---

## 📊 Methodology & Technical Approach
1. **Data Preprocessing:** Cleaned and structured marketing interaction logs (`marketing_AB.csv`) using `pandas` to calculate baseline metrics and group distributions.
2. **Contingency Matrix Construction:** Cross-tabulated observed conversion outcomes across treatment (Ad) and control (PSA) groups.
3. **Hypothesis Testing:** Executed a Chi-Square ($\chi^2$) Test of Independence via `scipy.stats` to test against random variation:
   $$\chi^2 = \sum \frac{(O - E)^2}{E}$$
4. **Business Translation:** Mapped statistical metrics into actionable recommendations regarding campaign spend and expected conversion lift.

---

## 🛠️ Project Structure
```text
├── ab_test.py      # Core modular Python script for data processing & statistical testing
├── .gitignore      # Prevents raw dataset and environment tracking
└── README.md       # Project documentation