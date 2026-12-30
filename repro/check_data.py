"""Validate exact 2026 competition file layout without accessing Kaggle credentials or making up inputs."""
import argparse,csv,hashlib,json
from pathlib import Path
BASIC={"Season","DayNum","WTeamID","LTeamID","WScore","LScore"}
DETAIL=BASIC|{p+k for p in ("W","L") for k in ("FGA","OR","TO","FTA","FGA3","DR")}
REQUIRED={
 "Cities":{"CityID","City","State"},"Conferences":{"ConfAbbrev","Description"},
 "MTeams":{"TeamID","TeamName"},"WTeams":{"TeamID","TeamName"},
 "MSeasons":{"Season"},"WSeasons":{"Season"},
 "MRegularSeasonCompactResults":BASIC,"WRegularSeasonCompactResults":BASIC,
 "MRegularSeasonDetailedResults":DETAIL,"WRegularSeasonDetailedResults":DETAIL,
 "MNCAATourneyCompactResults":BASIC,"WNCAATourneyCompactResults":BASIC,
 "MNCAATourneyDetailedResults":DETAIL,"WNCAATourneyDetailedResults":DETAIL,
 "MNCAATourneySeeds":{"Season","Seed","TeamID"},"WNCAATourneySeeds":{"Season","Seed","TeamID"},
 "MMasseyOrdinals":{"Season","RankingDayNum","SystemName","TeamID","OrdinalRank"},
 "MTeamCoaches":{"Season","TeamID"},"MTeamConferences":{"Season","TeamID","ConfAbbrev"},
 "WTeamConferences":{"Season","TeamID","ConfAbbrev"},"MNCAATourneySlots":{"Season","Slot","StrongSeed","WeakSeed"},
 "SampleSubmissionStage1":{"ID","Pred"},"SampleSubmissionStage2":{"ID","Pred"}
}
def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        while b:=f.read(1<<20):h.update(b)
    return h.hexdigest()
def check(directory):
    d=Path(directory);missing=[f"{n}.csv" for n in REQUIRED if not (d/f"{n}.csv").is_file()]
    if missing:raise FileNotFoundError("Missing competition inputs: "+", ".join(missing)+". Original data require authorized Kaggle competition access. No data generated.")
    report={}
    for key,required in REQUIRED.items():
        p=d/f"{key}.csv"
        with p.open(newline="",encoding="utf-8-sig") as f:
            reader=csv.reader(f, strict=True);header=next(reader,[])
            if len(header)!=len(set(header)) or not required<=set(header):raise ValueError(f"{p.name}: missing/duplicate columns {sorted(required-set(header))}")
            count=0
            for row in reader:
                count+=1
                if len(row)!=len(header):raise ValueError(f"{p.name}: ragged CSV record at line {reader.line_num}")
            if count==0:raise ValueError(f"{p.name}: empty input")
        report[p.name]={"bytes":p.stat().st_size,"sha256":digest(p),"header":header,"rows":count}
    return {"competition":"march-machine-learning-mania-2026","files":report,"status":"input structure, record counts and bytes only; not a model rerun"}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("dataset_dir",type=Path);p.add_argument("--output",type=Path)
    a=p.parse_args();r=json.dumps(check(a.dataset_dir),indent=2)+"\n"
    if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(r)
    print(r)
