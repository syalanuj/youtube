#!/bin/bash
# Run every downloaded model over all tasks (resumes where it left off).
cd "$(dirname "$0")"
for s in 0.5B 1.5B 3B 7B 14B; do
  python3 run.py $s
done
