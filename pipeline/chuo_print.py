"""Two-sided JR wayfinding, enamel fittings and platform-specific painted floor messages."""
from paper import *
def produce():
 for n,east,code,num,c,line,en,j,e in [
  (4,True,'JC','03','#e57924','中央線（快速）','Chūō Line (Rapid)','神田・東京 方面','for Kanda, Tōkyō'),
  (3,True,'JB','18','#ecd439','中央・総武線（各駅停車）','Chūō-Sōbu Line (Local)','秋葉原・錦糸町・千葉 方面','for Akihabara, Kinshichō, Chiba'),
  (2,False,'JB','18','#ecd439','中央・総武線（各駅停車）','Chūō-Sōbu Line (Local)','水道橋・飯田橋・三鷹 方面','for Suidōbashi, Iidabashi, Mitaka'),
  (1,False,'JC','03','#e57924','中央線（快速）','Chūō Line (Rapid)','新宿・立川・高尾 方面','for Shinjuku, Tachikawa, Takao')]:
  for face in ['L','R']:
   left=face=='L'
   a=Sheet(1850,515,'#302f2b')
   x=565 if left else 61
   a.rect(368 if left else 1388,0,114,515,c)
   a.text(173 if left else 1685,244,n,394,'din',white)
   a.text(x,97,line,86,6,white,'l',1198,3)
   a.text(x+6,199,en,52,'b',white,'l')
   a.text(x,315,j,93,6,white,'l',1190,4)
   a.text(x+5,430,e,55,'b',white,'l',1197)
   a.save(f'J_way{n}'+face)
  a=Sheet(281,1130,'#ecefe7')
  a.rect(0,0,281,262,c);a.rect(32,20,217,218,white,11)
  a.text(141,81,code,75,'b',black);a.text(141,165,num,87,'b',black)
  a.vertical(141,379,'御茶ノ水',137,6,black,1.43);a.save(f'J_post{n}')
  a=Sheet(1970,490,'#f5f6ef')
  a.rect(0,255,1970,104,'#268447')
  a.arrow(89 if east else 1881,305,129,78,white,not east)
  a.text(981,102,'御茶ノ水',156,6,black,spacing=26)
  a.text(977,219,'おちゃのみず',42,5,black,spacing=13)
  a.text(984,417,'Ochanomizu',72,'b',black)
  a.rect(912,255,140,104,c);a.rect(289,28,187,189,c,20);a.rect(309,49,147,147,white,7)
  a.text(382,86,code,62,'b');a.text(382,157,num,83,'b')
  for side,t in enumerate([('神田','Kanda'),('四ツ谷','Yotsuya')] if code=='JC' else [('秋葉原','Akihabara'),('水道橋','Suidobashi')]):
   xx=1637 if side else 298
   a.text(xx,424,t[1],51,'b')
   a.text(xx,307,t[0],52,5,white,width=300)
  a.save('J_rev%d'%n)
 a=Sheet(1200,194,'#cfac32')
 a.text(605,97,'足もとにご注意ください',82,7,'#302f2d',spacing=9)
 a.save('J_feet')
 a=Sheet(1180,195,'#d8c646')
 a.arrow(128,99,139,98,black,True)
 a.text(715,99,'２列にお並びください',84,6,black,spacing=6)
 a.save('J_queue')
 a=Sheet(314,477,'#eeeae1')
 a.rect(0,0,314,221,'#be2223')
 a.text(156,78,'S O S',102,'eb',white)
 a.text(156,171,'非常停止',63,7,white)
 a.text(157,272,'列車をとめる',46,6,black)
 a.text(157,334,'ボタン',62,7,black)
 a.poly([(53,388),(261,388),(157,456)],red);a.save('J_sos')
 a=Sheet(225,640,'#eae7e3')
 for y in range(-135,805,213):a.poly([(0,y),(225,y-212),(225,y-98),(0,y+114)],'#bb2632')
 a.save('J_chevron')
 a=Sheet(510,300,'#eee9db');a.rect(4,4,502,291,'#ac3225',10)
 a.text(254,72,'立入禁止',96,7,white,spacing=9)
 a.rect(13,148,484,138,'#eee9db');a.text(253,201,'関係者以外は入れません',38,6,black)
 a.text(255,262,'No Entry',35,'b',black)
 a.save('J_restricted')
 a=Sheet(1048,250,'#333333')
 a.rect(15,15,1018,220,'#f7ce38')
 a.arrow(100,125,124,97,black,True)
 a.text(213,88,'御茶ノ水橋口',85,7,black,'l');a.text(217,185,'Ochanomizubashi Exit',44,'b',black,'l')
 a.text(955,128,'出口',111,6,black,'r')
 a.save('J_west')
if __name__=='__main__':produce()
