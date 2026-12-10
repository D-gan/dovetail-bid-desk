# Rank plan-holder firms for outreach.
# Usage: python3 scripts/rank_prospects.py tenders/<week>/plan-holders.csv outreach/
# Edit PICK and OWNER below for the week's tenders. Writes prospects-ranked.csv and excluded-firms.csv.
import csv,sys,re,collections as C
src,outdir=sys.argv[1],sys.argv[2]
rows=[x for x in csv.DictReader(open(src,encoding='utf-8')) if x['company']]
PICK={'AB-2026-07902':'Jarvis Creek bridge (TEC)','AB-2026-07987':'41 Ave SW bridge rehab (TEC)',
      'AB-2026-07936':'Foothills Cayley prequal','AB-2026-07873':'ECRW line repair (Strathmore)',
      'AB-2026-07978':'Redcliff Eastside Ph 2'}
OWNER={'AB-2026-07902':'Devin','AB-2026-07987':'Devin','AB-2026-07936':'Devin','AB-2026-07873':'Mitch','AB-2026-07978':'Mitch'}
NATIONAL=re.compile(r'aecon|kiewit|volker stevin|colas|standard general|carmacks|ledcor|graham|pcl|pomerleau|ellisdon|bird const|lafarge|burnco|mcasphalt|miller capilano|peter kiewit|tetra tech|stantec',re.I)
TRUCK=re.compile(r'trucking|wellsite|hauling',re.I)
def norm(c): return re.sub(r'[^a-z0-9]','',re.sub(r'\b(ltd|inc|corp|corporation|limited|ulc|co|the|enterprises?|enterprise)\b','',c.lower()))
def trank(t):
    t=t.lower()
    for i,k in enumerate(['chief estimator','estimating manager','estimation manager','pre-construction','senior estimator','estimat','president','owner','ceo','general manager','operations manager','project manager','business development','manager']):
        if k in t: return i
    return 20
def generic(e): return bool(re.match(r'(info|admin|office|estimating|tenders?|bids?|general|contact|reception|sales)@',e.lower()))
firms=C.OrderedDict()
for x in rows:
    if x['company_category']!='Civil / heavy': continue
    k=norm(x['company']); f=firms.setdefault(k,{'company':x['company'],'rows':[],'tenders':set(),'in_prospects':'','rivermist':''})
    f['rows'].append(x); f['tenders'].add(x['tender_id'])
    if x['in_prospects']: f['in_prospects']=x['in_prospects']
    if x['rivermist_flag']: f['rivermist']=x['rivermist_flag']
keep,drop=[],[]
for f in firms.values():
    c=f['company']; why=''
    if NATIONAL.search(c): why='national/large firm'
    elif TRUCK.search(c): why='trucking/wellsite only'
    elif f['rivermist']: why='Rivermist flag: '+f['rivermist']
    # best contact: named person, non-generic email, best title
    cands=sorted(f['rows'],key=lambda x:(generic(x['email']),trank(x['title']),not x['contact_name']))
    b=cands[0]
    picks=[t for t in f['tenders'] if t in PICK]
    rec={'company':c,'contact':b['contact_name'],'title':b['title'].strip(),'email':b['email'],'phone':b['phone'],
         'city':b['city'],'province':b['province'],'lists_this_week':len(f['tenders']),
         'on_picked_tenders':'; '.join(PICK[t] for t in sorted(picks,key=list(PICK).index)),
         'send_with':PICK[picks[-1]] if False else '', 'owner':'', 'already_prospect':'yes' if f['in_prospects'] else '',
         'generic_email':'yes' if generic(b['email']) else '', 'other_contacts':'; '.join(sorted({f"{x['contact_name']} ({x['title'].strip() or '?'}) {x['email']}" for x in cands[1:] if x['email']!=b['email']}))[:300],
         'excluded_reason':why}
    if picks:
        # send with the latest-closing picked tender (longest shelf life)
        close={x['tender_id']:x['close_pt'] for x in f['rows']}
        t=max(picks,key=lambda t:close[t]); 
        if 'AB-2026-07936' in picks and len(picks)==1: t='AB-2026-07936'
        rec['send_with']=PICK[t]; rec['owner']=OWNER[t]
    (drop if why else keep).append(rec)
keep.sort(key=lambda r:(r['send_with']=='',-r['lists_this_week'],r['generic_email']=='yes'))
cols=list(keep[0].keys())
for name,data in [('prospects-ranked.csv',keep),('excluded-firms.csv',drop)]:
    w=csv.DictWriter(open(f'{outdir}/{name}','w',newline='',encoding='utf-8'),fieldnames=cols); w.writeheader(); w.writerows(data)
print('civil firms',len(firms),'kept',len(keep),'excluded',len(drop))
print('on the 5 tenders:',sum(1 for r in keep if r['send_with']))
print(C.Counter(r['send_with'] for r in keep if r['send_with']))
print(C.Counter(r['owner'] for r in keep if r['owner']))
print('generic-email only:',sum(1 for r in keep if r['send_with'] and r['generic_email']))
for r in keep[:45]:
    if r['send_with']: print(f"{r['lists_this_week']:>2} | {r['company'][:38]:38} | {r['contact'][:20]:20} | {r['title'][:24]:24} | {r['email'][:34]:34} | {r['send_with']} | {r['already_prospect']}")
print('EXCLUDED:',[ (d['company'],d['excluded_reason']) for d in drop])
