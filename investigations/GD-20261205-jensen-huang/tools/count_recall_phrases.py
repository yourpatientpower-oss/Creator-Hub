import re,glob,os,sys,collections
d=sys.argv[1]
def norm(s):
    s=s.replace('’',"'").replace('‘',"'")
    s=re.sub(r'(?<![A-Za-z])[|!1](?=\s|\'|$)','I',s)        # OCR: "| don't" -> "I don't", "that! recall"
    s=re.sub(r'(\w)!(\w)',r'\1 I \2',s)                       # "Notthat!Irecall" partial
    s=re.sub(r'that!',"that I",s)
    s=s.replace('Idonot','I do not').replace('Notthat','Not that')
    return s
turns=[]  # (page, speaker, text)
for f in sorted(glob.glob(d+'/p*.txt')):
    pg=int(os.path.basename(f)[1:4]); src=open(f[:-4]+'.src').read().strip()
    cur=None
    for raw in open(f):
        line=norm(raw.strip())
        line=re.sub(r'^\d{1,2}\s+','',line)                   # strip line numbers (text-layer pages)
        if not line or re.fullmatch(r'\d{1,3}',line): continue
        m=re.match(r'^(Q|A)[\s_.=]+(.*)',line)
        m2=re.match(r'^((?:Mr|Ms|Mrs|Chairman|Chairwoman)\.?\s+[A-Z][\w-]+)\.\s*(.*)',line)
        m3=re.match(r'^(?:P\||Pe|PF|ME\w*|BE\w*|p\b|PB)\s*(.*)',line)
        if m: cur=['HUANG' if m.group(1)=='A' else 'QUESTIONER',m.group(2)]; turns.append((pg,src,cur)); continue
        if m2:
            who=m2.group(1); cur=['HUANG' if 'Huang' in who else who,m2.group(2)]; turns.append((pg,src,cur)); continue
        if m3 and len(line)<200 and src=='OCR' and m3.group(1)[:1].isupper():
            cur=['STAFF(redacted)',m3.group(1)]; turns.append((pg,src,cur)); continue
        if cur: cur[1]+=' '+line
pats={
 'I do not recall':r"\bI do not recall\b",
 "I don't recall":r"\bI don'?t recall\b",
 'Not that I recall':r"\bnot that I(?: -+)?\s*recall\b",
 'I do not know':r"\bI do not know\b",
 "I don't know":r"\bI don'?t know\b",
 'Not to my knowledge':r"\bnot to my knowledge\b",
 'Not to my recollection':r"\bnot to my recollection\b",
 'I do not remember / don\'t remember':r"\bI (?:do not|don'?t) remember\b",
}
by=collections.defaultdict(collections.Counter); ocr=collections.Counter()
for pg,src,(sp,txt) in turns:
    for k,p in pats.items():
        n=len(re.findall(p,txt,re.I))
        if n: by['HUANG' if sp=='HUANG' else 'OTHER'][k]+=n; 
        if n and sp=='HUANG' and src=='OCR': ocr[k]+=n
print('turns parsed:',len(turns),' Huang turns:',sum(1 for t in turns if t[2][0]=='HUANG'))
print(f"{'phrase':32} {'Huang':>6} {'(on OCR pp)':>11} {'others':>7}")
for k in pats: print(f"{k:32} {by['HUANG'][k]:6} {ocr[k]:11} {by['OTHER'][k]:7}")
rec=sum(by['HUANG'][k] for k in ['I do not recall',"I don't recall",'Not that I recall'])
kn=sum(by['HUANG'][k] for k in ['I do not know',"I don't know"])
print('Huang recall-family total:',rec,' know-family total:',kn)
