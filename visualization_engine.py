import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid")

def generate_reports_visuals(
    df1,
    df2,
    overall_trend,
    lockdown_impact,
    area_trend,
    state_unemp
):

    print("✓ [Module: Visualization] Rendering matrices and economic charts...")
    plt.figure(figsize=(10, 4.5))

    sns.lineplot(
        data=overall_trend,
        x='Month',
        y='Estimated Unemployment Rate (%)',
        marker='o',
        color='black',
        linewidth=2.5
    )

    plt.title(
        "Overall National Unemployment Rate Trend (2020)",
        fontsize=11,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("03_overall_trend.png")
    plt.close()
    plt.figure(figsize=(6, 4))

    sns.barplot(
        data=lockdown_impact,
        x='Lockdown_Phase',
        y='Estimated Unemployment Rate (%)',
        palette='Oranges_r'
    )

    plt.title(
        "Lockdown Phase vs Normal Period Comparison",
        fontsize=11,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("04_lockdown_impact.png")
    plt.close()
    plt.figure(figsize=(10, 4.5))

    sns.barplot(
        data=overall_trend.dropna(),
        x='Month',
        y='MoM_Percentage_Change (%)',
        palette='coolwarm'
    )

    plt.title(
        "Month-over-Month (MoM) Percentage Change in Unemployment",
        fontsize=11,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("05_mom_percentage_change.png")
    plt.close()

    area_flat = area_trend.melt(
        id_vars='Month',
        value_vars=['Rural', 'Urban'],
        var_name='Area',
        value_name='Rate'
    )

    plt.figure(figsize=(10, 4.5))

    sns.lineplot(
        data=area_flat,
        x='Month',
        y='Rate',
        hue='Area',
        marker='s',
        palette='Set1',
        linewidth=2
    )

    plt.title(
        "Urban vs Rural Structural Disparity (2019-2020)",
        fontsize=11,
        fontweight='bold'
    )

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("06_urban_vs_rural.png")
    plt.close()
    top10 = state_unemp.head(10)

    plt.figure(figsize=(10, 5))

    sns.barplot(
        data=top10,
        x='Estimated Unemployment Rate (%)',
        y='Region',
        palette='Reds_r'
    )

    plt.title(
        "Top 10 Most Affected States",
        fontsize=11,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("07_top_10_states.png")
    plt.close()

    pivot_table = df2.pivot_table(
        index='Region',
        columns='Month',
        values='Estimated Unemployment Rate (%)',
        aggfunc='mean'
    )

    plt.figure(figsize=(12, 8))

    sns.heatmap(
        pivot_table,
        cmap='YlOrRd',
        annot=True,
        fmt=".1f",
        linewidths=.5
    )

    plt.title(
        "State-Level Unemployment Heatmap Over Time (2020)",
        fontsize=12,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("08_state_monthly_heatmap.png")
    plt.close()

    numeric_cols = [
        'Estimated Unemployment Rate (%)',
        'Estimated Employed',
        'Estimated Labour Participation Rate (%)'
    ]

    corr_matrix = df2[numeric_cols].corr()

    plt.figure(figsize=(6, 4.5))

    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap='coolwarm',
        fmt=".2f",
        vmin=-1,
        vmax=1
    )

    plt.title(
        "Feature Interaction Correlation Matrix",
        fontsize=11,
        fontweight='bold'
    )

    plt.tight_layout()
    plt.savefig("10_correlation_analysis.png")
    plt.close()

    print("✓ All analytical charts saved successfully.")

    return corr_matrix