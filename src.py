import subprocess,sys,json,os,time
from script import lines,key,COUNT
i,n=int(sys.argv[1]),int(sys.argv[2]); L=lines()[i::n]; os.makedirs('w',exist_ok=True); os.makedirs('out/vc',exist_ok=True)
V='en-US-AvaMultilingualNeural'
def tts(t,o,rate='+15%',pitch='+20Hz'):
    for k in range(6):
        try: subprocess.run(['edge-tts','--voice',V,'--rate='+rate,'--pitch='+pitch,'--text',t,'--write-media',o+'.mp3'],check=True); break
        except Exception: time.sleep(6)
    subprocess.run(['ffmpeg','-y','-v','error','-i',o+'.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',o+'.wav'],check=True)
def dur(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
idx=[];parts=[];T=0.0
subprocess.run('ffmpeg -y -v error -f lavfi -i anullsrc=r=44100:cl=mono -t 0.8 w/gap.wav',shell=True,check=True)
for l in L:
    k=key(l); tts(l,'w/'+k); d=dur('w/%s.wav'%k); idx.append([k,round(T,3),round(d,3)]); parts+=['w/%s.wav'%k,'w/gap.wav']; T+=d+0.8
if i==0:
    for j,c in enumerate(COUNT):
        tts(c,'w/c%d'%j,'+0%','+18Hz'); subprocess.run(['ffmpeg','-y','-v','error','-i','w/c%d.wav'%j,'-af','apad','-t','1.0','w/d%d.wav'%j],check=True); parts.append('w/d%d.wav'%j); idx.append(['count%d'%j,round(T,3),1.0]); T+=1.0
open('w/l.txt','w').write(''.join("file '%s'\n"%os.path.abspath(p) for p in parts))
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','w/l.txt','-c:a','pcm_s16le','src.wav'],check=True)
json.dump(idx,open('out/vc/idx%d.json'%i,'w'))
