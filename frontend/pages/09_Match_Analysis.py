import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import get_team_wins


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Match Analysis",
    page_icon="🏏",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🏏 Match Analysis")

st.write(
    "Analyze IPL match results and team win performance."
)


# =========================================================
# GET DATA
# =========================================================

wins_data = get_team_wins()

if isinstance(wins_data, dict) and "error" in wins_data:
    st.error(wins_data["error"])
    st.stop()

wins_df = pd.DataFrame(wins_data)


# =========================================================
# CHECK DATA
# =========================================================

if wins_df.empty:
    st.warning("No match data available.")
    st.stop()


# =========================================================
# SORT
# =========================================================

wins_df = wins_df.sort_values(
    "wins",
    ascending=False
)


# =========================================================
# KPI
# =========================================================

top_team = wins_df.iloc[0]["team"]
top_wins = wins_df.iloc[0]["wins"]

total_teams = len(wins_df)


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Match Overview")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "🏆 Most Successful Team",
        top_team
    )

with col2:

    st.metric(
        "🥇 Highest Wins",
        int(top_wins)
    )

with col3:

    st.metric(
        "👥 Teams with Wins",
        total_teams
    )


st.divider()


# =========================================================
# BAR CHART
# =========================================================

st.subheader("🏆 Team Wins")

fig = px.bar(
    wins_df,
    x="team",
    y="wins",
    text="wins",
    title="IPL Wins by Team"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TOP 10 TEAMS
# =========================================================

st.subheader("🥇 Top 10 Teams by Wins")

top_teams = wins_df.head(10)

fig = px.bar(
    top_teams.sort_values("wins"),
    x="wins",
    y="team",
    orientation="h",
    text="wins",
    title="Top 10 IPL Teams by Wins"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# PIE CHART
# =========================================================

st.subheader("🥧 Win Distribution")

fig = px.pie(
    top_teams,
    names="team",
    values="wins",
    title="Win Distribution Among Top 10 Teams",
    hole=0.3
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# HISTOGRAM
# =========================================================

st.subheader("📊 Wins Distribution")

fig = px.histogram(
    wins_df,
    x="wins",
    nbins=10,
    title="Distribution of Wins Across Teams"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TABLE
# =========================================================

st.subheader("📋 Match Win Statistics")

st.dataframe(
    wins_df,
    use_container_width=True
)