"""Tests for data loading functionality."""

import csv
from pathlib import Path

import pytest

from src.data_loader import load_csv_files


@pytest.fixture
def sample_csv_file(tmp_path: Path) -> Path:
    """Create a temporary CSV file with sample data."""
    file_path = tmp_path / "sample.csv"
    data = [
        ["student", "date", "coffee_spent"],
        ["Alice", "2024-06-01", "100"],
        ["Bob", "2024-06-01", "200"],
    ]
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(data)
    return file_path


@pytest.fixture
def multiple_csv_files(tmp_path: Path) -> list:
    """Create multiple temporary CSV files."""
    files = []
    for i in range(2):
        file_path = tmp_path / f"sample{i}.csv"
        data = [
            ["student", "date", "coffee_spent"],
            [f"Student{i}", "2024-06-01", str(100 * (i + 1))],
        ]
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(data)
        files.append(str(file_path))
    return files


def test_load_single_csv_file(sample_csv_file: Path) -> None:
    """Test loading a single CSV file."""
    data = load_csv_files([str(sample_csv_file)])
    assert len(data) == 2
    assert data[0]["student"] == "Alice"
    assert data[0]["coffee_spent"] == "100"
    assert data[1]["student"] == "Bob"
    assert data[1]["coffee_spent"] == "200"


def test_load_multiple_csv_files(multiple_csv_files: list) -> None:
    """Test loading multiple CSV files."""
    data = load_csv_files(multiple_csv_files)
    assert len(data) == 2
    assert data[0]["student"] == "Student0"
    assert data[1]["student"] == "Student1"


def test_load_nonexistent_file() -> None:
    """Test loading a nonexistent file raises FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_csv_files(["nonexistent.csv"])


def test_load_empty_csv_file(tmp_path: Path) -> None:
    """Test loading an empty CSV file (header only)."""
    file_path = tmp_path / "empty.csv"
    with open(file_path, "w", encoding="utf-8") as f:
        f.write("student,date,coffee_spent\n")
    data = load_csv_files([str(file_path)])
    assert len(data) == 0
