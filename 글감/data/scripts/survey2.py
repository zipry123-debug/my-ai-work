import sys, json, zipfile, collections, pickle
zp, out, cache = sys.argv[1:4]
def feats(f):
    if f is None: return {}
    if isinstance(f, dict): f=[f]
    d={}
    for x in f: d.setdefault(x['att'], x['val'])
    return d
z=zipfile.ZipFile(zp); rows=[]
for name in z.namelist():
    ents=json.load(z.open(name))['LexicalResource']['Lexicon']['LexicalEntry']
    for e in ents:
        d=feats(e.get('feat'))
        s=e.get('Sense') or []
        if isinstance(s,dict): s=[s]
        defs=[feats(x.get('feat')).get('definition','') for x in s]
        rows.append(dict(w=feats((e['Lemma'][0] if isinstance(e['Lemma'],list) else e['Lemma']).get('feat')).get('writtenForm'), pos=d.get('partOfSpeech'),
            unit=d.get('lexicalUnit'), lvl=d.get('vocabularyLevel'), cat=d.get('semanticCategory'),
            origin=d.get('origin'), defs=defs))
pickle.dump(rows, open(cache,'wb'))
c=collections.Counter((r['cat'],) for r in rows if r['pos']=='명사' and r['unit']=='단어')
lv=collections.Counter(r['lvl'] for r in rows if r['pos']=='명사' and r['unit']=='단어')
with open(out,'w',encoding='utf-8') as f:
    f.write(f"total {len(rows)}\nnoun levels {lv.most_common()}\n")
    for k,v in sorted(c.items(), key=lambda x:str(x[0])): f.write(f"{v}\t{k[0]}\n")
