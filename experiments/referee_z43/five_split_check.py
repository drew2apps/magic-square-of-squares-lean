"""Written by an AI model (z43), not read by a person.
Cross-check of five_local.py: boxes_split against boxes_generic at 17^2 and 29^1/29^2-free cases, and the time and
box count of boxes_split(37, 2).  Usage: python3 -I five_split_check.py"""
import sys, time
sys.path.insert(0, '.')
import five_local as F
for (p, N) in [(17, 2), (29, 2)]:
    t = time.time(); a = F.boxes_split(p, N); t1 = time.time() - t
    t = time.time(); b = F.boxes_generic(p, N); t2 = time.time() - t
    print(f'{p}^{N}: split {len(a)} boxes ({t1:.1f} s), generic {len(b)} boxes ({t2:.1f} s), equal: {a == b}')
t = time.time(); a = F.boxes_split(37, 2); print(f'37^2: split {len(a)} boxes, {time.time()-t:.1f} s')
t = time.time(); b = F.boxes_generic(37, 1); print(f'37^1: generic {len(b)} boxes, {time.time()-t:.1f} s')
