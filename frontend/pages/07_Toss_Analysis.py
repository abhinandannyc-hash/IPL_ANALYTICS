import streamlit as st
import pandas as pd
import plotly.express as px

from api_client import get_toss_analysis


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Toss Analysis",
    page_icon="🪙",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🪙 Toss Analysis")

st.write(
    "Analyze IPL toss decisions and understand how teams choose "
    "between batting and fielding."
)


# =========================================================
# GET DATA
# =========================================================

toss_data = get_toss_analysis()

if isinstance(toss_data, dict) and "error" in toss_data:
    st.error(toss_data["error"])
    st.stop()


toss_df = pd.DataFrame(toss_data)


# =========================================================
# CHECK DATA
# =========================================================

if toss_df.empty:
    st.warning("No toss data available.")
    st.stop()


# =========================================================
# KPI
# =========================================================

total_tosses = toss_df["count"].sum()

most_common_decision = toss_df.loc[
    toss_df["count"].idxmax(),
    "toss_decision"
]

most_common_count = toss_df["count"].max()


# =========================================================
# KPI CARDS
# =========================================================

st.subheader("📊 Toss Overview")

col1, col2, col3 = st.columns(3)


with col1:

    st.metric(
        "🪙 Total Tosses",
        int(total_tosses)
    )


with col2:

    st.metric(
        "🏆 Most Common Decision",
        most_common_decision
    )


with col3:

    st.metric(
        "📈 Decision Count",
        int(most_common_count)
    )


st.divider()


# =========================================================
# BAR CHART
# =========================================================

st.subheader("📊 Toss Decision Count")

fig = px.bar(
    toss_df,
    x="toss_decision",
    y="count",
    text="count",
    title="Batting vs Fielding Decisions"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# PIE CHART
# =========================================================

st.subheader("🥧 Toss Decision Distribution")

fig = px.pie(
    toss_df,
    names="toss_decision",
    values="count",
    title="Percentage of Toss Decisions",
    hole=0.3
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# TABLE
# =========================================================

st.subheader("📋 Toss Decision Data")

st.dataframe(
    toss_df,
    use_container_width=True
)