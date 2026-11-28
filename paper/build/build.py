import re,sys,subprocess
src=sys.argv[1]; out=sys.argv[2]
s=open(src,encoding='utf-8').read()
title=s.split('\n')[0].lstrip('# ').strip()
body=s[s.index('## Abstract'):]
abstract=body.split('## 1. Introduction')[0].replace('## Abstract','').strip()
rest='## 1. Introduction'+body.split('## 1. Introduction',1)[1]
# references: strip keys, sort
pre,refs=rest.split('## References',1)
items=re.findall(r'^- `[^`]+` — (.*)$',refs,re.M)
items=sorted(items,key=lambda x: re.sub(r'[^A-Za-z]','',x).lower())
rest=pre+'## References\n\n'+'\n'.join('- '+i for i in items)+'\n'
rest=re.sub(r'^### ','## ',re.sub(r'^## ','# ',rest,flags=re.M),flags=re.M)
meta=f'---\ntitle: "{title}"\nauthor: "Richard Bélisle (Tabarnakus) — Independent researcher, Québec, Canada"\ndate: "Preprint v1.0 · 28 November 2026"\nabstract: |\n'+'\n'.join('  '+l for l in abstract.split('\n'))+'\n---\n\n'
open('paper.md','w',encoding='utf-8').write(meta+rest)
r=subprocess.run(['pandoc','paper.md','-o',out,'--pdf-engine=xelatex','-H','header.tex','-V','geometry:margin=2.3cm','-V','fontsize=10pt','-V','colorlinks=true','-V','linkcolor=blue','-V','urlcolor=blue'],capture_output=True,text=True)
print(r.returncode, r.stderr[-800:], len(items),'refs')
