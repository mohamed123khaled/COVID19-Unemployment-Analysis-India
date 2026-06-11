from data_preprocessing import load_and_clean_data
from analytics_engine import compute_macro_metrics
from visualization_engine import generate_reports_visuals

def main():

    print("=========================================================")
    print("🚀 [1] EXECUTIVE SUMMARY & MACRO RUNTIME")
    print("=========================================================")
    print("This advanced modular pipeline conducts a rigorous 10-tier economic analysis")
    print("of India's labor market shock during the 2019-2020 pandemic crisis.")
    print("Evaluating systemic risks, regional variances, and structural damage.")
    print("---------------------------------------------------------")

    df1, df2 = load_and_clean_data()

    lockdown_impact, overall_trend, area_trend, state_unemp, peak_record, increase = compute_macro_metrics(
        df1, df2
    )

    print("\n[📊] PRINTING REPORT NUMERICAL OUTCOMES:")

    print("\n--- [4] Lockdown Phase vs Recovery Baseline ---")
    print(lockdown_impact.to_string(index=False))

    print("\n--- [5] MoM Acceleration Velocity Sample ---")
    print(
        overall_trend[
            ['Month',
             'Estimated Unemployment Rate (%)',
             'MoM_Percentage_Change (%)']
        ].head(5).to_string(index=False)
    )

    print("\n=========================================================")
    print("🎯 [9] PEAK DETECTION & ANOMALY IDENTIFICATION")
    print("=========================================================")

    print(f"📍 Location Crisis Peak : {peak_record['Region']}")
    print(f"📅 Isolated Date        : {peak_record['Date'].strftime('%Y-%m-%d')}")
    print(f"📊 Extreme Peak Value   : {peak_record['Estimated Unemployment Rate (%)']}%")

    print("\n=========================================================")
    print("📈 ECONOMIC IMPACT ASSESSMENT")
    print("=========================================================")

    print(
        f"📊 National unemployment increased by "
        f"{increase:.2f}% during the strict lockdown period."
    )


    corr_matrix = generate_reports_visuals(
        df1,
        df2,
        overall_trend,
        lockdown_impact,
        area_trend,
        state_unemp
    )

    print("\n--- [10] Pearson Feature Correlation Matrix ---")
    print(corr_matrix)

    print("\n=========================================================")
    print("💡 KEY INSIGHTS")
    print("=========================================================")

    print(
        f"1. Peak unemployment occurred in {peak_record['Region']} "
        f"on {peak_record['Date'].strftime('%Y-%m-%d')}."
    )

    print(
        f"2. National unemployment increased by "
        f"{increase:.2f}% during the lockdown period."
    )

    print(
        "3. Urban and rural areas experienced different unemployment patterns."
    )

    print(
        "4. COVID-19 caused a significant disruption in India's labor market."
    )

    print("\n=========================================================")
    print("🏁 10-TIER MODULAR FRAMEWORK EXECUTED SUCCESSFULLY!")
    print("=========================================================")


if __name__ == "__main__":
    main()