import sys,os,json,asyncio,subprocess;sys.path.insert(0,'.')
from text import *;import edge_tts
f,l=os.environ['F'],os.environ['L'];os.makedirs('out',exist_ok=True);R={}
L=dict(T[f][l]) if f!='cta' else {'cta':CTA[l]}
async def go(k,chunks,v,rate):
    for t in range(4):
        try:
            c=edge_tts.Communicate(' '.join(chunks),v,rate=rate,boundary='WordBoundary');b=b'';W=[]
            async for m in c.stream():
                if m['type']=='audio':b+=m['data']
                elif m['type']=='WordBoundary':W.append([m['offset']/1e7,(m['offset']+m['duration'])/1e7,m['text']])
            if len(b)>2000 and W:break
        except Exception as e:print(k,v,repr(e)[:200]);await asyncio.sleep(3)
    open('t.mp3','wb').write(b);subprocess.run(['ffmpeg','-y','-v','error','-i','t.mp3','-ar','24000','-ac','1',f'out/{k}.wav'],check=True);R[k]=W;print(k,len(W))
async def main():
    for k,c in L.items():
        if k in('title','ref'):continue
        if k[0]=='d':await go(k,c,DV[f][l][int(k[1])-1],'-4%')
        else:await go(k,c,NV[l],'-8%')
asyncio.run(main());json.dump(R,open('out/words.json','w'),ensure_ascii=False)
