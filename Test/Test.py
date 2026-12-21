import pandas as pd
from pathlib import Path

# Locate the results CSV in the main project folder
RESULTS_FILE = Path(__file__).resolve().parent.parent / "results.csv"


def test_results_file_exists():
    assert RESULTS_FILE.exists(), "results.csv file not found"


def test_results_columns():
    df = pd.read_csv(RESULTS_FILE)

    expected_columns = [
        "vehicle_class",
        "plate_text",
        "first_seen_seconds"
    ]

    assert list(df.columns) == expected_columns


def test_vehicle_classes():
    df = pd.read_csv(RESULTS_FILE)

    allowed_classes = ["car", "motorcycle", "bus", "truck"]

    assert df["vehicle_class"].isin(allowed_classes).all()


def test_first_seen_seconds():
    df = pd.read_csv(RESULTS_FILE)

    assert pd.to_numeric(
        df["first_seen_seconds"], errors="coerce"
    ).notna().all()

    assert (df["first_seen_seconds"] >= 0).all()


def test_plate_text():
    df = pd.read_csv(RESULTS_FILE)

    assert df["plate_text"].notna().all()
    assert df["plate_text"].map(
        lambda value: isinstance(value, str)
    ).all()