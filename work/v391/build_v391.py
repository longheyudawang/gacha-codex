import json,os
ROOT='/home/user/Doubao/chats/38460879645333506/gacha-site'
pcr=json.load(open('pcr_art.json'))
DW='https://wiki.biligame.com/dwrg/'   # 第五人格（网易）官方立绘
YY='https://wiki.biligame.com/yys/'    # 阴阳师（网易）官方觉醒前立绘
fill=[
 (14893,'杰克',['c143619','c164794','c176191','c188928','c189670'],'文件:“杰克”立绘.png',DW),
 (14894,'慈善家',['c176492'],'文件:“慈善家”立绘.png',DW),
 (14895,'心理学家',['c176507'],'文件:“心理学家”立绘.png',DW),
 (14896,'奥尔菲斯',['c152326'],'文件:小说家立绘.png（奥尔菲斯即「小说家」，裁去右上角第5人格/IDENTITY V 角标）',DW),
 (14897,'古董商',['c176510'],'文件:古董商立绘.png（裁去左上角第5人格/IDENTITY V 角标）',DW),
 (14898,'茨木童子',['c143616'],'文件:茨木童子 觉醒前.png',YY),
 (14899,'酒吞童子',['c144003'],'文件:酒吞童子 觉醒前.png',YY),
 (14900,'晴明',['c188163'],'文件:晴明.png',YY),
 (14901,'鬼切',['c188164'],'文件:鬼切 觉醒前.png',YY),
 (14902,'不知火',['c188930'],'文件:不知火 觉醒前.png',YY),
 (14903,'玉藻前',['c188931'],'文件:玉藻前 觉醒前.png',YY),
 (14904,'缘结神',['c188932'],'文件:缘结神 觉醒前.png',YY),
]
bind=[]
for num,name,ids,src,site in fill:
    for i in ids:
        bind.append({'id':i,'name':name,'art':f'art/{num}.webp','kind':'fill','from':src,'src':site})
byold=[]
for r in pcr:
    byold.append({'num':r['num'],'art':f'art/{r["num"]}.webp','name':r['name'],'old':r['old'],'src':r['src'],
                  'kind':'correct','size':r['size']})
data={'version':391,'num0':14893,'fill_count':12,'correct_count':len(byold),'count':12+len(byold),
      'fill':fill and [{'num':n,'name':nm,'ids':ids,'src':s,'site':t} for n,nm,ids,s,t in fill],
      'bind':bind,'byold':byold,
      'counts':{'bind':len(bind),'new_img':12+len(byold),'correct':len(byold)}}
os.makedirs(f'{ROOT}/tools/v391',exist_ok=True)
json.dump(data,open(f'{ROOT}/tools/v391/art_map_v391.json','w'),ensure_ascii=False,indent=1)
print('bind',len(bind),'byold',len(byold),'num0 14893 last', max([r['num'] for r in byold]))
