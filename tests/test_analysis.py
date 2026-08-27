from backend.data_loader import matches, deliveries

from backend.analysis import (
    get_total_matches,
    get_total_deliveries,
    get_seasons,
    get_teams,
    get_top_batsmen,
    get_top_bowlers
)


def test_total_matches():

    result = get_total_matches(matches)

    assert result == 1095


def test_total_deliveries():

    result = get_total_deliveries(deliveries)

    assert result == 260920


def test_seasons():

    result = get_seasons(matches)

    assert len(result) > 0


def test_teams():

    result = get_teams(matches)

    assert len(result) > 0


def test_top_batsmen():

    result = get_top_batsmen(
        deliveries,
        top_n=10
    )

    assert len(result) == 10


def test_top_bowlers():

    result = get_top_bowlers(
        deliveries,
        top_n=10
    )

    assert len(result) == 10