#!/usr/bin/env python3
"""Search agencies-lite.json: python3 scripts/lookup.py KMD"""
import json,sys,os
q=' '.join(sys.argv[1:]).lower()
if not q: print(__doc__); raise SystemExit
p=os.path.join(os.path.dirname(__file__),'..','is-it-kosher','data','agencies-lite.json')
d=json.load(open(p))
for a in d['agencies']:
 hay=' '.join(str(a.get(k,'')) for k in ('symbol','agency','name','sealDescriptor')).lower()
 hay+=' '+' '.join(a.get('aliases',[])).lower()+' '+' '.join(a.get('sealKeys',[])).lower()
 if q in hay:
  print(a.get('symbol') or a.get('name'),'|',a.get('agency') or a.get('name'),'|',a['status'],'|',a.get('sourceUrl',''))
