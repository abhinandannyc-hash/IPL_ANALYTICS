import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import get_venue_statistics


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Venue Analysis",
    page_icon="🏟️",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🏟️ Venue Analysis")

st.write(
    "Analyze IPL matches played across different venues."
)


# =========================================================
# GET VENUE DATA
# =========================================================

venue_data = get_venue_statistics()

if isinstance(venue_data, dict) and "error" in venue_data:
    st.error(venue_data["error"])
    st.stop()


venue_df = pd.DataFrame(venue_data)


# =========================================================
# CHECK DATA
# =========================================================

if venue_df.empty:
    st.warning("No venue data available.")
    st.stop()


# =========================================================
# DISPLAY COLUMNS
# =========================================================

st.write("Available venue statistics:")

st.dataframe(
    venue_df.head(),
    use_container_width=True
)


# =========================================================
# FIND MATCH COUNT COLUMN
# =========================================================

if "matches" in venue_df.columns:

    venue_column = "venue"
    match_column = "matches"

elif "count" in venue_df.columns:

    venue_column = "venue"
    match_column = "count"

else:

    st.error(
        "Expected 'matches' or 'count' column was not found."
    )

    st.stop()


# =========================================================
# SORT DATA
# =========================================================

venue_df = venue_df.sort_values(
    match_column,
    ascending=False
)


# =========================================================
# KPI
# =========================================================

total_venues = venue_df[venue_column].nunique()

top_venue = venue_df.iloc[0][venue_column]

top_venue_matches = venue_df.iloc[0][match_column]


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Venue Overview")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "🏟️ Total Venues",
        total_venues
    )


with col2:

    st.metric(
        "🏆 Most Used Venue",
        top_venue
    )


with col3:

    st.metric(
        "🏏 Matches at Top Venue",
        int(top_venue_matches)
    )


st.divider()


# =========================================================
# TOP 10 VENUES
# =========================================================

top_venues = venue_df.head(10)


# =========================================================
# BAR CHART
# =========================================================

st.subheader("🏟️ Top 10 Venues by Matches")

fig = px.bar(
    top_venues,
    x=venue_column,
    y=match_column,
    text=match_column,
    title="Top 10 IPL Venues"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# HORIZONTAL BAR
# =========================================================

st.subheader("📊 Venue Comparison")

venue_chart = top_venues.sort_values(
    match_column,
    ascending=True
)

fig = px.bar(
    venue_chart,
    x=match_column,
    y=venue_column,
    orientation="h",
    text=match_column,
    title="Matches Played at Top IPL Venues"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# PIE CHART
# =========================================================

st.subheader("🥧 Venue Match Distribution")

fig = px.pie(
    top_venues,
    names=venue_column,
    values=match_column,
    title="Match Share of Top 10 Venues",
    hole=0.3
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# HISTOGRAM
# =========================================================

st.subheader("📊 Distribution of Matches by Venue")

fig = px.histogram(
    venue_df,
    x=match_column,
    nbins=10,
    title="Number of Matches per Venue"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# DATA TABLE
# =========================================================

st.subheader("📋 Venue Statistics")

st.dataframe(
    venue_df,
    use_container_width=True
)