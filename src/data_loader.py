"""Data loading utilities for CSV files."""

import csv


def load_csv_files(file_paths: list[str]) -> list[dict[str, str]]:
    """
    Load and merge data from multiple CSV files.

    Args:
        file_paths: List of paths to CSV files.

    Returns:
        Combined list of all records from all files.
    """
    all_data: list[dict[str, str]] = []

    for file_path in file_paths:
        with open(file_path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_data.append(row)

    return all_data
