#!/usr/bin/env python3
"""Append verified facts to src/data/facts/<platform>.json and src/data/platforms.json (idempotent).
Usage: python3 tools/add_facts.py tools/facts_2026-12-06.json
Spec: {"<platform-id>": [{"id","text","source","source_type","checked"}]}
(build_data.py is not re-run: it is behind the hand-edited JSON.)"""
import json, sys
spec = json.load(open(sys.argv[1], encoding='utf8'))
plat = json.load(open('src/data/platforms.json', encoding='utf8'))
for pid, facts in spec.items():
    ff = f'src/data/facts/{pid}.json'
    fd = json.load(open(ff, encoding='utf8'))
    p = next(x for x in plat['platforms'] if x['id'] == pid)
    for f in facts:
        ex = next((x for x in fd['facts'] if x['id'] == f['id']), None)
        if ex: ex.update(f)
        else: fd['facts'].append(f)
        p['fact_index'][f['id']] = {'text': f['text'], 'source': f['source'], 'checked': f['checked']}
    json.dump(fd, open(ff, 'w', encoding='utf8'), indent=2, ensure_ascii=False); open(ff, 'a').write('\n')
json.dump(plat, open('src/data/platforms.json', 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('ok')
