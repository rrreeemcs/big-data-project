# Big Data Project - reducer.py

"""
Performs the reducing portion of the mapped values
"""

#!/usr/bin/env python3
import sys
cur, total = None, 0
for line in sys.stdin:
    key, val = line.rstrip("\n").split("\t")
    if key != cur and cur is not None:
        print(f"{cur}\t{total}"); total = 0
    cur = key; total += int(val)
if cur is not None:
    print(f"{cur}\t{total}")