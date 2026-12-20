import json,re,sys
D=json.loads(open('/tmp/kjv.json',encoding='utf-8-sig').read())
B={b['name'].lower():b for b in D}
def v(ref):
    m=re.match(r'(.+?) (\d+):(\d+)(?:-(\d+))?$',ref.strip()); bk,c,a,b=m.group(1).lower(),int(m.group(2)),int(m.group(3)),int(m.group(4) or m.group(3))
    t=' '.join(B[bk]['chapters'][c-1][i-1] for i in range(a,b+1))
    t=re.sub(r'\s+([,.;:?!])',r'\1',t); t=t.replace('’',"'").replace('‘',"'").replace('{','').replace('}','')
    return t.replace('LORD','Lord')
if __name__=='__main__':
    for r in sys.argv[1:]: print(r,'::',v(r))
