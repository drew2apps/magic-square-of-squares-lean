#!/bin/bash
# rev_108f: own informative points, one per process. Written with Claude (an AI model).
cd .
while read -r P; do
  [ -z "$P" ] && continue
  echo "START $P $(date -u +%H:%M:%S)" >> pts.log
  timeout 600 python3 -I mypts.py "$P" >> pts.log 2>> pts.err
  echo "END $(date -u +%H:%M:%S) rc=$?" >> pts.log
done << 'LIST'
(2,1,None,('0','2'),(0,0))
(2,1,None,('-2','4'),(0,0))
(2,1,None,('-2/3','0'),(0,0))
(2,1,None,('2','0'),(0,0))
(2,1,None,('-2','0'),(0,0))
(2,1,None,('0','0'),(0,0))
(4,1,None,('2','0'),(0,0))
(4,1,None,('-2/3','0'),(0,0))
(4,1,None,('-2','4'),(0,0))
(4,1,None,('-2','0'),(0,0))
(4,1,None,('0','0'),(0,0))
(4,1,None,('0','2'),(0,0))
(8,1,None,('0','2'),(0,0))
(8,1,None,('2','0'),(0,0))
(8,1,None,('-2/3','0'),(0,0))
(8,1,None,('-2','4'),(0,0))
(16,1,None,('0','2'),(0,0))
(16,1,None,('2','0'),(0,0))
(2,1,7,('-3','0'),(0,1))
(2,1,7,('-1','3'),(1,1))
(2,1,7,('0','1'),(1,0))
(4,1,7,('0','1'),(1,0))
(4,1,7,('1/3','0'),(0,1))
LIST
echo ALLDONE >> pts.log
