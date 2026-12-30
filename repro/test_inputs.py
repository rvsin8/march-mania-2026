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
    def test_ragged_later_record(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            for n,fields in REQUIRED.items():
                columns=sorted(fields)
                row=",".join("x" for _ in columns)
                (p/f"{n}.csv").write_text(",".join(columns)+"\n"+row+"\n"+row+"\n")
            report=check(p)
            self.assertTrue(all(v["rows"]==2 for v in report["files"].values()))
            target=p/"MTeams.csv"
            with target.open("a") as out:out.write("ragged\n")
            with self.assertRaisesRegex(ValueError,"MTeams.csv: ragged CSV record at line 4"):check(p)
if __name__=="__main__":unittest.main()
