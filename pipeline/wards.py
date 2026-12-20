"""Street and neighbourhood typography. Business names and service notices
are set dressing. No portraits, illustrative pedestrians or figures."""
from paper import *
def road():
 a=Sheet(1234,997,None)
 a.text(619,209,'スクール',329,6,'#ddd9c1',width=1190,spacing=16)
 a.text(617,594,'ゾーン',369,6,'#dedcc8',width=1084,spacing=43)
 a.text(612,888,'７−９',148,6,'#d6d5c4',spacing=59)
 a.save('school')
 a=Sheet(198,1631,'#eed34c')
 a.rect(6,6,185,1617,None,0,'#23304f',13)
 a.arrow(105,117,108,129,kk,True)
 a.vertical(94,251,'この先車両',123,6,black,1.04)
 a.vertical(96,916,'通行止め',127,7,'#b52412',1.1)
 a.save('roadblock')
 a=Sheet(292,862,'#f3f0e6')
 a.rect(13,13,267,837,None,7,'#596b61',5)
 a.text(146,76,'東 電',64,6,'#213f57')
 a.text(143,196,'０８７',103,6,'#232c2a')
 a.text(146,301,'S01',81,'din','#252529')
 a.rect(18,392,252,9,'#6d7564')
 a.vertical(142,477,'北品川',94,6,'#213536',1.34)
 a.save('polepower')
 for i,(name,latin,ward,bg) in enumerate([('蔵前二丁目','KURAMAE 2','台 東 区','#235144'),('北品川一丁目','KITASHINAGAWA 1','品 川 区','#244a62'),('湯島一丁目','YUSHIMA 1','文 京 区','#1e534d'),('神田駿河台四丁目','KANDA-SURUGADAI 4','千代田区','#1d4d6e'),('駒形二丁目','KOMAGATA 2','台 東 区','#1d483c'),('東駒形一丁目','HIGASHI-KOMAGATA 1','墨 田 区','#244939')]):
  a=Sheet(228,964,bg)
  a.text(115,47,ward,39,6,white,width=201)
  a.rect(23,94,182,4,white)
  a.vertical(114,153,name,72 if len(name)>6 else 87,6,white,1.087)
  a.text(113,789,str([3,1,6,3,1,2][i]),164,'b',white)
  a.text(114,915,latin,32,'nb',white,width=199)
  a.save('district%d'%i)
 a=Sheet(301,289,'#50544d')
 a.text(149,69,'ガス',51,5,'#f1eac8')
 a.rect(34,119,230,72,black)
 a.text(148,154,'0 5 3 2 6',43,'din',white)
 a.text(151,239,'立入禁止',31,5,white)
 a.save('gas')
 a=Sheet(626,291,'#eeefe6')
 a.rect(0,0,626,122,'#a03626')
 a.text(313,67,'関係者以外',75,6,white)
 a.text(314,201,'立入禁止',113,7,'#b93a25',spacing=21)
 a.save('private')
def neighbourhood():
 # Ground leases, each with a family of distinct horizontal, projecting and door signs.
 designs=[
 ('さざなみ','珈琲と菓子','sazanami','#465145','#ebdfbe','min'),
 ('松葉クリーニング','ドライ・しみ抜き','MATSUBA CLEANERS','#236d93','#f3ede2',6),
 ('しながわ文具','事務用品・印刷','SHINAGAWA','#e9e6da','#2f454c',6),
 ('朝日屋','手打ち そば','ASAHIYA','#e5dcc3','#39312b','min'),
 ('倉橋紙業','紙・包材・封筒','KURAHASHI','#34444c','#dcdacf',6),
 ('川辺歯科','歯科・小児歯科','KAWABE DENTAL','#f1eee4','#006560',5),
 ('まると電気','電気設備工事','MARUTO','#e8b530','#21272e',7),
 ('東都印刷','企画・印刷・製本','TOTO PRINTING','#e9e9e7','#132e58',7),
 ('日の出薬局','処方せん受付','HINODE','#ebeee3','#a1342c',6),
 ('金子工務店','木造・内装','KANEKO','#465664','#ecdfc6','min'),
 ('野崎運輸','配達・引越・梱包','NOZAKI','#863d35','#efede0',6),
 ('蔵前皮革店','革・袋物・材料','KURAMAE LEATHER','#4b3931','#efd9b2','min'),
 ('御茶ノ水書房','医学・理工・音楽書','OCHANOMIZU BOOKS','#e7d4af','#302f29','min'),
 ('隅田倉庫','倉庫・保管','SUMIDA SOKO','#dbd9c9','#154258',6),
 ('上野堂楽器','弦楽器・調律','UENODO','#272925','#f3e3be','min'),
 ('菊乃屋','甘味処','KIKUNOYA','#872e26','#fff3d9','min')]
 for j,(jp,kind,en,bg,fg,font) in enumerate(designs):
  a=Sheet(1916,412,bg)
  if j%4==0:
   a.rect(28,25,1860,362,None,0,fg,5)
   a.text(967,70,kind,51,5,fg,spacing=11)
   a.text(959,231,jp,199,font,fg,width=1333,spacing=45)
  if j%4==1:
   a.rect(27,29,369,363,fg)
   a.text(211,184,en[0],239,'ib',bg)
   a.text(963,341,en,53,'b',fg,spacing=9)
   a.text(1157,165,jp,219,font,fg,width=1394,spacing=21)
  if j%4==2:
   a.rect(0,353,1916,59,fg)
   a.text(264,181,kind,75,5,fg,width=414,spacing=9)
   a.rect(509,46,4,236,fg)
   a.text(1210,181,jp,191,font,fg,width=1229,spacing=18)
  if j%4==3:
   a.text(959,189,jp,238,font,fg,width=1683,spacing=51)
   a.text(959,350,en,36,'b',fg,spacing=17)
  a.save('lease%02d'%j)
  a=Sheet(348,1678,bg)
  a.rect(8,10,333,1658,None,8,fg,5)
  a.dot(174,195,107,fg);a.text(175,191,en[0],141,'b',bg)
  n=min(216,1125/(len(jp)*1.105))
  for idx,char in enumerate(jp):a.text(178,422+(999-n*len(jp))/2+idx*1.136*n,char,n,font,fg,rot=-90 if char=='ー' else 0)
  a.text(175,1587,en,42,'b',fg,width=301)
  a.save('flag%02d'%j)
if __name__=='__main__':road();neighbourhood()
