from PIL import Image
import os,json
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
ART=os.path.join(ROOT,'web/art')
ITEMS=[
 ('dwrg_“杰克”立绘.png','杰克',None),
 ('dwrg_“慈善家”立绘.png','慈善家',None),
 ('dwrg_“心理学家”立绘.png','心理学家',None),
 ('dwrg_小说家立绘.png','奥尔菲斯',(0,0.145,1,1)),
 ('dwrg_古董商立绘.png','古董商',(0.30,0,1,1)),
 ('blhx_企业立绘.jpg','企业',(0,0,0.995,0.918)),
 ('yys_茨木童子_觉醒前.png','茨木童子',None),
 ('yys_酒吞童子_觉醒前.png','酒吞童子',None),
 ('yys_晴明.png','晴明',None),
 ('yys_鬼切_觉醒前.png','鬼切',None),
 ('yys_不知火_觉醒前.png','不知火',None),
 ('yys_玉藻前_觉醒前.png','玉藻前',None),
 ('yys_缘结神_觉醒前.png','缘结神',None),
]
out=[];num=14893
for fn,name,crop in ITEMS:
    im=Image.open('raw/'+fn)
    if crop:
        w,h=im.size; im=im.crop((int(crop[0]*w),int(crop[1]*h),int(crop[2]*w),int(crop[3]*h)))
    im=im.convert('RGBA') if im.mode in ('RGBA','LA','P') else im.convert('RGB')
    if im.mode=='RGBA':
        bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.split()[-1]); im=bg
    m=max(im.size)
    if m>1600:
        r=1600/m; im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    dst=os.path.join(ART,f'{num}.webp')
    im.save(dst,'WEBP',quality=92,method=5)
    out.append({'num':num,'name':name,'file':fn,'size':[im.width,im.height],'bytes':os.path.getsize(dst)})
    print(num,name,im.size,os.path.getsize(dst))
    num+=1
json.dump(out,open('newart.json','w'),ensure_ascii=False,indent=1)
