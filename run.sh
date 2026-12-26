#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 verify.py
gcc -O2 -o anneal anneal.c -lm
