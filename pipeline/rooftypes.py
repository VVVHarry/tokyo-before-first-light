"""New materials-based businesses. Horizontal crown and illuminated vertical signs are separate pieces."""
from paper import *
TYPES=[
 ('文京セミナー','BUNKYO SEMINAR','医学部受験','#167a93','#f6f3e6',7),
 ('湯島百年堂','Yushima','和紙と筆','#ede8da','#392e29','min'),
 ('東都信販','TOTO CARD','いつもそばに。','#134588','#f4f8ef',7),
 ('神田楽器店','Kanda Music','楽譜と楽器','#62312e','#ffdfb1','min'),
 ('外神田電機','SOTOKANDA','ラジオ・無線','#ebece8','#076588',6),
 ('アキバプラザ','AKIBA PLAZA','電気街口へ','#d4453d','#f6eedc',7),
 ('山水ホテル','SANSUI HOTEL','秋葉原','#173a58','#dae9e7','min'),
 ('東京会館','TOKYO','御茶ノ水','#faf2de','#43474a',8),
 ('浅草観光','ASAKUSA','水上バス','#d1cec2','#b64124',6),
 ('浅草橋倉庫','Asakusabashi','国際物流','#235847','#efede1',6),
 ('駒形不動産','KOMAGATA','浅草で暮らす。','#ddddd5','#273b72',6),
 ('吾妻ビル','AZUMA','貸事務所','#a36342','#fcf4d6',5),
 ('すみだ工房','sumida kobo','革・紙・木工','#373e42','#e9e2d4',5),
 ('本所クリニック','HONJO CLINIC','内科・小児科','#f6f4ef','#34767a',6),
 ('蔵前印刷','KURAMAE','デザイン・製本','#944520','#e7e5da',6),
 ('花川戸','HANAKAWADO','和菓子処','#f1eddd','#513b28','min'),
 ('駿河台楽譜','SCORE','楽譜専門店','#edd9a2','#37251c','min'),
 ('東京総合学院','TOKYO','大学受験','#193767','#f8f9f3',6),
 ('松住町薬局','MATSUZUMI','保険薬局','#fcf8e4','#267847',7),
 ('遠州珈琲','ENSHU COFFEE','自家焙煎','#362627','#efe3ca','min')]
def typework():
 for j,(name,en,sub,bg,fg,f) in enumerate(TYPES):
  a=Sheet(1520,672,bg)
  i=j%5
  if i==0:
   a.rect(27,25,1466,622,None,11,fg,7)
   a.text(761,136,sub,73,6,fg,spacing=30)
   a.text(761,348,name,206,f,fg,width=1321,spacing=10)
   a.text(758,544,en,69,'b',fg,spacing=12)
  if i==1:
   for n in [-1,1]:a.rect(126,332+n*178,1268,6,fg)
   a.text(762,329,name,199,f,fg,width=1329,spacing=26)
   a.text(763,568,sub,62,5,fg,spacing=9)
   a.text(760,101,en,47,'b',fg,spacing=17)
  if i==2:
   a.dot(232,328,179,fg);a.text(235,324,en[0],239,'ib',bg)
   a.text(925,220,name,202,f,fg,width=937,spacing=16)
   a.text(936,456,en,93,'b',fg,width=937,spacing=10)
   a.rect(0,583,1520,89,fg)
   a.text(762,626,sub,44,6,bg,spacing=12)
  if i==3:
   a.text(753,108,sub,65,5,fg,spacing=14)
   a.text(766,299,name,223,f,fg,width=1367,spacing=16)
   a.rect(0,482,1520,191,fg)
   a.text(756,571,en,114,'b',bg,spacing=21,width=1401)
  if i==4:
   for n in range(4):a.rect(74,78+n*131,36,118,fg)
   a.text(763,188,en,142,'eb',fg,width=1194)
   a.text(769,462,name,188,f,fg,width=1187,spacing=16)
  a.save('high%02d'%j)
  a=Sheet(351,1680,bg)
  a.rect(13,14,326,1651,None,8,fg,5)
  a.rect(34,36,284,264,fg)
  a.text(175,161,en[0],186,'ib',bg)
  n=min(227.,1021/len(name))
  for z,c in enumerate(name):
   a.text(178,418+(1056-len(name)*n)/2+z*n*1.087,c,n,f,fg,rot=-90 if c=='ー' else 0)
  a.text(174,1564,sub,41,6,fg,width=279)
  a.save('projection%02d'%j)
if __name__=='__main__':typework()
def freeway():
 a=Sheet(1790,400,'#195c42')
 a.rect(17,13,1758,374,None,21,'#d4e6ce',10)
 a.arrow(227,207,285,216,'#e5ebd8',True)
 a.rect(435,66,273,263,None,19,'#e4e9dd',13)
 a.text(571,192,'6',212,'b',white)
 a.text(1198,149,'箱崎　江戸橋',148,6,'#f1efe4',spacing=4)
 a.text(1198,300,'Hakozaki      Edobashi',80,'b','#dfebd8')
 a.save('route6')
if __name__=='__main__':freeway()
