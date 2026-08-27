import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import (
    get_summary,
    get_matches_by_season,
    get_team_wins,
    get_toss_analysis
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="IPL Overview",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("📊 IPL Overview")

st.write(
    "Explore overall IPL match statistics and trends."
)


# =========================================================
# SUMMARY
# =========================================================

summary = get_summary()

if "error" in summary:
    st.error("Unable to connect to FastAPI.")
    st.write(summary["error"])
    st.stop()


# =========================================================
# KPI CARDS
# =========================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🏏 Total Matches",
        summary["total_matches"]
    )

with col2:
    st.metric(
        "🎯 Total Deliveries",
        f"{summary['total_deliveries']:,}"
    )

with col3:
    st.metric(
        "🏆 Total Teams",
        summary["total_teams"]
    )

with col4:
    st.metric(
        "📅 Total Seasons",
        summary["total_seasons"]
    )


st.divider()


# =========================================================
# MATCHES BY SEASON
# =========================================================

st.subheader("📈 Matches Played by Season")

matches_data = get_matches_by_season()

if "error" in matches_data:

    st.error(matches_data["error"])

else:

    matches_df = pd.DataFrame(matches_data)

    # Bar Chart
    fig_bar = px.bar(
        matches_df,
        x="season",
        y="matches",
        title="Matches Played in Each Season",
        labels={
            "season": "Season",
            "matches": "Matches"
        }
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True
    )

    # Line Chart
    fig_line = px.line(
        matches_df,
        x="season",
        y="matches",
        markers=True,
        title="IPL Match Trend by Season",
        labels={
            "season": "Season",
            "matches": "Matches"
        }
    )

    st.plotly_chart(
        fig_line,
        use_container_width=True
    )


# =========================================================
# TEAM WINS
# =========================================================

st.subheader("🏆 Team Wins")

team_data = get_team_wins()

if "error" in team_data:

    st.error(team_data["error"])

else:

    team_df = pd.DataFrame(team_data)

    fig = px.bar(
        team_df.head(10),
        x="team",
        y="wins",
        title="Top 10 Teams by Wins",
        labels={
            "team": "Team",
            "wins": "Wins"
        }
    )

    fig.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# TOSS ANALYSIS
# =========================================================

st.subheader("🪙 Toss Decision Analysis")

toss_data = get_toss_analysis()

if "error" in toss_data:

    st.error(toss_data["error"])

else:

    toss_df = pd.DataFrame(toss_data)

    fig = px.pie(
        toss_df,
        names="toss_decision",
        values="count",
        title="Toss Decision Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )