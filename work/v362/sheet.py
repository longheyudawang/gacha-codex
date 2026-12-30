import json,os,sys
from PIL import Image, ImageDraw, ImageFont
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
ART=os.path.join(ROOT,'web','art')
tag=sys.argv[1]; ids=sys.argv[2].split(','); outdir=os.path.join(ROOT,'work','v362','sheets'); os.makedirs(outdir,exist_ok=True)
rows={}
for line in open(os.path.join(ROOT,'work','v359','collect_%s'%tag,'cands.jsonl')):
    r=json.loads(line); rows[r['id']]=r
try: font=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',26)
except: font=ImageFont.load_default()
CELL=460; PAD=8; LH=40; cols=3; per=6
for pg in range(0,len(ids),per):
    chunk=ids[pg:pg+per]
    W=cols*CELL; H=((len(chunk)+cols-1)//cols)*(CELL+LH)
    im=Image.new('RGB',(W,H),(24,24,26)); d=ImageDraw.Draw(im)
    for k,i in enumerate(chunk):
        r=rows[i]; x=(k%cols)*CELL; y=(k//cols)*(CELL+LH)
        try:
            new=Image.open(os.path.join(ROOT,'work','v359','collect_%s'%tag,r['file'])).convert('RGB')
        except Exception: continue
        new.thumbnail((CELL-2*PAD,CELL-2*PAD))
        im.paste(new,(x+(CELL-new.width)//2,y+(CELL-new.height)//2))
        if r.get('old'):
            op=os.path.join(ART,os.path.basename(r['old']))
            if os.path.isfile(op):
                old=Image.open(op).convert('RGB'); old.thumbnail((CELL//4,CELL//4)); im.paste(old,(x+PAD,y+PAD))
        d.text((x+4,y+CELL+4),'%s %s'%(i,r['name'][:22]),fill=(230,230,230),font=font)
    im.save(os.path.join(outdir,'%s_%02d.jpg'%(tag,pg//per+1)),quality=88)
print('pages',(len(ids)+per-1)//per)
