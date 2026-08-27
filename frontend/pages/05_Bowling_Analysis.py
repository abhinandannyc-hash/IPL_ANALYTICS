import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import get_top_bowlers


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Bowling Analysis",
    page_icon="🎯",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🎯 Bowling Analysis")

st.write(
    "Analyze IPL bowling performance using wickets and bowling statistics."
)


# =========================================================
# GET TOP BOWLERS
# =========================================================

bowlers_data = get_top_bowlers()

if isinstance(bowlers_data, dict) and "error" in bowlers_data:

    st.error(bowlers_data["error"])
    st.stop()


bowlers_df = pd.DataFrame(bowlers_data)


# =========================================================
# CHECK DATA
# =========================================================

if bowlers_df.empty:

    st.warning("No bowling data available.")

    st.stop()


# =========================================================
# TOP BOWLER
# =========================================================

top_bowler = bowlers_df.iloc[0]["bowler"]
top_wickets = bowlers_df.iloc[0]["wickets"]


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Bowling Overview")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "🏆 Top Wicket Taker",
        top_bowler
    )


with col2:

    st.metric(
        "🎯 Highest Wickets",
        int(top_wickets)
    )


with col3:

    st.metric(
        "👥 Bowlers Analyzed",
        len(bowlers_df)
    )


st.divider()


# =========================================================
# TOP 10 BOWLERS
# =========================================================

st.subheader("🏆 Top 10 Bowlers by Wickets")

fig = px.bar(
    bowlers_df,
    x="bowler",
    y="wickets",
    title="Top 10 IPL Bowlers by Wickets",
    text="wickets"
)

fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# HORIZONTAL BAR CHART
# =========================================================

st.subheader("🎯 Wicket Comparison")

wicket_df = bowlers_df.sort_values(
    "wickets",
    ascending=True
)

fig = px.bar(
    wicket_df,
    x="wickets",
    y="bowler",
    orientation="h",
    title="Wickets Comparison",
    text="wickets"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# HISTOGRAM
# =========================================================

st.subheader("📊 Wickets Distribution")

fig = px.histogram(
    bowlers_df,
    x="wickets",
    nbins=8,
    title="Distribution of Wickets Among Top Bowlers",
    labels={
        "wickets": "Wickets"
    }
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# PIE CHART
# =========================================================

st.subheader("🥧 Wicket Share")

fig = px.pie(
    bowlers_df,
    names="bowler",
    values="wickets",
    title="Wicket Share Among Top Bowlers"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# DATA TABLE
# =========================================================

st.subheader("📋 Bowling Statistics")

st.dataframe(
    bowlers_df,
    use_container_width=True
)