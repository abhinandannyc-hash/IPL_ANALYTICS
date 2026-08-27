import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import (
    get_teams,
    get_seasons,
    get_team_statistics,
    get_team_season_statistics,
    get_team_wins
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Team Analysis",
    page_icon="🏆",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🏆 Team Analysis")

st.write(
    "Analyze team performance across IPL seasons."
)


# =========================================================
# GET TEAMS AND SEASONS
# =========================================================

teams_data = get_teams()
seasons_data = get_seasons()

if "error" in teams_data:
    st.error(teams_data["error"])
    st.stop()

if "error" in seasons_data:
    st.error(seasons_data["error"])
    st.stop()


teams = teams_data["teams"]
seasons = seasons_data["seasons"]


# =========================================================
# FILTERS
# =========================================================

col1, col2 = st.columns(2)

with col1:

    selected_team = st.selectbox(
        "Select Team",
        teams
    )


with col2:

    selected_season = st.selectbox(
        "Select Season",
        seasons
    )


# =========================================================
# TEAM SEASON STATISTICS
# =========================================================

team_season = get_team_season_statistics(
    selected_team,
    selected_season
)


if "error" in team_season:

    st.error(team_season["error"])

else:

    st.subheader(
        f"📅 {selected_team} - {selected_season}"
    )

    # =====================================================
    # KPI CARDS
    # =====================================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "🏏 Matches",
            team_season["matches"]
        )

    with col2:

        st.metric(
            "🏆 Wins",
            team_season["wins"]
        )

    with col3:

        st.metric(
            "❌ Losses",
            team_season["losses"]
        )


# =========================================================
# WIN PERCENTAGE
# =========================================================

matches = team_season.get("matches", 0)
wins = team_season.get("wins", 0)

if matches > 0:

    win_percentage = (
        wins / matches
    ) * 100

else:

    win_percentage = 0


st.metric(
    "📈 Win Percentage",
    f"{win_percentage:.2f}%"
)


st.divider()


# =========================================================
# TEAM WINS COMPARISON
# =========================================================

st.subheader("🏆 Team Wins Comparison")

team_wins_data = get_team_wins()

if "error" in team_wins_data:

    st.error(team_wins_data["error"])

else:

    team_wins_df = pd.DataFrame(
        team_wins_data
    )

    team_wins_df = team_wins_df.head(10)

    fig = px.bar(
        team_wins_df,
        x="team",
        y="wins",
        title="Top 10 IPL Teams by Wins",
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
# BOX PLOT
# =========================================================

st.subheader("📦 Team Performance Distribution")

# Create performance data
performance_data = []

for team in teams:

    data = get_team_statistics(team)

    if "error" not in data:

        performance_data.append({
            "team": team,
            "matches": data.get("matches", 0),
            "wins": data.get("wins", 0)
        })


performance_df = pd.DataFrame(
    performance_data
)


if not performance_df.empty:

    fig = px.box(
        performance_df,
        y="wins",
        title="Distribution of Team Wins",
        labels={
            "wins": "Number of Wins"
        },
        points="all"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# WIN PERCENTAGE BY TEAM
# =========================================================

st.subheader("📈 Team Win Percentage")

if not performance_df.empty:

    performance_df["win_percentage"] = (
        performance_df["wins"]
        / performance_df["matches"]
        * 100
    )

    performance_df = performance_df.sort_values(
        "win_percentage",
        ascending=False
    )

    fig = px.bar(
        performance_df,
        x="team",
        y="win_percentage",
        title="Win Percentage by Team",
        labels={
            "team": "Team",
            "win_percentage": "Win Percentage (%)"
        }
    )

    fig.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )