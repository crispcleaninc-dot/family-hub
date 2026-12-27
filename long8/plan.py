# The spoken script of one long program: plan(date, angle) -> ordered parts, each with its voice lines.
# Shared by f5run.py (makes her voice copy for every line) and long8.py (builds the video).
import json, hashlib, os
J = json.load(open(os.path.join(os.path.dirname(__file__), 'days.json')))
def key(t): return 'v' + hashlib.md5(t.encode()).hexdigest()[:12]
def fill(t, X, **kw):
    return t.format(day=X['day'], book=X['book'], spoken=X['spoken'], context=X['context'], where=X['where'], **kw)
def plan(date, angle):
    X = J['days'][date]; A = J['angles'][angle]; L = J['lines']
    rec = X['recap'].get(A['recap']) or X['recap']['short']
    qs = X['questions'].get(A['q']) or list(X['questions'].values())[0]
    pr = X['prayer'].get(A['prayer']) or X['prayer']['day']
    P = []
    P.append(dict(part='Welcome', title='Welcome · Day %d · %s' % (X['day'], X['book']), lines=[fill(L['welcome'][angle], X)]))
    P.append(dict(part="Today's Reading", title="Today's Reading · %s (KJV)" % X['book'], lines=[fill(L['read'][angle], X)]))
    P.append(dict(part='What Just Happened', title='What Just Happened · %s' % X['book'], lines=[fill(L['recap'][angle], X)] + rec))
    P.append(dict(part='Wisdom Reels', title="Wisdom Reels for Today's Reading", lines=[fill(L['reels'][angle], X)]))
    P.append(dict(part='The Modern-Day Take', title='The Modern-Day Take', lines=[fill(L['modern'][angle], X)] + [X['modern'][m][2] for m in A['modern']]))
    P.append(dict(part='Reflect, Pray, Respond', title='Reflect · Pray · Respond',
                  lines=[fill(L['reflect'], X, q=' '.join(qs))] + pr + [L['invite']], questions=qs, prayer=pr))
    P.append(dict(part='Key Verses & Gospel Music', title="Today's Key Verses · Gospel Music", lines=[L['music']]))
    return X, A, P
def tie_lines(date):
    X = J['days'][date]; return [t for v in X['tie'].values() for t in v]
def all_lines(date, angle):
    X, A, P = plan(date, angle); out = [t for p in P for t in p['lines']]
    out += [t for tp, v in X['tie'].items() if tp in X['topics'] or tp in A['topics_extra'] for t in v]
    seen, res = set(), []
    for t in out:
        if t not in seen: seen.add(t); res.append((key(t), t))
    return res
import re
def sentences(t):
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+', t) if x.strip()]
def f5_lines(date, angle):
    """Her voice copy is slow on free runners (~8 min a line), so it is spent where she speaks between parts:
    the short bridges first, then the welcome, the prayer and the invitation. Everything else uses the second narrator."""
    X, A, P = plan(date, angle)
    first = [P[1]['lines'][0], P[2]['lines'][0], P[3]['lines'][0], P[4]['lines'][0], P[6]['lines'][0]]
    rest = [P[0]['lines'][0]] + P[5]['prayer'] + [P[5]['lines'][-1]]
    out, seen = [], set()
    for t in first + rest:
        for s in sentences(t):
            if s not in seen: seen.add(s); out.append((key(s), s))
    return out
if __name__ == '__main__':
    import sys
    for k, t in all_lines(sys.argv[1], sys.argv[2]): print(k, len(t), t[:70])
