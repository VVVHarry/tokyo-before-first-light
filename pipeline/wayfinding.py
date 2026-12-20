from paper import *
# Wayfinding is placed in the physical frames, with secondary Latin text only where used.
def net():
 for line,route,c,current,abbr,title,end in [('M',stations,maru,20,'M','丸ノ内線','後楽園・池袋方面'),('A',asakusa,a17,17,'A','都営浅草線','押上・京成線・北総線方面'),('K',keihin,kk,2,'KK','京急線','品川方面'),('J',chuo,orange,3,'JC','中央線（快速）','神田・東京方面')]:
  en={'M':'Marunouchi Line','A':'Asakusa Line','K':'Keikyu Line','J':'Chuo Line (Rapid)'}[line];left=line in 'JK'
  x0,x1=216,2860
  a=Sheet(3072,1176,'#f0efea')
  a.rect(0,0,3072,16,c);a.text(146,123,4 if line=='J' else 2,175,'b',black);a.disc(342,121,84,format(current,'02d'),c,abbr)
  a.text(480,85,title,81,6,black,'l')
  a.text(484,174,en,45,'b',black,'l')
  a.text(2884,93,end,63,6,black,'r')
  a.text(2884,173,{'M':'for Korakuen, Ikebukuro','A':'for Oshiage, Keisei Line, Hokuso Line','K':'for Shinagawa','J':'for Kanda, Tokyo'}[line],37,'b',black,'r')
  a.rect(0,229,3072,4,'#7c838c')
  x=lambda i:x0+(x1-x0)*(i-1)/(len(route)-1)
  cur=x(current)
  a.rect(cur-53,257,106,454,'#f9db65',17)
  a.text(cur,285,'当駅',29,7)
  a.rect(x0-32,619,x1-x0+64,76,c)
  a.rect(x0-32 if not left else cur,619,cur-x0+32 if not left else x1-cur+32,76,'#a9aaad')
  a.arrow(x0-100 if left else x1+100,657,105,87,c,not left)
  if line=='M':
   x6=x(6)
   a.line([(x6,683),(x6-196,875),(x6-512,875)],'#a9aaad',19)
   for i,n in enumerate(['中野新橋','中野富士見町','方南町']):
    xx=x6-196-i*158
    a.disc(xx,875,32,format(5-i,'02d'),'#868387','Mb')
    a.text(xx,940,n,23,5)
  for j,n in enumerate(route,1):
   bx=x(j);off=(j-current)*(1 if left else -1)>0
   a.vertical(bx,561-(len(n)-1)*42,n,37,6 if j==current else 4,gray if off else black,42/37)
   a.disc(bx,657,40,format(j+6 if line=='K' and j>=12 else j,'02d'),c if not off else '#777d82',abbr)
  for j,other in {'M':[(6,'E'),(7,''),(8,'JES'),(9,'FS'),(12,'JN'),(13,'G'),(14,'C'),(15,'HC'),(16,'GH'),(17,'J'),(18,'TCZI'),(19,'S'),(20,'J'),(21,'E'),(22,'NI'),(25,'JYF')], 'J':[(1,'M'),(2,'G'),(3,'M'),(4,'MN'),(5,'MSE'),(6,'T'),(9,'M')],'A':[(3,'Y'),(5,'J'),(7,'K'),(8,'I'),(9,'E'),(10,'JG'),(11,'H'),(13,'GT'),(14,'H'),(15,'S'),(16,'J'),(17,'E'),(18,'G'),(20,'Z')],'K':[(1,'J'),(11,'K'),(18,'J'),(25,'J')]}[line]:
   for k,l in enumerate(other):
    col={'E':'#ad1551','M':maru,'T':'#1aa6bf','J':'#52a440','I':'#1265a0','Y':'#c59850','F':'#974d31','S':'#74a72a','G':'#f79602','Z':'#8764a2','N':'#19957b','C':'#138a4f','H':'#788082','K':kk}[l]
    a.dot(x(j),755+k*55,24,col);a.text(x(j),755+k*55,'JR' if l=='J' else l,25,'b',white)
  a.rect(40,998,2990,4,'#69747d')
  a.text(114,1054,'ご案内',42,7,black,'l')
  a.text(438,1055,'他の路線へのお乗り換えは各駅の表示をご覧ください。',34,4,black,'l')
  a.text(442,1115,'Please follow the signs at each station for connecting lines.',28,'en',gray,'l')
  a.text(2954,1083,'路線案内',45,6,black,'r')
  a.save(line+'_map')
 # A restrained pocket-sized fare and timetable sheet grid
 for l,accent,name,heading in [('M',maru,'御茶ノ水','池袋方面'),('K',kk,'北品川','品川方面'),('A',a17,'蔵前','押上方面'),('J',orange,'御茶ノ水','東京方面')]:
  a=Sheet(1290,1000,'#efeee4');a.rect(0,0,1290,12,accent)
  a.text(32,64,name+'駅　発車時刻表',50,6,black,'l');a.text(1250,64,heading,45,6,black,'r')
  for j in range(2):
   col=('#315a81','#b64139')[j];x=22+632*j
   a.rect(x,111,608,49,col)
   a.text(x+304,135,['平 日    Weekdays','土曜・休日    Saturdays & Holidays'][j],25,6,white)
   for k in range(20):
    y=164+k*38
    if k%2==0:a.rect(x,y,607,37,'#dadddb')
    a.rect(x,y,51,37,col);a.text(x+25,y+19,(k+5)%24,25,'b',white)
    dt=[6,5,4,3,3,4,5,5,6,6,6,5,5,4,4,5,6,6,8,11][k]+j
    if l=='K':dt=10 if k in [0,19] else 8
    for i,m in enumerate(range(10 if l=='K' and k==0 else ((k*23+j*11+3)%dt),60,dt)):
     a.text(x+77+(530/(60//dt+1))*i,y+18,format(m,'02d'),20,'b',black)
   a.text(x+5,963,'列車の時刻・行先は変更になることがあります。',17,4,black,'l')
  a.save(l+'_times')
def cars():
 for l,c,station,nextstop,eng,head,en,destination in [('A',a17,'蔵前','浅草','Asakusa','押上方面','Oshiage','京成高砂'),('K',kk,'北品川','品川','Shinagawa','品川方面','Shinagawa','品川'),('H',maru,'御茶ノ水','淡路町','Awajicho','荻窪方面','Ogikubo','荻窪'),('M',maru,'御茶ノ水','本郷三丁目','Hongo-sanchome','池袋方面','Ikebukuro','池袋'),('J',orange,'御茶ノ水','神田','Kanda','東京方面','Tokyo','東京'),('B',yellow,'御茶ノ水','水道橋','Suidobashi','三鷹方面','Mitaka','三鷹')]:
  a=Sheet(1080,603,'#dee8eb');a.rect(0,0,1080,92,'#1e2836')
  a.rect(0,82,1080,17,c);a.text(39,43,head,42,6,white,'l')
  a.text(1027,44,destination+' ゆき',40,6,white,'r')
  a.text(54,177,'つぎは',54,6,black,'l');a.text(534,294,nextstop,123,6,black,spacing=7)
  a.text(540,406,eng,56,'b');a.rect(0,469,1080,134,navy)
  a.dot(113,536,22,c)
  a.text(562,534,'お忘れ物にご注意ください',50,6,white)
  a.save(l+'_next')
  a=Sheet(1620,360,'#f4f1e8');a.text(77,56,head,44,6,black,'l');a.text(1572,56,'for '+en,40,'b',navy,'r')
  a.rect(96,201,1409,22,c)
  listing={'K':keihin[:8][::-1],'A':asakusa[-8:],'J':chuo[:8][::-1],'M':stations[-8:],'H':stations[13:21][::-1],'B':'秋葉原 御茶ノ水 水道橋 飯田橋 市ケ谷 四ツ谷 信濃町 千駄ケ谷'.split()}[l]
  for i,n in enumerate(listing):
   x=142+i*191;a.dot(x,212,24,c);a.dot(x,212,14,white)
   if n==station:a.rect(x-82,253,164,63,'#ecd25c',6)
   a.text(x,284,n,31,6 if n==station else 4,black,width=158)
  a.arrow(1538,212,116,71,c)
  a.save(l+'_route')
 a=Sheet(1730,219,'#efefe5')
 a.text(34,109,'つり革・手すりにおつかまりください。',67,6,'#322927','l')
 a.save('hold')
 a=Sheet(517,221,white);a.rect(3,4,511,212,white,12,red,13)
 a.text(257,67,'ドアにご注意',60,7,red);a.text(255,154,'Please mind the doors.',34,'b')
 a.save('care')
 a=Sheet(421,184,'#e3bf44');a.rect(7,6,406,170,None,9,black,4)
 a.text(206,58,'かけこみ乗車',49,7,black);a.text(206,126,'おやめください',38,6,black)
 a.save('caution')
 a=Sheet(282,282,None);a.dot(141,141,135,'#f7f4cc');a.dot(141,141,122,'#f1c72c')
 a.text(142,86,'ドアに',51,6,black);a.text(142,156,'ご注意',57,7,red);a.text(142,218,'CAUTION',28,'b',black);a.save('caution_round')
 a=Sheet(364,89,'#244679');a.text(182,48,'非常通報器',52,6,white);a.save('alarm')
 a=Sheet(228,136,'#e2ded4');a.text(117,42,'戸　閉',35,6,black);a.text(114,93,'DOOR',24,'b');a.save('door')
 a=Sheet(732,197,None)
 a.text(361,100,'1000',202,'ib','#252a30',width=690,force=True)
 for j in range(4):a.d.rectangle((0,39+j*39,732,46+j*39),fill=(0,0,0,0))
 a.save('K_series')
 a=Sheet(810,160,None);a.text(408,80,'MARUNOUCHI  TRAIN',63,'b','#9f1d28',spacing=2)
 a.save('M_series')
 a=Sheet(810,160,None);a.text(400,80,'ASAKUSA LINE',98,'ib','#181d22',spacing=3)
 a.save('A_series')
 a=Sheet(700,153,None);a.text(348,80,'EAST JAPAN RAILWAY COMPANY',34,'b',white);a.save('J_series')
 for key,nums in [('K',[str(i) for i in range(1413,1417)]),('J',['クハE233-26','モハE233-26','モハE232-26','サハE233-526','サハE233-26','モハE233-226','モハE232-226','モハE233-426','モハE232-426','クハE232-26']),('M',[str(j*100+18) for j in [21,22,23,24,25,20]]),('A',[f'5511-{j+1}' for j in range(8)]),('B',['クハE231','モハE231','モハE230','サハE231']*3)]:
  for ix,n in enumerate(nums):
   a=Sheet(728,128,None)
   a.text(364,64,n,107 if key not in 'BJ' else 79,5 if key in 'JB' else 'b',white if key in 'KM' else '#1e2326',width=693,spacing=10);a.save(key+'_num%d'%ix)
   a=Sheet(156,156,'#1f2833');a.text(78,77,str(ix+1),106,'b',white);a.save('car%d'%ix)
if __name__=='__main__':net();cars()
