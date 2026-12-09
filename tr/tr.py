import json, os, sys, torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
K, N = int(os.environ['K']), int(os.environ['N'])
items = json.load(open('tr/items.json'))[K::N]
M = 'facebook/nllb-200-distilled-1.3B'
tok = AutoTokenizer.from_pretrained(M, src_lang='eng_Latn'); mdl = AutoModelForSeq2SeqLM.from_pretrained(M); mdl.eval()
CODE = {'fr': 'fra_Latn', 'sw': 'swh_Latn', 'es': 'spa_Latn'}
out = {}
torch.set_num_threads(4)
for lang in ('es', 'fr', 'sw'):
    todo = [it for it in items if lang in it[3]]
    for i in range(0, len(todo), 8):
        b = todo[i:i + 8]
        enc = tok([x[2] for x in b], return_tensors='pt', padding=True, truncation=True, max_length=256)
        with torch.no_grad():
            g = mdl.generate(**enc, forced_bos_token_id=tok.convert_tokens_to_ids(CODE[lang]), max_new_tokens=300, num_beams=2)
        for x, y in zip(b, tok.batch_decode(g, skip_special_tokens=True)):
            out[f'{lang}:{x[0]}:{x[1]}'] = y
        print(lang, i, flush=True)
os.makedirs('out', exist_ok=True); json.dump(out, open(f'out/tr_{K}.json', 'w'), ensure_ascii=False, indent=0)
