"""Commissioned artwork for public spaces. Fictional imprints, no photographs or portraits."""
from paper import *
def texture(a,s,amount):
 r=np.random.default_rng(s);q=np.asarray(a.im,dtype='float32')
 grain=r.normal(0.,amount,(a.h,a.w,1))
 a.im=Image.fromarray(np.clip(q+grain,0,255).astype('uint8'));a.d=ImageDraw.Draw(a.im)
def landscape(a,i):
 W,H=a.w,a.h;colour=['#c6684e','#29829a','#539271','#734562'][i]
 fg=['#9a2c1c','#142f52','#284d36','#3e2132'][i]
 bg=['#f4e7cf','#d0e6df','#faf0ce','#d7c5b3'][i]
 r=Random(1334+i)
 a.rect(0,0,W,H,bg)
 a.dot(W*(.36+.1*i),H*.405,H*.095,['#db492f','#f1ca71','#f5b424','#bd5446'][i])
 for j in range(7):
  pts=[]
  base=H*(.346+.061*j)
  for x in range(-30,W+40,5):
   y=base+H*(.089*sin(x/W*5.1+j+i)+.027*sin(x/W*14.2+j*4)+.009*sin(x/W*44+j*.53)+.003*r.random())
   pts.append((x,y))
  c=tuple(round(z) for z in np.array(Image.new('RGB',(1,1),colour).getpixel((0,0)))*(1-j/7)+np.array(Image.new('RGB',(1,1),fg).getpixel((0,0)))*(j/7))
  a.poly([(0,H)]+pts+[(W,H)],c)
 if i in (0,2):
  for j in range(160):
   x=r.randrange(W);y=H*.664+H*.032*sin(x/W*9.5);h=r.randrange(23,121)
   a.poly([(x-7,y),(x,y-h),(x+9,y)],fg)
 else:
  a.rect(0,H*.65,W,H*.35,fg)
  for j in range(450):
   x=r.randrange(W);y=r.randint(round(H*.65),H)
   a.line([(x,y),(x+r.randrange(20,110),y-r.randrange(2))],colour,1)
 a.vertical(W*.8,H*.135,['緑の高尾山','水の記憶','奥多摩へ。','夕暮れの港'][i],72,'min',fg,1.1)
 a.vertical(W*.653,H*.124,['一日、森を歩く。','東京の川をたどる','風に会いに行こう','ふたりの休日'][i],28,3,fg,1.26)
 a.text(W*.07,H*.081,['TAKAO','SUMIDA','OKUTAMA','YOKOHAMA'][i],31,'b',fg,'l',spacing=5)
 a.text(W*.07,H*.121,'SLOW TRAVEL IN JAPAN',12,'b',fg,'l',spacing=2)
 a.text(W*.066,H*.82,['新緑と山の市','隅田川 散歩帖','週末の森林浴','港の音楽会'][i],56,6,white,'l')
 a.text(W*.069,H*.887,'詳しくは駅のパンフレットをご覧ください。',20,4,white,'l')
 a.line([(W*.069,H*.924),(W*.932,H*.924)],white,1)
 a.text(W*.07,H*.956,'小さな旅の案内所',17,4,white,'l')
 a.text(W*.93,H*.956,'東京近郊の旅',19,6,white,'r')
