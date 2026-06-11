import numpy as np
import pandas as pd

def compute_macro_metrics(df1, df2):

    # Lockdown Classification
    df2['Lockdown_Phase'] = np.where(
        df2['Month'].isin(['2020-03', '2020-04', '2020-05']),
        'Strict Lockdown',
        'Normal/Recovery'
    )

    # Lockdown Impact
    lockdown_impact = (
        df2.groupby('Lockdown_Phase')
        ['Estimated Unemployment Rate (%)']
        .mean()
        .reset_index()
    )

    # Overall Monthly Trend
    overall_trend = (
        df2.groupby('Month')
        ['Estimated Unemployment Rate (%)']
        .mean()
        .reset_index()
    )

    overall_trend['MoM_Percentage_Change (%)'] = (
        overall_trend['Estimated Unemployment Rate (%)']
        .pct_change() * 100
    )

    # Urban vs Rural
    area_trend = (
        df1.groupby(['Month', 'Area'])
        ['Estimated Unemployment Rate (%)']
        .mean()
        .unstack()
        .reset_index()
    )

    # State-wise Unemployment
    state_unemp = (
        df2.groupby('Region')
        ['Estimated Unemployment Rate (%)']
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    # Economic Impact %
    before = df2[
        ~df2['Month'].isin(['2020-03', '2020-04', '2020-05'])
    ]['Estimated Unemployment Rate (%)'].mean()

    during = df2[
        df2['Month'].isin(['2020-03', '2020-04', '2020-05'])
    ]['Estimated Unemployment Rate (%)'].mean()

    increase = ((during - before) / before) * 100

    # Peak Detection
    peak_record = df2.loc[
        df2['Estimated Unemployment Rate (%)'].idxmax()
    ]

    print("✓ [Module: Analytics] Statistical calculations computed successfully.")

    return (
        lockdown_impact,
        overall_trend,
        area_trend,
        state_unemp,
        peak_record,
        increase
    )