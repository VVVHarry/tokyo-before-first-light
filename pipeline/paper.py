"""Original print artwork. Units are source pixels. Every graphic has a physical carrier.
Type rasterized from locally installed fonts. Never embed or redistribute the font itself.
"""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageChops,ImageEnhance
import numpy as np
from math import pi,sin,cos,ceil,sqrt
from random import Random
root=Path(__file__).resolve().parents[1];dest=root/'assets'/'prints';dest.mkdir(parents=True,exist_ok=True)
lib=Path('/System/Library/Fonts')
@lru_cache(None)
def ttf(k):
 if isinstance(k,int):return str(next(lib.glob(f'*角* W{k}.ttc')))
 if k in ('min','round'):return str(next(lib.glob('*明朝*' if k=='min' else '*丸*')))
 return str(lib/'Supplemental'/({'kr':'Arial Unicode','en':'Arial','b':'Arial Bold','eb':'Arial Black','n':'Arial Narrow','nb':'Arial Narrow Bold','ib':'Arial Bold Italic','din':'DIN Alternate Bold','cond':'DIN Condensed Bold'}[k]+'.ttf'))
@lru_cache(220)
def fnt(k,n):return ImageFont.truetype(ttf(k),int(n))
white='#f7f8f5';navy='#102037';black='#16191e';gray='#565b61'
red='#df1e25';maru='#e1222e';kk='#0b4490';a17='#e65b70';lime='#37a24a';orange='#ed7218';yellow='#ffd436'
stations='荻窪 南阿佐ケ谷 新高円寺 東高円寺 新中野 中野坂上 西新宿 新宿 新宿三丁目 新宿御苑前 四谷三丁目 四ツ谷 赤坂見附 国会議事堂前 霞ケ関 銀座 東京 大手町 淡路町 御茶ノ水 本郷三丁目 後楽園 茗荷谷 新大塚 池袋'.split()
asakusa='西馬込 馬込 中延 戸越 五反田 高輪台 泉岳寺 三田 大門 新橋 東銀座 宝町 日本橋 人形町 東日本橋 浅草橋 蔵前 浅草 本所吾妻橋 押上'.split()
keihin='品川 北品川 新馬場 青物横丁 鮫洲 立会川 大森海岸 平和島 大森町 梅屋敷 京急蒲田 雑色 六郷土手 京急川崎 八丁畷 鶴見市場 京急鶴見 花月総持寺 生麦 京急新子安 子安 神奈川新町 京急東神奈川 神奈川 横浜'.split()
chuo='東京 神田 御茶ノ水 四ツ谷 新宿 中野 高円寺 阿佐ケ谷 荻窪 西荻窪 吉祥寺 三鷹 武蔵境 東小金井 武蔵小金井 国分寺 西国分寺 国立 立川 日野 豊田 八王子 西八王子 高尾'.split()
def glyphs(text,k,size,tracking=0):
 font=fnt(k,size)
 if tracking:
  w=sum(font.getlength(t) for t in text)+tracking*(len(text)-1)
  mask=Image.new('L',(ceil(w+size),size*2))
  d=ImageDraw.Draw(mask);x=size*.4
  for t in text:
   d.text((x,size*1.36),t,fill=255,font=font,anchor='ls')
   x+=font.getlength(t)+tracking
 else:
  x0,y0,x1,y1=font.getbbox(text)
  mask=Image.new('L',(x1-x0+6,y1-y0+6))
  ImageDraw.Draw(mask).text((3-x0,3-y0),text,font=font,fill=255)
 return mask.crop(mask.getbbox())
class Sheet:
 def __init__(self,w,h,c=white):
  self.w=w;self.h=h;self.im=Image.new('RGBA' if c is None else 'RGB',(w,h),c)
  self.d=ImageDraw.Draw(self.im)
 def rect(self,x,y,w,h,c,rad=0,edge=None,th=1):
  self.d.rounded_rectangle((round(x),round(y),round(x+w-1),round(y+h-1)),radius=rad,fill=c,outline=edge,width=int(th))
 def line(self,pts,c,t=1):self.d.line(pts,fill=c,width=max(1,round(t)),joint='curve')
 def poly(self,pts,c):self.d.polygon(pts,fill=c)
 def dot(self,x,y,r,c):
  self.d.ellipse((round(x-r),round(y-r),round(x+r),round(y+r)),fill=c)
 def text(self,x,y,s,n,k=5,c=black,align='c',width=None,spacing=0,rot=0,force=False):
  if not s:return
  n=max(round(n),3);z=1 if n>=48 else 2 if n>17 else 3
  g=glyphs(str(s),k,n*z,round(spacing*z))
  w=round(g.width/z);h=round(g.height/z)
  if width is not None and (force or width<w):w=round(width)
  g=g.resize((max(w,1),max(h,1)),Image.Resampling.LANCZOS)
  if rot:g=g.rotate(rot,resample=Image.Resampling.BICUBIC,expand=True)
  x=round(x-{'l':0,'c':.5,'r':1}[align]*g.width);y=round(y-g.height/2)
  self.im.paste(c,(x,y,x+g.width,y+g.height),g)
 def vertical(self,x,y,s,n,k=5,c=black,gap=1.08):
  for i,a in enumerate(s):self.text(x,y+n*i*gap,a,n,k,c)
 def arrow(self,x,y,w,h,c,right=True):
  f=1 if right else -1
  self.poly([(x+i*w*f,y+j*h) for i,j in [(-.5,-.106),(.124,-.106),(-.094,-.397),(.044,-.533),(.5,0),(.044,.533),(-.094,.397),(.124,.106),(-.5,.106)]],c)
 def disc(self,x,y,r,num,col=maru,code='M',thin=False):
  self.dot(x,y,r,col);self.dot(x,y,r*.812,white)
  self.text(x,y-r*.301,code,.65*r,'b',black)
  self.text(x,y+r*.279,str(num),.768*r,'b',black)
 def save(self,name,q=0):
  if not q:self.im.save(dest/(name+'.png'),compress_level=3)
  else:self.im.convert('RGB').save(dest/(name+'.jpg'),quality=q,subsampling=0)
 def led(self,name,cols,rows,pitch=6):
  # Drive the sampled bitmap through a circular pixel mask, including inactive elements.
  a=self.im.convert('RGB').resize((cols,rows),Image.Resampling.LANCZOS)
  s=Sheet(cols*pitch,rows*pitch,'#0a0e11')
  mask=Image.new('L',(pitch*4,pitch*4))
  ImageDraw.Draw(mask).ellipse((1,1,pitch*4-2,pitch*4-2),fill=255)
  pat=np.array(mask.resize((pitch,pitch),Image.Resampling.LANCZOS))[:,:,None]/255.
  mat=np.tile(pat,(rows,cols,1))
  cells=np.asarray(a.resize((s.w,s.h),0),float)
  vals=(mat*np.clip(cells*1.29+10,0,255)+(1-mat)*np.array([6,8,9])).astype('uint8')
  s.im=Image.fromarray(vals);s.save(name)
