"""始発以前 • The cut, metric staging and timing. Coordinates in metres, Z up.
Every shot is an interval [start,end) of the SAME 24Hz clock. Film back is 36mm.
No Blender dependency. Blocking, authored keyframes, foley all call this module.
"""
from dataclasses import dataclass
from math import pi,sin,cos,sqrt,exp
import csv
from pathlib import Path
FPS=24
APERTURE=36.
AR=1280/536
@dataclass(frozen=True)
class Shot:
    index:int
    world:str
    name:str
    start:float
    end:float
    lens:float
    eye:tuple
    aim:tuple
    move:tuple
    pan:tuple
    stop:float
    focus:object
    relative:str
    aperture:float
    cue:str
    @property
    def id(self):return f'{self.index:02d}_{self.world}'
    @property
    def first(self):return int(self.start*FPS+1)
    @property
    def last(self):return int(self.end*FPS)
    @property
    def dur(self):return self.end-self.start
    def value(self,t):
        # Most dolly shots begin and finish in motion. No synthetic handheld jitter.
        r=clamp((t-self.start)/self.dur)
        q=.72*r+.28*smooth(r)
        eye=add(self.eye,mul(self.move,q));aim=add(self.aim,mul(self.pan,q))
        if self.relative:
            base=travel(self.relative,t)
            delta=(0,base,0)
            eye=add(eye,delta);aim=add(aim,delta)
        fd=length(sub(aim,eye))
        if isinstance(self.focus,tuple):
            a,b,i,j=self.focus
            fd=a+(b-a)*smooth((t-self.start-i)/(j-i))
        elif self.focus:fd=self.focus
        return eye,aim,self.lens,fd,self.stop
shots=[]
Z=(0.,0.,0.)
def S(w,name,end,lens,eye,aim,move=Z,pan=None,stop=4,focus=None,on='',sh=.485,cue=''):
    start=shots[-1].end if shots else 0
    shots.append(Shot(len(shots)+1,w,name,start,end,lens,eye,aim,move,move if pan is None else pan,stop,focus,on,sh,cue))
def clamp(t):return max(0.,min(1.,t))
def smooth(t):
    q=clamp(t);return q*q*(3.-2.*q)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(v,q):return tuple(x*q for x in v)
def length(a):return sqrt(sum(x*x for x in a))
def drift(dur,a,v):
    t=max(0.,dur);q=min(v/a,t);return a*q*q*.5+v*(t-q)
def travel(line,t):
    if line=='K':return drift(t-42.35,.87,14.2)
    if line=='A':return -drift(94.-t,.94,13.)+drift(t-106.05,.9,14.1)
    if line=='M':return -drift(124.25-t,1.,13.6)+drift(t-135.8,.93,16.)
    if line=='J':return drift(t-177.5,.81,17.8)
    if line=='B':return (177.-t)*14.65
    if line=='G':return (t-151.7)*12.25
    if line=='H':return (t-187.9)*11.8
    if line=='L':return (t-199.)*13.25
    return 0.
def open_fraction(line,t):
    dates={'A':(95.,96.8,102.0,104.35),'M':(125.1,126.9,131.3,133.6),'K':(-10.,-9.,37.25,39.65),'J':(-10.,-9.,172.8,175.25)}
    if line not in dates:return 0
    a,b,c,d=dates[line]
    def slide(q):
        # Trapezoidal actuator speed with softer capture at the limit switch
        v=clamp(q);k=.21
        return (.5*v*v/k if v<k else v-.5*k if v<=1.-k else 1.-k-.5*(1.-v)**2/k)/(1-k)
    return slide((t-a)/(b-a))-slide((t-c)/(d-c))
def gate_fraction(t):
    return smooth((t-29.7)/6.1)-smooth((t-58.7)/4.45)
def blink(t):
    if t<26.25 or t>=58.7:return 0
    return int((t-26.25)/.49)%2+1
def mounted_shake(t,line):
    # Small secondary rail deflection, to be applied to the interior only.
    v=(travel(line,t+.01)-travel(line,t-.01))*50.;w=min(1.,abs(v)/6.)
    return .0018*w*(sin(t*8.2)+.35*sin(t*25.8))
# K. x+ east, y+ toward Shinagawa. The four-car local stops on the western rail.
S('K','軒の雫',7,84,(-7.46,13.45,.69),(-6.61,14.15,.63),(.037,-.04,-.025),(.008,-.005,-.011),stop=8,focus=1.11,cue='道口护栏下的水珠落下，远处传来配电柜低鸣')
S('K','北品川の店先',14,50,(-16.07,-56.45,1.38),(-11.59,-51.11,1.31),(-.19,1.08,0),(.03,.32,.06),stop=3.5,cue='临街售货机压缩机起动，红篷下露出车站的一角')
S('K','西口',22,34,(-21.4,-49.3,1.59),(-10.7,-44.81,1.78),(.27,.87,0),(.15,.27,0),stop=5.6,cue='对街看到进站闸机、售票窗和钟，灯光连到站台')
S('K','品川方面',29,68,(-4.85,-23.6,2.57),(-4.83,-17.0,3.51),(.18,.32,.02),(.11,.03,.03),stop=4,cue='吊牌后电车待发，前方道口先响')
S('K','開いたままの扉',34.5,35,(-4.65,-33.75,2.66),(-2.63,-22.5,2.36),(.18,.62,0),(.02,.24,0),stop=5,focus=7.65,cue='沿二号站台向北看，透过红车敞门看到空座')
S('K','扉が閉まる',40.5,51,(-6.35,-8.25,2.36),(-3.31,-6.7,2.16),(.04,.18,0),Z,stop=4.8,focus=3.45,cue='白腰线下双门合拢，门胶接触后短暂停住')
S('K','踏切注意',46.5,73,(-10.5,12.46,1.61),(-5.83,14.25,2.81),(.2,.02,.03),(.08,-.06,-.11),stop=5.6,cue='两盏红灯交替，气阀松开，牵引声升高')
S('K','台車',50,52,(-7.22,10.7,.708),(-1.91,12.5,.636),(.24,.06,-.04),(.02,1.67,.035),stop=5.6,focus=5.03,sh=.38,cue='先见两条湿轨，车头裙板和第一对轴通过')
S('K','赤い電車',57,41,(-10.9,10.25,1.61),(-1.8,13.65,1.93),(.14,.53,.01),(.0,1.65,-.02),stop=4.5,sh=.42,cue='白色窗带掠过街口，最后一节离开')
S('K','遮断機',63.5,44,(-9.55,14.7,1.17),(-3.95,11.64,1.27),(.08,-.03,.01),(.06,-.23,.4),stop=5.6,cue='尾灯消失，铃声中止，栏杆上扬，静下来')
# S. east bank in the morning, viewed northeast from the western embankment.
S('S','隅田川',73,31,(-86,-142,4.12),(152,54,57.3),(1.6,1.2,.28),(0,1.2,-4.7),stop=8,focus=370,cue='栏杆连到驹形桥拱，水纹切开天光，远处晴空塔')
S('E','蔵前の階段',80,34,(-4.12,-6.36,1.93),(-.04,.2,2.51),(.89,.84,-.15),(.05,.08,-.97),stop=4.5,cue='转至藏前街角，街声被地下换气声接过')
# A. Kuramae platform 2. North is +Y. The stopping datum is the fourth car.
S('A','まもなく',86.5,52,(-5.91,44.33,2.61),(-5.34,49,3.58),(.12,.21,.0),(.035,0,-.1),stop=4.5,cue='二号站台绿针时钟，红色到达提示变换')
S('A','押上方面',94.5,32,(-5.27,45.18,2.77),(-3.39,33.5,2.6),(.12,-.67,-.09),(.07,-.14,.02),stop=5,focus=9.7,cue='粉红车门在混凝土柱列边减速停齐')
S('A','蔵前',100,55,(-5.97,-1.16,2.45),(-3.39,.0,2.2),(.35,.5,0),(.22,.0,.0),stop=5,focus=(2.75,4.7,.7,2.9),cue='车门与站台门打开，从站台看进空车厢')
S('A','白い吊革',109.5,33,(-1.88,2.33,2.47),(-2.06,-5.58,2.47),(-.18,-.41,0),(.1,-.2,-.07),stop=4.5,focus=4.2,on='A',cue='从车厢看关门和起步，小幅摆动由近及远')
# M. Ochanomizu. Platform 2. Looking back toward the train approaching in +Y.
S('M','御茶ノ水',116.5,55,(-4.68,1.54,2.66),(-7.38,3.17,2.87),(-.05,.52,0),(.0,.24,-.24),stop=4.5,cue='丸之内线路线图和御茶之水字牌，远处低音先到')
S('M','丸ノ内線',125,29,(-4.69,-3.68,2.72),(-3.74,-15.75,2.48),(.08,-1.09,-.045),(.21,-.05,0),stop=5.6,focus=8.9,cue='低天花内的白光，红车从半高门后进站')
S('M','車内から',134.5,35,(-1.44,-.57,2.4),(-4.6,.28,2.3),(-.1,.25,.035),(0,-.06,.0),stop=5,focus=(3.9,1.97,5.45,8.1),on='M',cue='从车内看到开门后的蓝椅，短旋律终止，车门合拢')
S('M','輪',140,67,(-2.11,-2.58,2.55),(-2.78,-1.16,2.872),(.05,.14,.01),(.0,.02,-.025),stop=5.6,focus=1.59,on='M',cue='车内黑色吊环微偏，车窗外立柱开始移动')
S('M','トンネル',147.5,37,(-2.05,4.3,2.39),(-2.02,-2.8,2.31),(-.13,.29,.02),(.04,.3,0),stop=4.5,focus=4.9,on='M',cue='长椅和吊环后掠过洞壁工作灯，车窗映出空座')
# R. JR Ochanomizu, east is +Y. River on the northern side of track 4.
S('R','神田川の赤',156.5,50,(-35.6,-16.4,9.9),(-15.55,26.4,-1.29),(.33,.0,.05),(-4.2,-2.0,-.6),stop=6.3,focus=48,cue='红车穿出隧道，近岸水声与轮轨声敞开')
S('R','聖橋の下',163.5,48,(3.55,-51.6,2.68),(.43,-31.4,2.4),(-.22,.65,.01),(-.6,0,.04),stop=5.6,focus=15,cue='橙色中央线在桥边等候，头顶螺栓和线槽投下阴影')
S('R','四番線',170,66,(3.07,-55.64,2.64),(3.1,-48.6,3.53),(.21,.26,.03),(.0,.0,-.045),stop=4.5,cue='四号站台，发车音乐在棚下传到远端')
S('R','東京行き',177,46,(4.69,-52.74,2.39),(1.43,-51.58,2.16),(-.16,.18,.01),Z,stop=4.8,focus=3.52,cue='车门黄条合上，发车声尾消隐，空气阀换向')
S('R','中央線',184,39,(2.7,-70.8,2.11),(1.31,-59.8,2.53),(.1,.58,.105),(.47,1.1,.04),stop=5.6,focus=7.4,cue='一列车从黄线旁起步，另一边的车窗被相反的运动切开')
S('R','二つの高さ',196,34,(-22.4,-26.5,11.52),(-16.0,45.2,1.83),(.9,0,.185),(-.26,0,1.86),stop=7.1,focus=67,cue='圣桥看到上层中央线和下层反向地铁，声部叠合后错开')
S('S','水面',203.5,71,(-79.3,-82.8,2.6),(6.4,4.2,5.64),(1.1,.31,-.08),(0,.3,-2.63),stop=6.3,focus=109,cue='驹形桥拱墩和水线，金属余响变回河声')
S('K','雨上がり',213,79,(-7.42,13.52,.345),(-6.55,14.12,.063),(.054,-.058,-.077),(.03,.016,-.082),stop=7.1,focus=(1.10,1.18,2.5,5.5),cue='回到道口下的水，最后的涟漪平下去，收束')
DURATION=shots[-1].end
TOTAL=int(DURATION*FPS)
def shot_at(t):
    return next((s for s in shots if s.end>t),shots[-1])
if __name__=='__main__':
    dest=Path(__file__).resolve().parents[1]/'docs'/'镜头表.csv'
    with dest.open('w',encoding='utf-8-sig') as f:
        w=csv.writer(f);w.writerow(['镜次','场景','起秒','止秒','起帧','止帧','焦距 mm','光圈','快门（帧比例）','眼位 m','目标 m','行程 m','动作和声音'])
        for s in shots:w.writerow([s.id,s.name,s.start,s.end,s.first,s.last,s.lens,s.stop,s.aperture,s.eye,s.aim,s.move,s.cue])
    assert all(s.last+1==r.first for s,r in zip(shots,shots[1:]))
    print(len(shots),DURATION,TOTAL)
