#!/bin/bash
# rev_108f: run own informative points one per process (timeout 600 s each). Written with Claude (an AI model).
cd .
for P in "(2,1,None,('0','2'),(0,0))" "(2,1,None,('-2','4'),(0,0))" "(2,1,None,('-2/3','0'),(0,0))" \
         "(2,1,7,('-3','0'),(0,1))" "(2,1,7,('-1','3'),(1,1))" "(2,1,7,('0','1'),(1,0))"; do
  echo "START $P $(date -u +%H:%M:%S)" >> pts.log
  timeout 600 python3 -I mypts.py "$P" >> pts.log 2>> pts.err
  echo "END $(date -u +%H:%M:%S) rc=$?" >> pts.log
done
