import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import (
    get_players,
    get_player_batting,
    get_player_bowling
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Player Analysis",
    page_icon="👤",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("👤 Player Analysis")

st.write(
    "Analyze individual IPL player batting and bowling performance."
)


# =========================================================
# GET PLAYERS
# =========================================================

players_data = get_players()

if "error" in players_data:

    st.error(players_data["error"])
    st.stop()

players = players_data["players"]


# =========================================================
# PLAYER SELECTOR
# =========================================================

selected_player = st.selectbox(
    "Select Player",
    players
)


# =========================================================
# GET PLAYER DATA
# =========================================================

batting_data = get_player_batting(
    selected_player
)

bowling_data = get_player_bowling(
    selected_player
)


# =========================================================
# BATTING STATISTICS
# =========================================================

st.subheader(
    f"🏏 {selected_player} - Batting Statistics"
)

if "error" in batting_data:

    st.error(batting_data["error"])

else:

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Runs",
            batting_data.get("runs", 0)
        )

    with col2:
        st.metric(
            "Balls",
            batting_data.get("balls", 0)
        )

    with col3:
        st.metric(
            "Fours",
            batting_data.get("fours", 0)
        )

    with col4:
        st.metric(
            "Sixes",
            batting_data.get("sixes", 0)
        )


# =========================================================
# BOWLING STATISTICS
# =========================================================

st.subheader(
    f"🎯 {selected_player} - Bowling Statistics"
)

if "error" in bowling_data:

    st.info(
        f"{selected_player} does not have bowling statistics."
    )

else:

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Wickets",
            bowling_data.get("wickets", 0)
        )

    with col2:
        st.metric(
            "Runs Conceded",
            bowling_data.get("runs_conceded", 0)
        )

    with col3:
        st.metric(
            "Balls Bowled",
            bowling_data.get("balls", 0)
        )


st.divider()


# =========================================================
# BATTING CHART
# =========================================================

st.subheader("📊 Batting Performance")

if "error" not in batting_data:

    batting_df = pd.DataFrame({
        "Metric": [
            "Runs",
            "Fours",
            "Sixes"
        ],
        "Value": [
            batting_data.get("runs", 0),
            batting_data.get("fours", 0),
            batting_data.get("sixes", 0)
        ]
    })

    fig = px.bar(
        batting_df,
        x="Metric",
        y="Value",
        title=f"{selected_player} Batting Performance",
        text="Value"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# RUNS vs BOUNDARIES SCATTER
# =========================================================

st.subheader("🔍 Runs vs Boundaries")

if "error" not in batting_data:

    scatter_df = pd.DataFrame({
        "Runs": [
            batting_data.get("runs", 0)
        ],
        "Fours": [
            batting_data.get("fours", 0)
        ],
        "Sixes": [
            batting_data.get("sixes", 0)
        ]
    })

    fig = px.scatter(
        scatter_df,
        x="Fours",
        y="Runs",
        size="Sixes",
        title=f"{selected_player}: Runs vs Fours",
        hover_data=["Sixes"]
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# BOUNDARY DISTRIBUTION
# =========================================================

st.subheader("💥 Boundary Analysis")

if "error" not in batting_data:

    boundary_df = pd.DataFrame({
        "Boundary": [
            "Fours",
            "Sixes"
        ],
        "Count": [
            batting_data.get("fours", 0),
            batting_data.get("sixes", 0)
        ]
    })

    fig = px.pie(
        boundary_df,
        names="Boundary",
        values="Count",
        title=f"{selected_player}: Fours vs Sixes"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )