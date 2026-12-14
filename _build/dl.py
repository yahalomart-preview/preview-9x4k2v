import json,os,hashlib,urllib.request,concurrent.futures as cf
from PIL import Image
urls=json.load(open('imgurls.json'))
UA={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36'}
os.makedirs('img',exist_ok=True)
def one(u):
    fn='img/'+hashlib.md5(u.encode()).hexdigest()+'.img'
    if os.path.exists(fn): return fn,u
    try:
        r=urllib.request.Request(u,headers=UA)
        b=urllib.request.urlopen(r,timeout=45).read()
        if len(b)<3000: return None
        open(fn,'wb').write(b); return fn,u
    except Exception: return None
with cf.ThreadPoolExecutor(16) as ex:
    res=[r for r in ex.map(one,urls) if r]
print('downloaded',len(res))
rows=[]
seen={}
for fn,u in res:
    try:
        im=Image.open(fn); im.load(); w,h=im.size
    except Exception:
        continue
    hsh=hashlib.md5(open(fn,'rb').read()).hexdigest()
    if hsh in seen: continue
    seen[hsh]=1
    rows.append({'f':fn,'u':u,'w':w,'h':h,'pages':urls[u],'area':w*h})
rows.sort(key=lambda r:-r['area'])
json.dump(rows,open('imgs.json','w'),ensure_ascii=False)
print('unique images',len(rows))
big=[r for r in rows if r['w']>=700 and 0.4<=r['w']/r['h']<=2.6]
print('usable (w>=700):',len(big))
for i,r in enumerate(big[:12]): print(i,r['w'],'x',r['h'],r['pages'],r['u'].split('/')[-1][:40])
