import json,os,re,shutil
from PIL import Image, ImageOps
OUT='out'
shutil.rmtree(OUT,ignore_errors=True)
os.makedirs(OUT+'/images',exist_ok=True)
u={r['i']:r for r in json.load(open('usable.json'))}
picks=[p for p in json.load(open('picks.json'))]
GALCATS={'vitrazim':'ויטראזים','copper':'נחושת ופליז','curtain':'פרוכות וארונות קודש','prayers':'תפילות על קירות','artglass':'עיצובים בזכוכית','sink':'עיצובים בזכוכית'}
gal=[p for p in picks if p['cat'] in GALCATS]
def prep(idx,w,q,name):
    im=Image.open(u[idx]['f']); im=ImageOps.exif_transpose(im).convert('RGB')
    W,H=im.size; s=min(1.0,w/max(W,H))
    if s<1: im=im.resize((max(1,int(W*s)),max(1,int(H*s))),Image.LANCZOS)
    im.save(f'{OUT}/images/{name}.jpg',quality=q,optimize=True,progressive=True)
for p in picks:
    prep(p['i'],460,66,f't-{p["i"]}')
for p in gal:
    prep(p['i'],1150,68,f'g-{p["i"]}')
HERO=32; BAND=59
prep(HERO,1600,72,'hero'); prep(BAND,1400,72,'band')
CARD={'vitrazim':0,'copper':158,'curtain':53,'artglass':96,'prayers':262,'sink':280,'urban':290,'paintings':341}
for k,v in CARD.items(): prep(v,900,70,f'card-{k}')
json.dump([{'i':p['i'],'cat':p['cat']} for p in gal],open('gal.json','w'),ensure_ascii=False)
print('gallery',len(gal))