def posters():
 W=680;H=962
 for i in range(12):
  a=Sheet(W,H,'#f3efe0')
  if i<4:landscape(a,i)
  if i==4:
   a.rect(0,0,W,H,'#f0e9df')
   for h in range(9):
    for j in range(6):
     x=j*102+84;y=280+h*49
     a.dot(x,y,42,'#0b3541' if (j+h)%3 else '#d3441f')
     a.dot(x+12,y+6,26,'#f0e9df')
   a.text(42,74,'かたちと余白',76,8,black,'l')
   a.text(45,155,'グラフィックの現在',40,6,black,'l')
   a.text(43,205,'FORM AND SPACE',19,'b',red,'l',spacing=3)
   a.text(43,784,'現代図案展',65,7,black,'l')
   a.text(44,852,'6.15 SAT   —   8.25 SUN',38,'b',red,'l')
   a.text(46,912,'神田ギャラリー　午前十時から午後六時まで',20,5,black,'l')
  if i==5:
   a.rect(0,0,W,H,'#123447')
   for j in range(46):
    p=(j-18)*6
    a.line([(n*6,489+p+132*sin(n*.064+j*.032)+48*sin(n*.15+j*.09)) for n in range(120)],'#e6d8b5' if j in (12,31) else '#59a5b3',3)
   a.vertical(542,114,'音を、読む。',69,'min',white)
   a.text(42,64,'月刊',27,5,white,'l');a.text(42,145,'楽譜室',69,'min',white,'l')
   a.text(44,216,'No. 56',34,'en','#97d1d7','l')
   a.text(41,789,'特集  東京の音風景',50,6,white,'l')
   a.text(43,867,'新しい音楽のための小さな雑誌。',24,4,white,'l')
   a.text(43,917,'水辺書房     全国の書店にて発売',18,4,white,'l')
  if i==6:
   a.rect(0,0,W,H,'#ece4c9')
   for y in range(513,1080,46):
    for x in range(-30,771,92):
     for rr in [45,39,33,27,21,15,9,3]:
      a.dot(x+(y//46)%2*46,y,rr,'#24747e' if rr%4==1 else '#eeeacb')
   a.dot(385,346,182,'#e6923b');a.dot(388,340,154,'#e9c76e');a.dot(381,343,123,'#af4124')
   a.vertical(134,124,'夏の器',86,'min','#164858',1.6)
   a.text(620,68,'蔵前工芸店',33,5,black,'r',spacing=6)
   a.rect(57,780,565,123,'#f1edda')
   a.text(340,821,'暮らしの道具 展示販売',35,6,black)
   a.text(340,871,'浅草線 蔵前駅から徒歩三分',21,4)
  if i==7:
   a.rect(0,0,W,H,'#eddc5e');a.rect(26,23,628,914,None,1,black,3)
   a.text(53,87,'鉄道からのお願い',35,7,black,'l')
   a.text(66,223,'急がず、',95,8,black,'l')
   a.text(65,335,'次の電車で。',87,8,black,'l')
   for j in range(2):
    x=94+251*j
    a.rect(x,441,234,302,'#f7f7ec',9,black,8);a.rect(x+47,471,143,169,'#344452',14,black,9)
   a.line([(187,696),(300,696),(279,674)],red,14);a.line([(485,696),(378,696),(403,722)],red,14)
   a.text(340,825,'かけこみ乗車は危険です。',40,7,'#ad2521')
   a.text(340,892,'Please do not rush onto the train.',24,'b')
  if i==8:
   a.rect(0,0,W,H,'#eeeeda')
   r=Random(i)
   for j in range(200):
    x=r.randrange(-100,782);y=r.randrange(492,1004)
    a.d.ellipse((x-75,y-38,x+75,y+38),fill=r.choice(['#b1bb42','#4b7834','#4f7135','#394f31','#708b37']))
   a.vertical(523,114,'新茶の季節',76,'min','#1b4b30',1.14)
   a.vertical(412,53,'静岡県産茶葉使用',24,5,'#467031',1.27)
   a.rect(117,214,193,546,'#285736',38)
   a.rect(138,228,152,501,'#f4ebc7',16)
   a.vertical(218,323,'朝の緑茶',67,'min','#164b38',1.3)
   a.text(50,838,'ひと息、どうぞ。',55,6,white,'l')
   a.text(53,912,'茶舗  山なみ',26,6,white,'l')
  if i==9:
   a.rect(0,0,W,H,'#e59478')
   for j in range(7):
    a.rect(79+j*17,404-j*23,125+j*34,280,'#464868',7,'#f1e9db',3)
   a.rect(240,196,338,451,'#f7f0d3',7,black,4)
   a.vertical(474,273,'夜明けの街',49,'min',black,1.3)
   a.vertical(326,258,'短篇小説集',22,4)
   a.text(46,101,'本と旅する。',72,7,black,'l')
   a.text(47,796,'神保町 古書の市',58,'min',black,'l')
   a.text(50,884,'六月下旬開催　雨天中止',27,6,black,'l')
  if i==10:
   a.rect(0,0,W,H,'#ecf2f4')
   a.rect(0,0,W,327,'#216b97')
   a.text(37,84,'お部屋探しは',49,6,white,'l')
   a.text(36,207,'駅のそばで。',79,8,white,'l')
   a.text(34,395,'賃貸マンション',43,6,navy,'l')
   for j in range(4):
    x=44+(j%2)*303;y=458+j//2*156
    a.rect(x,y,281,139,'#f7efe6',0,navy,3)
    a.rect(x+3,y+3,88,55,'#94b3c3');a.rect(x+65,y+86,116,50,'#cc9b6b')
    a.line([(x+93,y),(x+93,y+82),(x+189,y+82),(x+189,y+138)],navy,4)
    a.text(x+153,y+46,['1K','2DK','1LDK','2K'][j],25,'b',navy)
   a.text(39,823,'山川不動産',51,7,navy,'l')
   a.text(42,900,'定休日 水曜日     営業 10時から18時',22,4,black,'l')
  if i==11:
   a.rect(0,0,W,H,'#efeadb')
   a.rect(33,39,606,870,'#272d2c')
   for j in range(21):a.line([(83+j*20,660),(138+j*22,312),(520-j*17,204)],'#b18647',3)
   a.dot(316,394,161,'#572525');a.dot(316,394,148,'#e5c38a')
   a.vertical(314,313,'珈琲',88,'min','#412420',1.7)
   a.text(335,115,'自 家 焙 煎',39,4,'#e3c48a',spacing=9)
   a.text(339,748,'喫茶　水音',67,'min','#e7cd9e')
   a.text(339,841,'朝 七 時 か ら',24,3,'#e7cca0')
  texture(a,i,2.2);a.save('poster%02d'%i,95)
if __name__=='__main__':posters()
def banners():
 # Horizontal formats mount over windows, in the hanging rails and on pocket displays.
 for i,(bg,fg,sub,txt,eng,small) in enumerate([
 ('#e9e5ce','#133d48','美術館 特別展','江戸の川と橋','RIVERS   OF   EDO','東京の風景をたどる   6月8日より'),
 ('#304b5b','#f2e8d0','四季をめぐる旅','海のそばで、ひと休み。','A DAY BY THE SEA','京浜沿線を歩く   初夏号'),
 ('#eef2f7','#ba2634','安全のために','ドアの引き込みにご注意を','SAFETY FIRST','扉から手を離してお待ちください。'),
 ('#f6e1c7','#47463d','街歩きのすすめ','路地裏の喫茶店','TOKYO COFFEE GUIDE','都内の書店・売店にて発売中'),
 ('#ddb040','#242d3a','蔵前から、浅草へ。','東京下町さんぽ','TOKYO EAST','大通りから、一本奥へ。'),
 ('#d9ded4','#273d2e','緑を訪ねて','休日の小さな庭園','THE GARDENS','庭のある暮らしを考える。'),
 ('#b44733','#fff0d6','東京音楽祭','弦の響き、風の音。','CHAMBER MUSIC','神田小ホール    午後七時開演'),
 ('#f0f0e8','#364069','本をひらく、世界がひらく。','水辺文庫の新刊','NEW EDITIONS','港町の本屋さん    好評発売中'),
 ('#193d55','#f9ecda','雨の日も、晴れの日も。','晴雨兼用の折りたたみ傘','UMBRELLA DAYS','お出かけに一つ。   雨具専門店 小雨堂'),
 ('#ede7d7','#78382c','期間限定','東京のおいしい朝ごはん','MORNING IN TOKYO','駅前の店で朝七時から'),
 ('#b9d7d5','#084667','夏の特別企画','水のいきもの展','AQUATIC LIFE','水族館へ行こう。   休館日 毎週火曜日'),
 ('#fffdf0','#1d334c','公共交通のご利用を','この街をつなぐ。','MOVE TOGETHER','電車とバスで快適なお出かけを。')
 ]):
  a=Sheet(1320,430,bg)
  a.text(39,61,sub,36,6,fg,'l',750,2)
  a.text(36,206,txt,89,'min' if i%3==0 else 7,fg,'l',887,4)
  a.text(42,309,small,28,4,fg,'l',801)
  a.rect(40,353,821,2,fg);a.text(41,389,eng,17,'b',fg,'l',spacing=4)
  x=1108;y=212
  if i%4==0:
   a.dot(x,y,167,fg)
   for j in range(9):
    a.line([(x-152+q,y+14+j*10+16*sin(.044*q+j*.18)) for q in range(302)],bg,5)
   a.dot(x+28,y-69,47,bg)
  elif i%4==1:
   for j in range(13):
    a.d.arc((948,28+j*8,1271,338+j*4),j*5+11,318-j*2,fg,width=6)
   a.dot(x+113,y-83,49,fg)
  elif i%4==2:
   for j in range(3):
    a.rect(961+j*38,51+j*38,199,220,bg,10,fg,9)
   a.arrow(1141,221,86,92,fg,True)
  else:
   a.rect(949,47,323,334,fg,4)
   for j in range(12):
    a.line([(961,257+j*7),(1106,72+j*9),(1261,261+j*7)],bg,4)
  texture(a,1001+i,2.1);a.save('wide%02d'%i,94)
if __name__=='__main__':banners()
