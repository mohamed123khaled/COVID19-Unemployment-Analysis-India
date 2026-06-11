# 🇮🇳 COVID-19 Impact on Unemployment in India

## Project Overview

This project presents a comprehensive data analysis of unemployment trends in India during the COVID-19 pandemic. The primary objective is to investigate how lockdown measures affected the labor market, unemployment rates, labor participation, and regional economic conditions across different states.

Using real-world unemployment datasets, the project applies data preprocessing, statistical analysis, and data visualization techniques to uncover key economic insights and identify the most affected regions during the crisis.

---

## Objectives

* Analyze unemployment trends before, during, and after COVID-19 lockdowns.
* Measure the economic impact of strict lockdown periods.
* Compare unemployment patterns between urban and rural areas.
* Identify the most affected Indian states.
* Detect peak unemployment periods and anomalies.
* Explore relationships between unemployment, employment, and labor participation indicators.

---

## Dataset

The project uses two unemployment datasets covering different periods and regions in India:

1. Unemployment in India.csv
2. Unemployment_Rate_upto_11_2020.csv

The datasets contain information such as:

* Region
* Date
* Area (Urban / Rural)
* Estimated Unemployment Rate (%)
* Estimated Employed
* Estimated Labour Participation Rate (%)

---

## Data Preprocessing

Several preprocessing steps were performed before analysis:

* Handling missing values.
* Removing unnecessary whitespace from column names.
* Converting date columns into DateTime format.
* Creating a monthly aggregation feature.
* Preparing data for time-series and regional analysis.

---

## Analytical Framework

The project follows a modular analytical pipeline consisting of:

### 1. Lockdown Impact Analysis

Comparison between strict lockdown periods and recovery periods.

### 2. Monthly Trend Analysis

Tracking unemployment changes across months.

### 3. Month-over-Month Growth Analysis

Calculating percentage changes in unemployment rates.

### 4. Urban vs Rural Analysis

Studying structural differences between rural and urban labor markets.

### 5. State-Level Analysis

Identifying regions with the highest unemployment rates.

### 6. Peak Detection

Finding the highest unemployment event during the pandemic.

### 7. Correlation Analysis

Examining relationships among key labor market indicators.

### 8. Economic Impact Assessment

Quantifying the increase in unemployment during lockdown periods.

---

## Visualizations Generated

The project automatically generates several analytical charts:

* Overall National Unemployment Trend
* Lockdown Impact Comparison
* Month-over-Month Percentage Change
* Urban vs Rural Disparity Analysis
* Top 10 Most Affected States
* State-Level Monthly Heatmap
* Correlation Matrix Heatmap

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## Key Findings

* COVID-19 lockdowns significantly increased unemployment rates across India.
* Certain states experienced considerably higher unemployment than others.
* Urban and rural areas exhibited different recovery patterns.
* Labor market indicators showed strong relationships during the crisis period.
* The pandemic caused a major economic shock to India's workforce and labor participation.

---

## Project Structure

```text
Unemployment-Analysis/
│
├── data_preprocessing.py
├── analytics_engine.py
├── visualization_engine.py
├── main.py
│
├── Unemployment in India.csv
├── Unemployment_Rate_upto_11_2020.csv
│
├── 03_overall_trend.png
├── 04_lockdown_impact.png
├── 05_mom_percentage_change.png
├── 06_urban_vs_rural.png
├── 07_top_10_states.png
├── 08_state_monthly_heatmap.png
├── 10_correlation_analysis.png
│
└── README.md
```

---

## Conclusion

This project demonstrates how data analytics can be used to understand large-scale economic disruptions. Through statistical analysis and visualization, the study highlights the significant impact of COVID-19 on India's labor market and provides insights into regional and structural employment challenges during the pandemic.
