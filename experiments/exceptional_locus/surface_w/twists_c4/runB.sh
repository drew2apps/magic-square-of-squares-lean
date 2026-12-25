# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
while read k al be; do timeout 300 python3 -I boxk_qt.py $al $be 20; done < pis.txt
