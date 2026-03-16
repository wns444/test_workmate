"""Tests for report generation functionality."""

from src.reports import MedianCoffeeReport, get_available_reports


class TestMedianCoffeeReport:
    """Tests for MedianCoffeeReport class."""

    def test_report_name(self) -> None:
        """Test that report name is correct."""
        report = MedianCoffeeReport()
        assert report.name == "median-coffee"

    def test_single_student_single_record(self) -> None:
        """Test median calculation for single student with single record."""
        report = MedianCoffeeReport()
        data = [{"student": "Alice", "coffee_spent": "100"}]
        result = report.generate(data)
        assert len(result) == 1
        assert result[0] == ("Alice", 100.0)

    def test_single_student_multiple_records(self) -> None:
        """Test median calculation for single student with multiple records."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Alice", "coffee_spent": "100"},
            {"student": "Alice", "coffee_spent": "200"},
            {"student": "Alice", "coffee_spent": "300"},
        ]
        result = report.generate(data)
        assert len(result) == 1
        assert result[0] == ("Alice", 200.0)

    def test_multiple_students(self) -> None:
        """Test median calculation for multiple students."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Alice", "coffee_spent": "100"},
            {"student": "Alice", "coffee_spent": "200"},
            {"student": "Bob", "coffee_spent": "300"},
            {"student": "Bob", "coffee_spent": "400"},
        ]
        result = report.generate(data)
        assert len(result) == 2
        assert ("Bob", 350.0) in result
        assert ("Alice", 150.0) in result

    def test_result_sorted_descending(self) -> None:
        """Test that results are sorted by spending in descending order."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Low", "coffee_spent": "50"},
            {"student": "High", "coffee_spent": "500"},
            {"student": "Medium", "coffee_spent": "200"},
        ]
        result = report.generate(data)
        assert result[0][0] == "High"
        assert result[1][0] == "Medium"
        assert result[2][0] == "Low"

    def test_invalid_coffee_spent_value(self) -> None:
        """Test that invalid coffee_spent values are skipped."""
        report = MedianCoffeeReport()
        data = [
            {"student": "Alice", "coffee_spent": "invalid"},
            {"student": "Alice", "coffee_spent": "100"},
        ]
        result = report.generate(data)
        assert len(result) == 1
        assert result[0] == ("Alice", 100.0)

    def test_empty_data(self) -> None:
        """Test handling of empty data."""
        report = MedianCoffeeReport()
        result = report.generate([])
        assert result == []

    def test_missing_student_field(self) -> None:
        """Test handling of records with missing student field."""
        report = MedianCoffeeReport()
        data = [{"coffee_spent": "100"}]
        result = report.generate(data)
        assert len(result) == 1
        assert result[0][0] == ""
        assert result[0][1] == 100.0


def test_get_available_reports() -> None:
    """Test that available reports dictionary is populated correctly."""
    reports = get_available_reports()
    assert "median-coffee" in reports
    assert isinstance(reports["median-coffee"], MedianCoffeeReport)
