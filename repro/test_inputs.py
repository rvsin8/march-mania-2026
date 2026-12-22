import unittest,tempfile
from pathlib import Path
from .check_data import check,REQUIRED
class TestDataGate(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaisesRegex(FileNotFoundError,"MRegularSeasonDetailedResults.csv"):check(Path(t))
    def test_wrong_schema(self):
        # Deliberately invalid, temporary headers only; never used as model data.
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            for n in REQUIRED:(p/f"{n}.csv").write_text("INVALID\n1\n")
            with self.assertRaisesRegex(ValueError,"missing/duplicate"):check(p)
if __name__=="__main__":unittest.main()
