# Big Data Project - topz.py

"""
Post-processing script specifically for Job 3 that ranks the ZIP codes
"""

#!/usr/bin/env python3
import sys, collections
by = collections.defaultdict(list)
for line in sys.stdin:
    k, c = line.rstrip("\n").split("\t")
    boro, z = k.split(",")
    by[boro].append((int(c), z))
for b in sorted(by):
    for c, z in sorted(by[b], reverse=True)[:5]:
        print(b, z, c, sep="\t")