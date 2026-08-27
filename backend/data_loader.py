import pandas as pd
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"

# CSV file paths
MATCHES_FILE = DATA_DIR / "matches.csv"
DELIVERIES_FILE = DATA_DIR / "deliveries.csv"


def load_matches():
    """Load match-level IPL data."""

    matches = pd.read_csv(MATCHES_FILE)

    # Convert date column
    matches["date"] = pd.to_datetime(
        matches["date"],
        errors="coerce"
    )

    return matches


def load_deliveries():
    """Load ball-by-ball IPL data."""

    deliveries = pd.read_csv(
        DELIVERIES_FILE
    )

    return deliveries


# Load datasets
matches = load_matches()
deliveries = load_deliveries()


# Basic verification
print("Matches loaded:", matches.shape)
print("Deliveries loaded:", deliveries.shape)