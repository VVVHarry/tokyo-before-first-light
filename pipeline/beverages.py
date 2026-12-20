from paper import *
from drink_list import catalog
for ix,(word,tip,en,c,fg,liq,cap,shape,price) in enumerate(catalog):
 base='#'+c;ink='#'+fg;paper='#f8f0d9'
 rng=Random(32730+ix);height=378
 a=Sheet(698,height,base)
 h=height*.5
 # Inks wrap around a physical sample, including a back ingredient strip.
 for y in (8,height-14):a.rect(0,y,698,3,ink)
 a.rect(9,26,88,height-54,paper,3);a.rect(607,26,82,height-54,paper,4)
 for y in range(37,320,10):
  for u in (14,612):a.rect(u,y,rng.randint(33,69),rng.randint(2,4),'#4a4943')
 for x in range(16,83,3):a.rect(x,282,rng.randint(1,2),43,black)
 if shape=='coffee':
  a.dot(354,102,77,'#c29b58');a.dot(354,102,73,base)
  a.dot(354,102,66,'#c29b58');a.dot(354,102,63,base)
  a.text(354,104,word,55,'min',ink,width=145)
  a.text(354,217,en,78,'cond',ink,width=273,spacing=4)
  a.text(354,294,tip,30,6,ink,spacing=4)
 elif shape=='tea' or ix in (0,17):
  for i in range(13):
   off=i*5
   a.line([(90+j*10,265+18*sin(j/6+ix)+14*sin(j/4)+off) for j in range(53)],ink,1)
  a.rect(282,21,139,333,base)
  a.vertical(350,82 if len(word)==3 else 68,word,83 if len(word)<=3 else 64,'min',ink,1.19)
  a.vertical(444,47,tip.replace(' ',''),19,6,ink,1.18)
  a.text(262,138,en,21,'ib',ink,rot=90)
  a.dot(235,229,24,'#b52d2c');a.text(235,230,'茶' if ix else '水',23,'min',white)
 else:
  a.dot(348,167,126,ink);a.dot(348,167,119,base)
  a.dot(386,121,28,ink);a.dot(386,121,23,base)
  a.dot(332,95,12,ink)
  a.dot(319,125,7,ink)
  a.rect(181,146,332,84,base)
  a.text(346,186,word,77,'round',ink,width=267,rot=6)
  a.text(346,262,tip,23,6,ink,width=169)
  a.text(346,325,en,27,'b',ink,width=264,spacing=4)
 a.save('label%02d'%ix)
for temp in [0,1]:
 for price in range(120,180,10):
  c=('#1462b1','#d02d20')[temp]
  a=Sheet(262,134,white);a.rect(0,0,262,50,c)
  a.text(131,24,'あったか～い' if temp else 'つめた～い',36,6,white,width=240)
  a.rect(42,54,177,78,'#15222b',6)
  a.text(128,94,'¥'+str(price),68,'b','#f2f7e6',width=158,spacing=2)
  a.save('v%d%d'%(temp,price))
for i,(kana,en,c) in enumerate([('しながわ珈琲','SHINAGAWA COFFEE','#872f26'),('空と水','SKY AND WATER','#195794'),('木ノ葉茶房','KONOHA TEA','#286244')]):
 a=Sheet(1344,315,None)
 a.text(670,112,kana,143,'min' if i==2 else 'round',white if i==0 else c,spacing=12)
 a.text(675,238,en,48,'b',white if i==0 else c,spacing=8)
 a.save('vending_brand%d'%i)
 a=Sheet(804,496,c)
 a.dot(398,235,187,'#d2b787' if i!=1 else '#62adc4')
 a.dot(398,235,181,c)
 a.text(401,164,['朝を、淹れる。','水を飲もう。','新茶の香り。'][i],72,'min',white,spacing=4)
 a.text(401,295,kana,41,'round',white,spacing=2)
 a.text(403,352,en,20,'b',white,spacing=2);a.text(406,451,'空き容器はリサイクルへ',21,4,white)
 a.save('vending_promo%d'%i)
for k,word,en,color in [('take','商品取出口','PULL','#242833'),('coin','おつり・返却','CHANGE','#282323'),('pay','交通系電子マネー','IC CARD','#12543b'),('alert','売切','','#cf1d1e'),('recycle','空き容器回収','RECYCLE','#155785'),('bill','千円札','1000','#322e2b')]:
 a=Sheet(421,128,color)
 if en:
  a.text(209,41,word,49,6,white,width=391,spacing=5);a.text(209,98,en,32,'b','#f1b745',spacing=4)
 else:a.text(210,64,word,96,7,white,spacing=17)
 a.save('vending_'+k)
a=Sheet(379,550,'#eeeadd');a.rect(0,0,379,75,black)
a.text(189,38,'清涼飲料自動販売機',33,6,white,width=342)
for j,line in enumerate(['管理番号   170-320','電源 AC 100V','定格周波数   50/60Hz','製造年月 2020. 03','温冷切り替え式','缶・ペットボトル専用','転倒防止措置済','東京都品川区 北品川','お問い合わせ　管理部']):
 a.rect(7,80+51*j,363,2,black)
 a.text(24,105+51*j,line,22,5,black,'l',338)
a.save('vending_id')
