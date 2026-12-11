"""Valida los ficheros de roscos (fuentes/*.txt) y genera roscos.json.
Formato: '## AAAA-MM-DD' y debajo 27 líneas 'LETRA|E o C|pista|respuesta1;respuesta2'."""
import json,re,sys,unicodedata,os
LET=list('ABCDEFGHIJKLMNÑOPQRSTUVWXYZ')
def norm(s):
    s=s.lower().replace('ñ','\1');s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)!='Mn').replace('\1','ñ')
    return re.sub(r'[^a-zñ]','',s)
base=os.path.dirname(os.path.abspath(__file__));out=os.path.join(base,'..','roscos.json')
data=json.load(open(out)) if os.path.exists(out) else {}
errs=[]
CATS=['general','geografia','historia','futbol']
for d in data.values():
    for k in [k for k in d if k not in CATS]:del d[k]
for cat in CATS:
    f=os.path.join(base,cat+'.txt')
    if not os.path.exists(f):continue
    day=None;cur={}
    blocks={}
    for ln in open(f,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip():continue
        if ln.startswith('## '):day=ln[3:].strip();blocks[day]=[];continue
        p=ln.split('|')
        if len(p)!=4:errs.append(f'{cat} {day}: línea mal formada: {ln}');continue
        l,t,c,a=p;ans=[x.strip() for x in a.split(';') if x.strip()]
        blocks[day].append([l,t,c.strip(),ans])
    for day,items in blocks.items():
        if [x[0] for x in items]!=LET:errs.append(f'{cat} {day}: letras {"".join(x[0] for x in items)}')
        seen=set()
        for l,t,c,ans in items:
            n=norm(ans[0]);L=norm(l)
            if t not in 'EC':errs.append(f'{cat} {day} {l}: tipo {t}')
            if t=='E' and not n.startswith(L):errs.append(f'{cat} {day} {l}: «{ans[0]}» no empieza por {l}')
            if t=='C' and L not in n:errs.append(f'{cat} {day} {l}: «{ans[0]}» no contiene {l}')
            if n in seen:errs.append(f'{cat} {day}: respuesta repetida {ans[0]}')
            seen.add(n)
        data.setdefault(day,{})[cat]=items
if errs:print('\n'.join(errs));sys.exit(1)
json.dump(dict(sorted(data.items())),open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print('OK',len(data),'días;',{c:sum(1 for d in data.values() if c in d) for c in CATS})
