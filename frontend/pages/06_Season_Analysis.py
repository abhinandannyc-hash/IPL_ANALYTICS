import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import (
    get_matches_by_season,
    get_seasons
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Season Analysis",
    page_icon="📅",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("📅 Season Analysis")

st.write(
    "Analyze IPL matches and performance across different seasons."
)


# =========================================================
# GET DATA
# =========================================================

season_data = get_matches_by_season()

if isinstance(season_data, dict) and "error" in season_data:
    st.error(season_data["error"])
    st.stop()


season_df = pd.DataFrame(season_data)


# =========================================================
# CHECK DATA
# =========================================================

if season_df.empty:
    st.warning("No season data available.")
    st.stop()


# =========================================================
# SORT DATA
# =========================================================

season_df = season_df.sort_values(
    "season"
)


# =========================================================
# KPI
# =========================================================

total_seasons = len(season_df)

total_matches = season_df["matches"].sum()

highest_season = season_df.loc[
    season_df["matches"].idxmax(),
    "season"
]

highest_matches = season_df["matches"].max()


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Season Overview")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "🏏 Total Seasons",
        total_seasons
    )


with col2:

    st.metric(
        "🏆 Total Matches",
        int(total_matches)
    )


with col3:

    st.metric(
        "📈 Most Matches in Season",
        f"{highest_season}",
        f"{int(highest_matches)} matches"
    )


st.divider()


# =========================================================
# BAR CHART
# =========================================================

st.subheader("🏏 Matches Played by Season")

fig = px.bar(
    season_df,
    x="season",
    y="matches",
    text="matches",
    title="Number of IPL Matches Played in Each Season"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# LINE CHART
# =========================================================

st.subheader("📈 IPL Matches Trend")

fig = px.line(
    season_df,
    x="season",
    y="matches",
    markers=True,
    title="IPL Matches Trend Across Seasons"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# BOX PLOT
# =========================================================

st.subheader("📦 Match Distribution")

fig = px.box(
    season_df,
    y="matches",
    title="Distribution of Matches Across IPL Seasons"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TABLE
# =========================================================

st.subheader("📋 Season Summary")

st.dataframe(
    season_df,
    use_container_width=True
)