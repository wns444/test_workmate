"""Command-line interface for WorkMate."""

import argparse
import sys
from typing import List, Optional

from tabulate import tabulate

from .data_loader import load_csv_files
from .reports import get_available_reports


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="workmate",
        description="Student exam preparation data analysis tool.",
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Paths to CSV files with student data.",
    )

    parser.add_argument(
        "--report",
        required=True,
        choices=list(get_available_reports().keys()),
        help="Type of report to generate.",
    )

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """
    Main entry point for the CLI.

    Args:
        argv: Command-line arguments (defaults to sys.argv[1:]).

    Returns:
        Exit code (0 for success, non-zero for errors).
    """
    parser = create_parser()
    args = parser.parse_args(argv)

    available_reports = get_available_reports()
    try:
        report = available_reports[args.report]
    except KeyError:
        print(f"Report {args.report} does not exist or not initializated")
        return 1
    except Exception as e:
        print(f"Error: failed to load report - {e}")
        return 1

    try:
        data = load_csv_files(args.files)
    except FileNotFoundError as e:
        print(f"Error: File not found - {e.filename}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error loading files: {e}", file=sys.stderr)
        return 1

    results = report.generate(data)

    if not results:
        print("No data to display.")
        return 0

    table_data = [[student, f"{value:.2f}"] for student, value in results]
    print(
        tabulate(
            table_data,
            headers=["Student", "Median Coffee Spent"],
            tablefmt="grid",
        )
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
