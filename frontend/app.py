import streamlit as st

from api_client import get_summary


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="IPL Analytics Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 10px;
    }

    .subtitle {
        font-size: 18px;
        text-align: center;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 25px;
        font-weight: 600;
        margin-top: 25px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🏏 IPL Analytics")

st.sidebar.write(
    "Interactive IPL data analysis dashboard"
)

st.sidebar.divider()

st.sidebar.info(
    """
    Use the navigation menu to explore:

    🏠 Overview

    👥 Team Analysis

    👤 Player Analysis

    🏏 Batting Analysis

    🎯 Bowling Analysis

    📅 Season Analysis

    🪙 Toss Analysis

    🏟️ Venue Analysis

    📊 Match Analysis
    """
)


# =========================================================
# MAIN TITLE
# =========================================================

st.markdown(
    '<div class="main-title">'
    '🏏 IPL Analytics Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Explore IPL matches, teams, players, batting, bowling and seasons'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# GET SUMMARY FROM FASTAPI
# =========================================================

summary = get_summary()

if "error" in summary:

    st.error("Unable to connect to FastAPI.")

    st.write(summary["error"])

    st.stop()


# =========================================================
# IPL OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-title">📊 IPL Overview</div>',
    unsafe_allow_html=True
)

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


# =========================================================
# PROJECT DESCRIPTION
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '📊 About This Dashboard'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    """
    This IPL Analytics Dashboard provides interactive insights
    from IPL match and ball-by-ball delivery data.

    The project uses Python, Pandas, FastAPI, Streamlit
    and Plotly to analyze IPL performance.
    """
)


# =========================================================
# FEATURES
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🚀 Dashboard Features'
    '</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)


with col1:

    st.info(
        """
        ### 🏆 Team Analysis

        Analyze team wins,
        season performance
        and team statistics.
        """
    )


with col2:

    st.info(
        """
        ### 🏏 Player Analysis

        Analyze batting,
        bowling and
        player performance.
        """
    )


with col3:

    st.info(
        """
        ### 📊 EDA

        Explore IPL data using
        interactive Bar, Pie,
        Line, Box and Histogram charts.
        """
    )


# =========================================================
# TECHNOLOGY STACK
# =========================================================

st.markdown(
    '<div class="section-title">'
    '🛠️ Technology Stack'
    '</div>',
    unsafe_allow_html=True
)

tech_col1, tech_col2, tech_col3, tech_col4 = st.columns(4)


with tech_col1:

    st.metric(
        "🐍 Backend",
        "Python"
    )


with tech_col2:

    st.metric(
        "⚡ API",
        "FastAPI"
    )


with tech_col3:

    st.metric(
        "📊 Dashboard",
        "Streamlit"
    )


with tech_col4:

    st.metric(
        "📈 Visualization",
        "Plotly"
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "🏏 IPL Analytics Project | "
    "Python + FastAPI + Streamlit + Plotly"
)