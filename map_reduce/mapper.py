# Big Data Project - mapper.py

"""
Performs the mapping for each job.
"""

#!/usr/bin/env python3
import sys, csv
from datetime import datetime

JOB = sys.argv[1]
YEARS = set(range(2015, 2026))          # or {2015, 2020, 2025}
ACTIVE = {"Failed for Rat Activity", "Failed for Rat Activity and Other Reason"}
SEASON = {12:"Winter",1:"Winter",2:"Winter",3:"Spring",4:"Spring",5:"Spring",
          6:"Summer",7:"Summer",8:"Summer",9:"Fall",10:"Fall",11:"Fall"}
DATE, ZIP, BORO, RESULT = 1, 5, 6, 7    # verify with: head -1 yourfile.csv

for row in csv.reader(sys.stdin):
    try:
        if row[0].startswith("JOB ID"):
            continue
        d = datetime.strptime(row[DATE].split()[0], "%m/%d/%Y")
        if d.year not in YEARS:
            continue
        boro = row[BORO].strip().upper()
        if boro in ("", "NUL"):
            continue
        active = row[RESULT].strip() in ACTIVE

        if JOB == "job5":                      # active rate: needs ALL inspections
            print(f"{boro},{d.year}\t1,{int(active)}")
        elif not active:
            continue
        elif JOB == "job1":                    # borough x year
            print(f"{boro},{d.year}\t1")
        elif JOB == "job2":                    # month and season
            print(f"M,{d.month:02d}\t1")
            print(f"S,{SEASON[d.month]}\t1")
        elif JOB == "job3":                    # borough x ZIP
            z = row[ZIP].strip()
            if z and z.upper() != "NUL":
                print(f"{boro},{z}\t1")
        elif JOB == "job4":                    # borough x season
            print(f"{boro},{SEASON[d.month]}\t1")
    except (ValueError, IndexError):
        continue