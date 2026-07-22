import pandas as pd
from scipy.stats import chi2_contingency


def main():
    file_path = "marketing_AB.csv"

    print("Loading data...")
    try:
        df = pd.read_csv(file_path)
        print(
            f"[INFO] Loaded {df.shape[0]:,} rows and {df.shape[1]} columns successfully!\n"
        )
    except FileNotFoundError:
        print("❌ Could not find marketing_AB.csv in the current folder.")
        return

    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])

    # Conversion Rates
    rates = df.groupby("test group")["converted"].mean()
    print("--- CONVERSION RATES ---")
    for group, rate in rates.items():
        print(f"Group '{group}': {rate * 100:.2f}% conversion rate")

    # Contingency Table & Chi-Square Test
    contingency_table = pd.crosstab(df["test group"], df["converted"])
    chi2_stat, p_val, dof, expected = chi2_contingency(contingency_table)

    ad_rate = rates.get("ad", 0)
    psa_rate = rates.get("psa", 0)
    lift = ((ad_rate - psa_rate) / psa_rate) * 100 if psa_rate > 0 else 0

    print("\n================ BUSINESS CONCLUSION ================")
    print(f"p-value: {p_val:.6f}")
    print(f"Calculated Relative Lift: +{lift:.2f}%")

    if p_val < 0.05:
        print(
            "\nRESULT: STATISTICALLY SIGNIFICANT."
            "\n-> Recommendation: The ad campaign generates a statistically real lift "
            "over the baseline PSA. Roll out the ad campaign to 100% of users!"
        )
    else:
        print("\nRESULT: NOT STATISTICALLY SIGNIFICANT.")
    print("=====================================================")


if __name__ == "__main__":
    main()