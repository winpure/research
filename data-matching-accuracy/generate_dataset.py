# SPDX-License-Identifier: MIT
# Copyright (c) 2026 WinPure
import csv, random, argparse, re, json, hashlib
from pathlib import Path
from collections import Counter
p=argparse.ArgumentParser(); p.add_argument('source'); a=p.parse_args()
r=random.Random(20261217); n=56920; extra=43080
fields=['CompanyName','RegAddress.AddressLine1','RegAddress.PostTown','RegAddress.County','RegAddress.PostCode']
rows=[]; seen=set(); count=0
print('Reading and validating source...',flush=True)
with open(a.source,encoding='utf-8-sig',newline='') as f:
    rd=csv.DictReader(f); rd.fieldnames=[x.strip() for x in rd.fieldnames]
    for row in rd:
        num=row['CompanyNumber'].strip()
        if not num or num in seen: raise ValueError('Missing or repeated company number: '+num)
        seen.add(num); count+=1
        j=count-1 if count<=n else r.randrange(count)
        if j<n:
            item=(num,[row[k] or '' for k in fields])
            if count<=n: rows.append(item)
            else: rows[j]=item
        if count%500000==0: print(count,flush=True)
if len(rows)!=n: raise ValueError('Insufficient source rows')
del seen
kinds=['exact','suffix','spelling','address','punctuation','missing','postcode','multiple']
weights=[10,15,15,15,10,10,10,15]
def vary(v,k):
    v=v.copy()
    if k=='suffix': v[0]=re.sub(r'\b(LIMITED|LTD)\b',lambda m:'LTD' if m[0].upper()=='LIMITED' else 'LIMITED',v[0],flags=re.I)
    elif k=='spelling':
        s=v[0]; ix=[i for i in range(len(s)-1) if s[i:i+2].isalpha() and s[i]!=s[i+1]]
        if ix:
            i=r.choice(ix); v[0]=s[:i]+s[i+1]+s[i]+s[i+2:]
    elif k=='address': v[1]=re.sub(r'\b(STREET|ROAD|AVENUE|LANE)\b',lambda m:dict(STREET='ST',ROAD='RD',AVENUE='AVE',LANE='LN')[m[0].upper()],v[1],flags=re.I)
    elif k=='punctuation': v[0]=re.sub(r"[.,'&-]",' ',v[0]).replace(' ','  ',1)
    elif k=='missing':
        ix=[i for i in (1,2,3) if v[i]]
        if ix: v[r.choice(ix)]=''
    elif k=='postcode':
        s=v[4]; v[4]=s.replace(' ','') if ' ' in s else s[:-3]+' '+s[-3:] if len(s)>3 else s
    elif k=='multiple':
        for t in r.sample(kinds[1:7],3): v=vary(v,t)
    return v
labels=[k for k,w in zip(kinds,weights) for _ in range(extra*w//100)]; assert len(labels)==extra
r.shuffle(labels); result=[(num,v,'original',False) for num,v in rows]; unchanged=Counter()
for (num,v),k in zip(r.sample(rows,extra),labels):
    b=vary(v,k); changed=b!=v; result.append((num,b,k,changed))
    if not changed: unchanged[k]+=1
r.shuffle(result); out=Path('winpure_benchmark_100k'); out.mkdir(exist_ok=False)
with (out/'matching.csv').open('w',encoding='utf-8-sig',newline='') as f,(out/'ground_truth.csv').open('w',encoding='utf-8-sig',newline='') as g,(out/'variations.csv').open('w',encoding='utf-8-sig',newline='') as h:
    w,t,u=map(csv.writer,(f,g,h)); w.writerow(['RecordID',*fields]); t.writerow(['RecordID','CompanyNumber']); u.writerow(['RecordID','Variation','Changed'])
    for i,(num,v,k,c) in enumerate(result,1): w.writerow([i,*v]); t.writerow([i,num]); u.writerow([i,k,int(c)])
digest=hashlib.sha256()
with open(a.source,'rb') as f:
    for b in iter(lambda:f.read(1048576),b''): digest.update(b)
m=dict(source=Path(a.source).name,source_sha256=digest.hexdigest(),source_records=count,originals=n,additional=extra,total=len(result),seed=20261217,variation_counts=dict(Counter(labels)),unchanged=dict(unchanged))
(out/'metadata.json').write_text(json.dumps(m,indent=2)); print(json.dumps(m,indent=2)); print('Complete:',out.resolve())
