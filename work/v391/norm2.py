from PIL import Image
import json,os,shutil
ART='/home/user/Doubao/chats/38460879645333506/gacha-site/web/art'
# 先把 yys 12 张补缺重编号：原 14899-14905 -> 14898-14904
for old,new in zip(range(14899,14906),range(14898,14905)):
    shutil.move(f'{ART}/{old}.webp',f'{ART}/{new}.webp')
recs=json.load(open('pcr_recs.json'))
out=[];num=14905
for r in recs:
    im=Image.open(r['file']).convert('RGB')
    m=max(im.size)
    if m>1600:
        k=1600/m; im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    dst=f'{ART}/{num}.webp'; im.save(dst,'WEBP',quality=92,method=5)
    out.append({'num':num,'name':r['name'],'old':r['old'],'src':r['full'],'size':[im.width,im.height],'bytes':os.path.getsize(dst)})
    num+=1
json.dump(out,open('pcr_art.json','w'),ensure_ascii=False,indent=1)
print('pcr art',len(out),'last',num-1)
import subprocess; print(subprocess.run(['ls','-la','%s'%ART],capture_output=True,text=True).stdout.splitlines()[-1])
