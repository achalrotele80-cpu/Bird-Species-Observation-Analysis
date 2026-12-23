# Bird Species Observation Analysis

## Project Overview

Bird Species Observation Analysis is a data analytics project focused on exploring bird observations across Forest and Grassland ecosystems.

The project uses Python, SQL, Pandas and Streamlit to clean, analyse and visualize bird observation records and identify patterns in species distribution across habitats and administrative units.

## Project Objectives

- Analyse bird observation records across Forest and Grassland habitats.
- Clean and preprocess raw Excel datasets.
- Identify frequently recorded bird species.
- Compare species observations across habitats.
- Analyse observation patterns across administrative units and years.
- Store and analyse data using SQL.
- Build an interactive dashboard using Streamlit.
- Derive data-supported insights relevant to biodiversity monitoring.

## Tools and Technologies

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Database:** SQLite, SQL
- **Visualisation:** Matplotlib, Streamlit
- **Development Environment:** Visual Studio Code
- **Data Source:** Forest and Grassland bird monitoring Excel datasets

## Project Workflow

1. Data collection and understanding
2. Data quality assessment
3. Data cleaning and preprocessing
4. Exploratory Data Analysis (EDA)
5. SQL database creation
6. SQL-based analysis
7. Interactive dashboard development
8. Species and habitat comparison
9. Conservation-related insights

## Project Structure

```text
Bird_Species_Observation_Analysis/
│
├── Dataset/
│   ├── raw/
│   └── cleaned/
│
├── scripts/
│   ├── 01_data_understanding.py
│   ├── 02_dataset_inspection.py
│   ├── 03_data_quality_check.py
│   ├── 04_data_cleaning.py
│   ├── 05_exploratory_data_analysis.py
│   ├── 06_database_creation.py
│   ├── 07_sql_analysis.py
│   └── 08_conservation_analysis.py
│
├── database/
│   ├── bird_observations.db
│   └── analysis_queries.sql
│
├── dashboard/
│   └── app.py
│
├── reports/
│   └── eda_charts/
│
└── README.md
```

## Dashboard Features

- Total observation records
- Unique recorded bird species
- Habitat-wise observation comparison
- Top 10 frequently recorded species
- Administrative unit analysis
- Yearly observation trends
- Interactive habitat and administrative unit filters
- Species comparison and conservation insights
- Filtered data export

## Key Analysis Areas

- Bird observation frequency
- Species distribution across habitats
- Administrative unit-level observations
- Shared species across habitats
- Species recorded in only one selected habitat
- Observation trends over time

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Bird_Species_Observation_Analysis
```

### 3. Install dependencies

```bash
pip install pandas numpy matplotlib openpyxl streamlit
```

### 4. Create the database

```bash
python scripts/06_database_creation.py
```

### 5. Run the dashboard

```bash
python -m streamlit run dashboard/app.py
```

## Important Considerations

- Missing values are assessed before deciding how to handle them.
- Exact duplicate records are checked before removal.
- Observation frequency should not be interpreted as actual bird population size.
- Differences in survey effort and sampling coverage may influence habitat comparisons.
- Species recorded in one habitat are not automatically considered habitat-dependent.

## Future Scope

- Add geographic visualisation using location coordinates, if available.
- Analyse observation effort and sampling differences.
- Add seasonal and weather-related analysis.
- Explore biodiversity indicators and statistical comparisons.
- Improve dashboard filtering and reporting features.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from raw data preparation and SQL analysis to interactive visualisation. It provides a structured way to explore bird observation patterns and support further biodiversity monitoring.
