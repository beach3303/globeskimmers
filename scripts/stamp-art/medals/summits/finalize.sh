#!/bin/bash
# Last steps, in order. Safe to run again: every step skips what it already has.
cd "$(dirname "$0")"
python3 build.py > build.log 2>&1
python3 select_final.py > select.log
python3 dem_check.py final > dem_final.log 2>&1      # elevation model for points that are new or have moved
python3 select_final.py > select.log
python3 point_repair.py > point_repair_final.log 2>&1 # search again around doubtful points
python3 build.py > build.log 2>&1
python3 select_final.py > select.log
python3 dem_check.py final >> dem_final.log 2>&1      # the moved points once more
python3 select_final.py > select.log
python3 make_readme.py
echo FINALIZE_DONE >> dem_final.log
