import sys,pickle,re,json
sys.path.insert(0,'.')
from mapcat import REV
from exclude import EX
rows=pickle.load(open(sys.argv[1],'rb'))
BAD=re.compile(r'낮잡|얕잡|속되게|비하|놀림|놀리는|욕으로|천하게|홀하게')
LV={'초급':0,'중급':1,'고급':2,'없음':3}
res={k:{} for k in ['사람','사물','장소','자연','음식','동식물']}
dropped=[]
for r in rows:
    c=REV.get(r['cat']); w=r['w']
    if not c or r['pos']!='명사' or r['unit']!='단어' or r['lvl'] not in LV or not w: continue
    w=re.sub(r'[\^\-]','',w)
    if not re.fullmatch(r'[가-힣 ]+',w): dropped.append((w,'문자')); continue
    if r['defs'] and BAD.search(r['defs'][0]): dropped.append((w,'비하')); continue
    if w in res[c]: continue
    if w in EX[c]: dropped.append((w,'제외')); continue
    res[c][w]=r['defs'][0] if r['defs'] else ''
json.dump(res,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=0)
with open(sys.argv[3],'w',encoding='utf-8') as f:
    for c,d in res.items(): f.write(f"## {c} {len(d)}\n"+' '.join(sorted(d))+"\n")
    f.write("## dropped\n"+' '.join(f'{w}({why})' for w,why in dropped)+"\n")
