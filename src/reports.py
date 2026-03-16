"""Report generators for student data analysis."""

from abc import ABC, abstractmethod
from collections import defaultdict
from statistics import median


class Report(ABC):
    """Base class for all reports."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the report name."""
        return ""

    @abstractmethod
    def generate(self, data: list[dict[str, str]]) -> list[tuple[str, float]]:
        """
        Generate report from data.

        Args:
            data: List of student records.

        Returns:
            List of tuples (student_name, value) sorted by value descending.
        """
        return []


class MedianCoffeeReport(Report):
    """Report showing median coffee spending per student."""

    @property
    def name(self) -> str:
        return "median-coffee"

    def generate(self, data: list[dict[str, str]]) -> list[tuple[str, float]]:
        """
        Calculate median coffee spending for each student.

        Args:
            data: List of student records with coffee_spent field.

        Returns:
            List of (student_name, median_spending) sorted by spending descending.
        """
        student_spending: dict[str, list[float]] = defaultdict(list)

        for record in data:
            student = record.get("student", "")
            coffee_spent = record.get("coffee_spent", "0")
            try:
                spending = float(coffee_spent)
                student_spending[student].append(spending)
            except ValueError:
                continue

        result = [
            (student, median(spending_list))
            for student, spending_list in student_spending.items()
            if spending_list
        ]

        return sorted(result, key=lambda x: x[1], reverse=True)


def get_available_reports() -> dict[str, Report]:
    """Return a dictionary of available reports."""
    reports: list[Report] = [
        MedianCoffeeReport(),
    ]
    return {report.name: report for report in reports}
