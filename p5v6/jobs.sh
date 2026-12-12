#!/bin/bash
# jobs.sh start [assets-module] | stop : run the three cleanup jobs in the background, logging to jobs.log
cd "$(dirname "$0")"
if [ "$1" = stop ]; then [ -f jobs.pids ] && kill $(cat jobs.pids) 2>/dev/null; rm -f jobs.pids; exit 0; fi
: > jobs.pids
for j in job_account job_groups ${2:-job_assets_v1}; do setsid nohup python -u $j.py >> jobs.log 2>&1 & echo $! >> jobs.pids; done
sleep 2; echo "jobs running: job_account job_groups ${2:-job_assets_v1}"
