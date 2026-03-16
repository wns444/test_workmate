"""Tests for CLI functionality."""

import pytest

from src.cli import create_parser, main


class TestParser:
    """Tests for CLI argument parser."""

    def test_parser_requires_files(self) -> None:
        """Test that --files is required."""
        parser = create_parser()
        with pytest.raises(SystemExit):
            parser.parse_args(["--report", "median-coffee"])

    def test_parser_requires_report(self) -> None:
        """Test that --report is required."""
        parser = create_parser()
        with pytest.raises(SystemExit):
            parser.parse_args(["--files", "data.csv"])

    def test_parser_valid_arguments(self) -> None:
        """Test parsing valid arguments."""
        parser = create_parser()
        args = parser.parse_args(
            ["--files", "data1.csv", "data2.csv", "--report", "median-coffee"]
        )
        assert args.files == ["data1.csv", "data2.csv"]
        assert args.report == "median-coffee"

    def test_parser_invalid_report_choice(self) -> None:
        """Test that invalid report choice is rejected."""
        parser = create_parser()
        with pytest.raises(SystemExit):
            parser.parse_args(
                ["--files", "data.csv", "--report", "invalid-report"]
            )


class TestMain:
    """Tests for main CLI function."""

    def test_main_file_not_found(self) -> None:
        """Test handling of nonexistent file."""
        result = main(["--files", "nonexistent.csv", "--report", "median-coffee"])
        assert result == 1

    def test_main_with_sample_data(self, tmp_path, capsys) -> None:
        """Test main function with sample data."""
        import csv

        file_path = tmp_path / "test.csv"
        data = [
            ["student", "date", "coffee_spent"],
            ["Alice", "2024-06-01", "100"],
            ["Bob", "2024-06-01", "200"],
        ]
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(data)

        result = main(
            ["--files", str(file_path), "--report", "median-coffee"]
        )
        assert result == 0
        captured = capsys.readouterr()
        assert "Alice" in captured.out
        assert "Bob" in captured.out
        assert "100" in captured.out
        assert "200" in captured.out

    def test_main_empty_data(self, tmp_path, capsys) -> None:
        """Test main function with empty data file."""
        file_path = tmp_path / "empty.csv"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("student,date,coffee_spent\n")

        result = main(
            ["--files", str(file_path), "--report", "median-coffee"]
        )
        assert result == 0
        captured = capsys.readouterr()
        assert "No data to display" in captured.out
