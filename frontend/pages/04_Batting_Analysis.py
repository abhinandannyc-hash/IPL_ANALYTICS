import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import (
    get_top_batsmen,
    get_top_six_hitters,
    get_top_four_hitters
)


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Batting Analysis",
    page_icon="🏏",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🏏 Batting Analysis")

st.write(
    "Analyze the batting performance of IPL players."
)


# =========================================================
# GET TOP BATSMEN
# =========================================================

batsmen_data = get_top_batsmen()

if isinstance(batsmen_data, dict) and "error" in batsmen_data:

    st.error(batsmen_data["error"])
    st.stop()


batsmen_df = pd.DataFrame(batsmen_data)


# =========================================================
# GET TOP SIX HITTERS
# =========================================================

sixes_data = get_top_six_hitters()

if isinstance(sixes_data, dict) and "error" in sixes_data:

    st.error(sixes_data["error"])
    st.stop()


sixes_df = pd.DataFrame(sixes_data)


# =========================================================
# GET TOP FOUR HITTERS
# =========================================================

fours_data = get_top_four_hitters()

if isinstance(fours_data, dict) and "error" in fours_data:

    st.error(fours_data["error"])
    st.stop()


fours_df = pd.DataFrame(fours_data)


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Batting Overview")

col1, col2, col3 = st.columns(3)

with col1:

    if not batsmen_df.empty:
        top_batsman = batsmen_df.iloc[0]["batter"]
        top_runs = batsmen_df.iloc[0]["runs"]

        st.metric(
            "🏆 Top Run Scorer",
            top_batsman,
            f"{int(top_runs)} runs"
        )

with col2:

    if not sixes_df.empty:
        top_six_player = sixes_df.iloc[0]["batter"]
        top_sixes = sixes_df.iloc[0]["sixes"]

        st.metric(
            "💥 Top Six Hitter",
            top_six_player,
            f"{int(top_sixes)} sixes"
        )

with col3:

    if not fours_df.empty:
        top_four_player = fours_df.iloc[0]["batter"]
        top_fours = fours_df.iloc[0]["fours"]

        st.metric(
            "4️⃣ Top Four Hitter",
            top_four_player,
            f"{int(top_fours)} fours"
        )


st.divider()


# =========================================================
# TOP 10 BATSMEN
# =========================================================

st.subheader("🏆 Top 10 Batsmen by Runs")

fig = px.bar(
    batsmen_df,
    x="batter",
    y="runs",
    title="Top 10 Batsmen by Total Runs",
    text="runs"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TOP 10 SIX HITTERS
# =========================================================

st.subheader("💥 Top 10 Six Hitters")

fig = px.bar(
    sixes_df,
    x="batter",
    y="sixes",
    title="Top 10 Batsmen by Sixes",
    text="sixes"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TOP 10 FOUR HITTERS
# =========================================================

st.subheader("4️⃣ Top 10 Four Hitters")

fig = px.bar(
    fours_df,
    x="batter",
    y="fours",
    title="Top 10 Batsmen by Fours",
    text="fours"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# BOUNDARY COMPARISON
# =========================================================

st.subheader("📊 Fours vs Sixes")

boundary_df = pd.merge(
    fours_df,
    sixes_df,
    on="batter",
    how="outer"
)

boundary_df = boundary_df.fillna(0)

boundary_df = boundary_df.head(10)

boundary_long = boundary_df.melt(
    id_vars="batter",
    value_vars=["fours", "sixes"],
    var_name="Boundary Type",
    value_name="Count"
)

fig = px.bar(
    boundary_long,
    x="batter",
    y="Count",
    color="Boundary Type",
    barmode="group",
    title="Fours vs Sixes - Top Batsmen"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TABLE
# =========================================================

st.subheader("📋 Top Batsmen Data")

st.dataframe(
    batsmen_df,
    use_container_width=True
)