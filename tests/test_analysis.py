
import unittest
import pandas as pd
import tempfile
import subprocess
import sys
import os
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parents[1]
ANALYSIS_FILE = PROJECT_FOLDER / "analysis.py"


class TestExpenseAnalysis(unittest.TestCase):

    def run_analysis(self, data):

        with tempfile.TemporaryDirectory() as temp_folder:

            df = pd.DataFrame(data)
            df.to_csv(
                Path(temp_folder) / "expenses.csv",
                index=False
            )

            env = os.environ.copy()
            env["MPLBACKEND"] = "Agg"

            result = subprocess.run(
                [sys.executable, str(ANALYSIS_FILE)],
                cwd=temp_folder,
                capture_output=True,
                text=True,
                env=env
            )

            # Read the cleaned file before temporary folder is deleted
            cleaned = None

            clean_file = Path(temp_folder) / "clean.csv"

            if clean_file.exists():
                cleaned = pd.read_csv(clean_file)

            return result, cleaned

    # NORMAL TEST
    def test_normal_expense_data(self):

        data = {
            "Date": ["2026-12-01", "2026-12-02", "2026-12-02"],
            "Category": ["Food", "Travel", "Travel"],
            "Description": ["Breakfast", "Bus fare", "Bus fare"],
            "Amount": [100, 50, 50]
        }

        result, cleaned = self.run_analysis(data)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(cleaned)

        self.assertEqual(len(cleaned), 2)
        self.assertEqual(cleaned["Amount"].isnull().sum(), 0)
        self.assertEqual(cleaned.duplicated().sum(), 0)

    # BOUNDARY TEST
    def test_single_expense_record(self):

        data = {
            "Date": ["2026-12-01"],
            "Category": ["Food"],
            "Description": ["Breakfast"],
            "Amount": [100]
        }

        result, cleaned = self.run_analysis(data)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(cleaned)

        self.assertEqual(len(cleaned), 1)
        self.assertEqual(cleaned["Amount"].iloc[0], 100)

    # TEST FOR MISSING AMOUNT VALUES
    def test_missing_amount_values(self):

        data = {
            "Date": ["2026-12-01", "2026-12-02"],
            "Category": ["Food", "Travel"],
            "Description": ["Breakfast", "Bus fare"],
            "Amount": [100, None]
        }

        result, cleaned = self.run_analysis(data)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(cleaned)
        self.assertEqual(cleaned["Amount"].isnull().sum(), 0)

    # TEST FOR EMPTY DATASET
    def test_empty_dataset(self):

        data = {
            "Date": [],
            "Category": [],
            "Description": [],
            "Amount": []
        }

        result, cleaned = self.run_analysis(data)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(cleaned)
        self.assertEqual(len(cleaned), 0)
        
if __name__ == "__main__":
    unittest.main()
