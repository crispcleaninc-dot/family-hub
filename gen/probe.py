from huggingface_hub import HfApi
from gradio_client import Client
import json
api=HfApi(); seen=[]
for q in ["talking head","talking face","lip sync","lipsync","sonic","hallo","echomimic","liveportrait","sadtalker","audio driven portrait","avatar","fantasytalking","omniavatar","multitalk","infinitetalk","latentsync","float"]:
    try:
        for s in api.list_spaces(search=q, sort="likes", limit=12):
            if s.id not in seen: seen.append(s.id)
    except Exception as e: print("search",q,e)
out=[]
for sid in seen:
    try:
        info=api.space_info(sid); st=info.runtime.stage if info.runtime else None; hw=info.runtime.hardware if info.runtime else None
        likes=info.likes
    except Exception as e: st=hw=None; likes=0
    if st!="RUNNING": continue
    rec={"id":sid,"likes":likes,"hw":str(hw)}
    try:
        c=Client(sid, verbose=False); a=c.view_api(return_format='dict',print_info=False)
        eps={k:[(p['parameter_name'],p.get('python_type',{}).get('type','')) for p in v['parameters']] for k,v in a.get('named_endpoints',{}).items()}
        rec["eps"]=eps
    except Exception as e: rec["err"]=str(e)[:120]
    out.append(rec); print(json.dumps(rec)[:700], flush=True)
open('out/probe.json','w').write(json.dumps(out,indent=1))
