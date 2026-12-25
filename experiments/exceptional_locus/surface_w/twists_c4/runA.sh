# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
for k in 41 73 89 97 113 137 5233 617 977; do timeout 100 python3 -I c4check.py $k 2 30 3 60; done
for k in 50881 67609 110449 266377 1513 602809; do timeout 100 python3 -I c4check.py $k 2 30 3 60; done
