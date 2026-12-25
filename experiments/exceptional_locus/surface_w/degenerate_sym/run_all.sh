#!/bin/sh
# Written with Claude (an AI model). Tier D. Reproduces the c0sym certificates and checks (about 2 minutes).
set -e
cd "$(dirname "$0")"
python3 -I xcheck_repo.py            > logs/xcheck_repo.log 2>&1
python3 -I lemma_s_check.py          > logs/lemma_s_check.log 2>&1
python3 -I check_sr.py               > logs/check_sr.log 2>&1
python3 -I check_lr.py               > logs/check_lr.log 2>&1
python3 -I check_zform.py            > logs/check_zform.log 2>&1
python3 -I smallrho.py cert 0.0001 0.1 400            > logs/cert_SR.log 2>&1
python3 -I largerho.py cert 0.891125 0.999999999999 600 0.25 > logs/cert_LR.log 2>&1
python3 -I general.py cert 0.1 0.995 300 0.1,0.18,0.25 > logs/cert_G.log 2>&1
python3 -I envelope.py 400           > logs/envelope_G.log 2>&1
python3 -I fibres108_sym.py          > logs/fibres108_sym.log 2>&1
