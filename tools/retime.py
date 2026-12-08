"""Fit a Short's animation timeline to its narration.
usage: python3 tools/retime.py specs/<name>.json   (needs audio/<name>.timings.json)
Each on-screen line starts when its narration line starts; every other time in the spec is
mapped with the same piecewise-linear warp, so animations stay in step with what is being said."""
import json, sys, os
p = sys.argv[1]; sp = json.load(open(p))
T = json.load(open(os.path.join('audio', sp['name'] + '.timings.json')))
B = sp['beats']; assert len(T) == len(B), 'one narration line per on-screen line'
old = [b['a'] for b in B] + [sp.get('duration_unvoiced', sp['duration'])]
new = [0.0] + [round(x['start'], 3) for x in T[1:]]
D = round(T[-1]['end'] + (0.42 if sp.get('seamless') else 1.4), 2)
if sp.get('seamless'): D = round(round(D * 30) / 30, 4)
new.append(D)
def w(t):
    for i in range(len(old) - 1):
        if t <= old[i + 1] or i == len(old) - 2:
            k = (t - old[i]) / (old[i + 1] - old[i]); return round(new[i] + k * (new[i + 1] - new[i]), 3)
dur = lambda a, d: round(w(a + d) - w(a), 3)
sp.setdefault('duration_unvoiced', sp['duration'])
for i, b in enumerate(B):
    b['a'] = new[i]; b['b'] = new[i + 1]
sp['duration'] = D
sc = sp['scene']
if 'counters' in sp: sp['counters'] = [[w(a), w(b)] for a, b in sp['counters']]
if sc == 'coffee':
    for s in sp['steps'][1:]: s['dur'] = dur(s['at'], s['dur']); s['at'] = w(s['at'])
    sp['steps'][-1]['at'] = round(D - .9, 3); sp['steps'][-1]['dur'] = .6
if sc == 'cc': sp['drawA'] = [w(x) for x in sp['drawA']]; sp['drawB'] = [w(x) for x in sp['drawB']]
if sc == 'raise': sp['fill'] = [w(x) for x in sp['fill']]
if sc == 'loan': sp['tl'] = [w(x) for x in sp['tl']]
if sc == 'pay':
    s0, s1, iv = sp['split']; sp['split'] = [w(s0), w(s1), round((w(s1 + 3 * iv) - w(s1)) / 3, 3)]
if sc == 'subs':
    s0, iv, s2, s3 = sp['tl']; sp['tl'] = [w(s0), round((w(s0 + 3 * iv) - w(s0)) / 3, 3), w(s2), w(s3)]
if sc == 'splitnum':
    for st in sp['states'][1:]:
        if 'dur' in st: st['dur'] = dur(st['at'], st['dur'])
        st['at'] = w(st['at'])
if sp.get('seamless') and sc == 'splitnum':
    back = dict(sp['states'][0]); back['at'] = round(D - .75, 3); back['dur'] = .6
    sp['states'] = [x for x in sp['states'] if not x.get('back')] + [dict(back, back=True)]
    if 'counters' in sp: sp['counters'].append([round(D - .75, 3), round(D - .15, 3)])
sp['voiced'] = True
json.dump(sp, open(p, 'w'), indent=1); print(sp['name'], 'duration', D)
