"""Write the photo edit sheet from segments_ceo.json + audio timings. usage: python3 edit_sheet.py NAME"""
import json, sys, os
from ceo_data import C
NAME = sys.argv[1]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
segs = json.load(open(os.path.join(os.path.dirname(__file__), 'segments_ceo.json'))); tim = json.load(open(f'{ROOT}/audio/{NAME}.timings.json'))
total = tim[-1]['end'] + 1.5; ts = lambda s: f'{int(s//60)}:{s%60:05.2f}'
out = ['PHOTO EDIT SHEET: ' + NAME, '', 'Canvas 1920x1080. Photo box: left 1226, top 156, size 468x468 (square). Crop each photo to a square, face centred.',
       'Each photo covers the placeholder from the start time to the end time below (the box slides up 60px in the first 0.8s of each card; start the photo 0.8s in, or add a matching slide).',
       'Use only photos you have the right to use: Wikimedia Commons photos with a CC BY / CC BY-SA / public domain license are the safe free option. Put each credit in the description (template at the bottom).', '']
cred = []
for i, sg in enumerate(segs):
    if sg['kind'] != 'card': continue
    a = 0.0 if i == 0 else tim[i]['start'] - 0.15; b = tim[i + 2]['start'] - 0.15 if i + 2 < len(tim) else total
    r = sg['data']['r']; c = [x for x in C if x[0] == r][0]
    out.append(f'#{r:>2}  {c[1]:<20} ({c[2]})   {ts(a)} -> {ts(b)}'); cred.append(f'#{r} {c[1]}: "<title>" by <author>, <license>, via Wikimedia Commons')
out += ['', 'DESCRIPTION CREDITS TEMPLATE (paste under Sources, fill in from each photo\'s Commons page):'] + cred
open(f'/home/claude/{NAME}_photo_edit_sheet.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[:12]))
