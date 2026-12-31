import hashlib
from hype import H,Q
def key(t): return hashlib.md5(t.encode()).hexdigest()[:10]
def lines(): return H+[x for q in Q for x in q]
COUNT=[]
