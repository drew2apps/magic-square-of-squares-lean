#!/bin/bash
# rev_108f: second batch (X over Q(zeta8), fractional predictions). Written with Claude (an AI model).
cd .
while ! grep -q ALLDONE pts.log; do sleep 10; done
while read -r P; do
  [ -z "$P" ] && continue
  echo "START $P $(date -u +%H:%M:%S)" >> pts.log
  timeout 600 python3 -I mypts.py "$P" >> pts.log 2>> pts.err
  echo "END $(date -u +%H:%M:%S) rc=$?" >> pts.log
done << 'LIST'
(2,1,2,('-30','0'),('8','8'))
(2,1,2,('-46','0'),('16','16'))
(2,1,2,('-18','0'),('2','2'))
(2,1,2,('-22','0'),('4','4'))
(2,1,2,('-30','16'),('8','8'))
LIST
echo ALLDONE2 >> pts.log
