# SPDX-License-Identifier: MIT
# Copyright (c) 2026 WinPure
import csv, itertools, collections
from pathlib import Path
base=Path(__file__).resolve().parent
def read(name):
    with open(base/name,encoding="utf-8-sig",newline="") as f: yield from csv.DictReader(f)
gt={r["RecordID"]:r["CompanyNumber"] for r in read("ground_truth.csv")}
total=sum(n*(n-1)//2 for n in collections.Counter(gt.values()).values())
print("Experiment,TP,FP,FN,Precision,Recall,F1")
for file in sorted(base.glob("Experiment-*.csv")):
    groups=collections.defaultdict(set)
    for r in read(file.name): groups[r["Group ID"]].add(r["RecordID"])
    pairs=set(itertools.chain.from_iterable(itertools.combinations(sorted(v),2) for v in groups.values()))
    tp=sum(gt[a]==gt[b] for a,b in pairs); fp=len(pairs)-tp; fn=total-tp
    print(f"{file.stem},{tp},{fp},{fn},{100*tp/(tp+fp):.2f},{100*tp/total:.2f},{200*tp/(2*tp+fp+fn):.2f}")
