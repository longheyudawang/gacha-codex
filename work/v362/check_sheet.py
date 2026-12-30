import json,os
from PIL import Image, ImageDraw, ImageFont
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
d=json.load(open(os.path.join(ROOT,'tools/v362/art_map_v362.json')))
out=os.path.join(ROOT,'work/v362/sheets'); os.makedirs(out,exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',26)
CELL=460;cols=3;per=6;LH=40
for pg in range(0,len(d['rebind']),per):
    ch=d['rebind'][pg:pg+per]
    im=Image.new('RGB',(cols*CELL,((len(ch)+cols-1)//cols)*(CELL+LH)),(24,24,26)); dr=ImageDraw.Draw(im)
    for k,r in enumerate(ch):
        x=(k%cols)*CELL;y=(k//cols)*(CELL+LH)
        p=os.path.join(ROOT,'web',r['file'])
        try: t=Image.open(p).convert('RGB')
        except Exception: continue
        t.thumbnail((CELL-16,CELL-16)); im.paste(t,(x+(CELL-t.width)//2,y+(CELL-t.height)//2))
        dr.text((x+4,y+CELL+4),'%s %s'%(r['id'],r['name'][:20]),fill=(235,235,235),font=font)
    im.save(os.path.join(out,'chk_%02d.jpg'%(pg//per+1)),quality=88)
print('pages',(len(d['rebind'])+per-1)//per)
