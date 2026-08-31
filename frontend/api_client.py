import requests
from urllib.parse import quote


# =========================================================
# FASTAPI BASE URL
# =========================================================

# BASE_URL = "http://127.0.0.1:8000"
BASE_URL = "https://ipl-analytics-beta.vercel.app"


# =========================================================
# COMMON GET FUNCTION
# =========================================================

def get_data(endpoint):
    try:
        response = requests.get(
            f"{BASE_URL}{endpoint}"
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        return {
            "error": str(e)
        }


# =========================================================
# GENERAL APIs
# =========================================================

def get_summary():
    return get_data("/summary")


def get_seasons():
    return get_data("/seasons")


def get_teams():
    return get_data("/teams")

def get_players():
    return get_data("/players")


# =========================================================
# MATCH ANALYSIS
# =========================================================

def get_matches_by_season():
    return get_data("/matches-by-season")


def get_team_wins():
    return get_data("/team-wins")


def get_toss_analysis():
    return get_data("/toss-analysis")


# =========================================================
# BATTING ANALYSIS
# =========================================================

def get_top_batsmen():
    return get_data("/top-batsmen")


def get_top_six_hitters():
    return get_data("/top-six-hitters")


def get_top_four_hitters():
    return get_data("/top-four-hitters")


# =========================================================
# BOWLING ANALYSIS
# =========================================================

def get_top_bowlers():
    return get_data("/top-bowlers")


# =========================================================
# TEAM STATISTICS
# =========================================================

def get_team_statistics(team_name):
    team_name = quote(team_name)

    return get_data(
        f"/team/{team_name}"
    )


def get_team_season_statistics(team_name, season):
    team_name = quote(team_name)

    return get_data(
        f"/team/{team_name}/season?season={quote(str(season), safe='')}"
    )


# =========================================================
# PLAYER STATISTICS
# =========================================================

def get_player_batting(player_name):
    player_name = quote(player_name)

    return get_data(
        f"/player/{player_name}/batting"
    )


def get_player_bowling(player_name):
    player_name = quote(player_name)

    return get_data(
        f"/player/{player_name}/bowling"
    )


# =========================================================
# SEASON STATISTICS
# =========================================================

def get_season_statistics(season):
    return get_data(
        f"/season/{season}"
    )


# =========================================================
# VENUE STATISTICS
# =========================================================

def get_venue_statistics():
    return get_data(
        "/venue-statistics"
    )