
import streamlit as st
import pandas as pd
import sqlite3

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Bird Species Observation Analysis",
    page_icon="🐦",
    layout="wide"
)

st.title("🐦 Bird Species Observation Dashboard")
st.caption("Exploring bird observations across Forest and Grassland habitats")

# -------------------------------
# LOAD DATABASE
# -------------------------------

@st.cache_data
def load_data():

    connection = sqlite3.connect(
        "database/bird_observations.db"
    )

    df = pd.read_sql_query(
        "SELECT * FROM bird_observations",
        connection
    )

    connection.close()

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

    return df


df = load_data()

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------

st.sidebar.header("Dashboard Filters")

habitats = sorted(df["Habitat"].dropna().unique())

selected_habitats = st.sidebar.multiselect(
    "Select Habitat",
    habitats,
    default=habitats
)

filtered_df = df[
    df["Habitat"].isin(selected_habitats)
]

admin_units = sorted(
    filtered_df["Admin_Unit_Code"].dropna().unique()
)

selected_units = st.sidebar.multiselect(
    "Select Administrative Unit",
    admin_units,
    default=admin_units
)

filtered_df = filtered_df[
    filtered_df["Admin_Unit_Code"].isin(selected_units)
]

# -------------------------------
# KPI METRICS
# -------------------------------

st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Observations",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Bird Species",
    filtered_df["Common_Name"].nunique()
)

col3.metric(
    "Habitats",
    filtered_df["Habitat"].nunique()
)

col4.metric(
    "Administrative Units",
    filtered_df["Admin_Unit_Code"].nunique()
)

st.divider()

# -------------------------------
# HABITAT ANALYSIS
# -------------------------------

st.subheader("Observation Distribution by Habitat")

habitat_data = (
    filtered_df["Habitat"]
    .value_counts()
    .rename_axis("Habitat")
    .reset_index(name="Observations")
)

st.bar_chart(
    habitat_data,
    x="Habitat",
    y="Observations"
)

# -------------------------------
# TOP 10 SPECIES
# -------------------------------

st.subheader("Top 10 Frequently Recorded Bird Species")

species_data = (
    filtered_df["Common_Name"]
    .dropna()
    .value_counts()
    .head(10)
    .sort_values()
)

st.bar_chart(species_data)

# -------------------------------
# ADMINISTRATIVE UNIT ANALYSIS
# -------------------------------

st.subheader("Observations by Administrative Unit")

admin_data = (
    filtered_df["Admin_Unit_Code"]
    .value_counts()
    .sort_values()
)

st.bar_chart(admin_data)

# -------------------------------
# YEARLY TREND
# -------------------------------

st.subheader("Yearly Observation Trend")

if "Date" in filtered_df.columns:

    yearly_data = (
        filtered_df
        .dropna(subset=["Date"])
        .assign(Year=lambda x: x["Date"].dt.year)
        .groupby("Year")
        .size()
        .reset_index(name="Observations")
    )

    if not yearly_data.empty:
        st.line_chart(
            yearly_data,
            x="Year",
            y="Observations"
        )
    else:
        st.info("No valid dates available for yearly analysis.")

# -------------------------------
# HABITAT-WISE SPECIES TABLE
# -------------------------------

st.subheader("Habitat-wise Species Observations")

species_comparison = (
    filtered_df
    .dropna(subset=["Common_Name"])
    .groupby(["Habitat", "Common_Name"])
    .size()
    .reset_index(name="Observation Records")
    .sort_values(
        "Observation Records",
        ascending=False
    )
)

st.dataframe(
    species_comparison,
    use_container_width=True,
    hide_index=True
)


# -------------------------------
# CONSERVATION INSIGHTS
# -------------------------------

st.divider()

st.header("🌿 Conservation Insights")

# Remove records without species names
species_df = filtered_df.dropna(
    subset=["Common_Name", "Habitat"]
)

# Count species across habitats
species_habitat = (
    species_df.groupby(["Common_Name", "Habitat"])
    .size()
    .reset_index(name="Observation_Records")
)

# Count the number of habitats in which each species was recorded
habitat_count = (
    species_habitat.groupby("Common_Name")["Habitat"]
    .nunique()
)

total_species = species_df["Common_Name"].nunique()

shared_species = habitat_count[
    habitat_count == len(selected_habitats)
]

single_habitat_species = habitat_count[
    habitat_count == 1
]

# Conservation KPI cards
c1, c2, c3 = st.columns(3)

c1.metric(
    "Recorded Species",
    total_species
)

c2.metric(
    "Species in All Selected Habitats",
    len(shared_species)
)

c3.metric(
    "Species in One Selected Habitat",
    len(single_habitat_species)
)

# Species recorded in each habitat
st.subheader("Species Observation Comparison")

st.dataframe(
    species_habitat.sort_values(
        "Observation_Records",
        ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# Species recorded in only one habitat
st.subheader("Species Recorded in One Habitat")

exclusive_species = habitat_count[
    habitat_count == 1
].reset_index()

exclusive_species.columns = [
    "Common_Name",
    "Number_of_Habitats"
]

st.dataframe(
    exclusive_species,
    use_container_width=True,
    hide_index=True
)

# Export filtered observations
st.download_button(
    label="Download Filtered Observation Data",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="bird_observations_filtered.csv",
    mime="text/csv"
)


# -------------------------------
# RAW DATA
# -------------------------------

with st.expander("Explore Observation Records"):

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

st.caption(
    "Note: Observation records represent recorded observations, "
    "not necessarily actual bird population sizes."
)
