import pandas as pd


# =========================================================
# GENERAL STATISTICS
# =========================================================

def get_total_matches(matches):
    """Return total number of matches."""
    return len(matches)


def get_total_deliveries(deliveries):
    """Return total number of deliveries."""
    return len(deliveries)


def get_seasons(matches):
    """Return all IPL seasons."""
    return sorted(
        matches["season"]
        .dropna()
        .unique()
        .tolist()
    )


def get_teams(matches):
    """Return all unique teams."""
    teams = (
        set(matches["team1"].dropna())
        | set(matches["team2"].dropna())
    )

    return sorted(teams)


# =========================================================
# MATCH ANALYSIS
# =========================================================

def get_matches_by_season(matches):
    """Return number of matches played in each season."""

    result = (
        matches
        .groupby("season")
        .size()
        .reset_index(name="matches")
    )

    return result


def get_team_wins(matches):
    """Return number of wins for each team."""

    result = (
        matches["winner"]
        .dropna()
        .value_counts()
        .reset_index()
    )

    result.columns = ["team", "wins"]

    return result


def get_toss_analysis(matches):
    """Return toss decision statistics."""

    result = (
        matches["toss_decision"]
        .dropna()
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "toss_decision",
        "count"
    ]

    return result


# =========================================================
# BATTING ANALYSIS
# =========================================================

def get_top_batsmen(deliveries, top_n=10):
    """Return top batsmen by total runs."""

    result = (
        deliveries
        .groupby("batter")["batsman_runs"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index()
    )

    result.columns = [
        "batter",
        "runs"
    ]

    return result


def get_top_six_hitters(deliveries, top_n=10):
    """Return top six hitters."""

    sixes = deliveries[
        deliveries["batsman_runs"] == 6
    ]

    result = (
        sixes
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index(name="sixes")
    )

    return result


def get_top_four_hitters(deliveries, top_n=10):
    """Return top four hitters."""

    fours = deliveries[
        deliveries["batsman_runs"] == 4
    ]

    result = (
        fours
        .groupby("batter")
        .size()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index(name="fours")
    )

    return result


# =========================================================
# BOWLING ANALYSIS
# =========================================================

def get_top_bowlers(deliveries, top_n=10):
    """Return top bowlers by wickets."""

    result = (
        deliveries[
            deliveries["is_wicket"] == 1
        ]
        .groupby("bowler")
        .size()
        .sort_values(ascending=False)
        .head(top_n)
        .reset_index(name="wickets")
    )

    return result

# =========================================================
# ADVANCED TEAM ANALYSIS
# =========================================================

def get_team_statistics(matches, team_name):
    """Return overall statistics for a team."""

    team_matches = matches[
        (matches["team1"] == team_name) |
        (matches["team2"] == team_name)
    ]

    total_matches = len(team_matches)

    wins = (
        team_matches["winner"] == team_name
    ).sum()

    losses = (
        team_matches["winner"].notna() &
        (team_matches["winner"] != team_name)
    ).sum()

    win_percentage = (
        (wins / total_matches) * 100
        if total_matches > 0
        else 0
    )

    return {
        "team": team_name,
        "matches": int(total_matches),
        "wins": int(wins),
        "losses": int(losses),
        "win_percentage": round(win_percentage, 2)
    }


# =========================================================
# TEAM SEASON ANALYSIS
# =========================================================

def get_team_season_performance(
    matches,
    team_name,
    season
):
    """Return team performance for a particular season."""

    team_matches = matches[
        (
            (matches["team1"] == team_name) |
            (matches["team2"] == team_name)
        )
        &
        (matches["season"] == season)
    ]

    total_matches = len(team_matches)

    wins = (
        team_matches["winner"] == team_name
    ).sum()

    losses = (
        team_matches["winner"].notna() &
        (team_matches["winner"] != team_name)
    ).sum()

    return {
        "team": team_name,
        "season": season,
        "matches": int(total_matches),
        "wins": int(wins),
        "losses": int(losses)
    }


# =========================================================
# PLAYER BATTING ANALYSIS
# =========================================================

def get_player_batting_stats(
    deliveries,
    player_name
):
    """Return batting statistics for a player."""

    player_data = deliveries[
        deliveries["batter"] == player_name
    ]

    runs = player_data["batsman_runs"].sum()

    balls = len(
        player_data[
            ~player_data["extras_type"].isin(
                ["wides", "noballs"]
            )
        ]
    )

    fours = (
        player_data["batsman_runs"] == 4
    ).sum()

    sixes = (
        player_data["batsman_runs"] == 6
    ).sum()

    strike_rate = (
        (runs / balls) * 100
        if balls > 0
        else 0
    )

    return {
        "player": player_name,
        "runs": int(runs),
        "balls": int(balls),
        "fours": int(fours),
        "sixes": int(sixes),
        "strike_rate": round(strike_rate, 2)
    }


# =========================================================
# PLAYER BOWLING ANALYSIS
# =========================================================

def get_player_bowling_stats(
    deliveries,
    player_name
):
    """Return bowling statistics for a player."""

    player_data = deliveries[
        deliveries["bowler"] == player_name
    ]

    wickets = player_data[
        (player_data["is_wicket"] == 1) &
        (
            ~player_data["dismissal_kind"].isin(
                [
                    "run out",
                    "retired hurt",
                    "obstructing the field"
                ]
            )
        )
    ].shape[0]

    runs_conceded = player_data[
        ~player_data["extras_type"].isin(
            [
                "byes",
                "legbyes",
                "penalty"
            ]
        )
    ]["total_runs"].sum()

    legal_balls = player_data[
        ~player_data["extras_type"].isin(
            [
                "wides",
                "noballs"
            ]
        )
    ].shape[0]

    overs = legal_balls / 6

    economy = (
        runs_conceded / overs
        if overs > 0
        else 0
    )

    return {
        "player": player_name,
        "wickets": int(wickets),
        "runs_conceded": int(runs_conceded),
        "legal_balls": int(legal_balls),
        "overs": round(overs, 2),
        "economy": round(economy, 2)
    }


# =========================================================
# SEASON ANALYSIS
# =========================================================

def get_season_statistics(
    matches,
    season
):
    """Return statistics for a particular season."""

    season_data = matches[
        matches["season"] == season
    ]

    total_matches = len(season_data)

    winner_counts = (
        season_data["winner"]
        .dropna()
        .value_counts()
    )

    most_wins_team = (
        winner_counts.index[0]
        if len(winner_counts) > 0
        else None
    )

    return {
        "season":season,
        "matches": int(total_matches),
        "most_wins_team": most_wins_team
    }


# =========================================================
# VENUE ANALYSIS
# =========================================================

def get_venue_statistics(matches):
    """Return number of matches played at each venue."""

    result = (
        matches["venue"]
        .dropna()
        .value_counts()
        .reset_index()
    )

    result.columns = [
        "venue",
        "matches"
    ]

    return result