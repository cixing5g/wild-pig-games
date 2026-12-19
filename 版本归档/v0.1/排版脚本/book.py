from finaldata import *
from pathlib import Path
import math, os, re
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
for key,n in [('R','msyh.ttc'),('B','msyhbd.ttc')]:
    pdfmetrics.registerFont(TTFont(key,'C:/Windows/Fonts/'+n,subfontIndex=0))
W,H=620,875
mg=39;bw=W-2*mg
ink='#183D34';jade='#176657';sage='#DCEADE';lemon='#F2D89D';paper='#FBF9F2';red='#B44526';ochre='#F4A54C';mute='#506962';line='#CCD8CA';white='#FFFFFF';sky='#257285';pale='#E9F0E7'
out=Path(__file__).resolve().parent.parent; title='野猪拱拱队-冬粮保卫战-v0.1'
md=['# 野猪拱拱队 · 冬粮保卫战','','**完整游戏设计稿 v0.1　｜　单人三维塔防　｜　供讨论与迭代**','']
c=canvas.Canvas(str(out/(title+'.pdf')),pagesize=(W,H),pageCompression=1)
c.setTitle('野猪拱拱队 · 冬粮保卫战 | 游戏设计稿 0.1'); c.setAuthor('拱拱山 · 游戏设计')
pg=0;used=set()
def col(v):return HexColor(v)
def rect(x,y,w,h,cl,r=0,outline=None):
    c.setFillColor(col(cl))
    if outline:c.setStrokeColor(col(outline));c.setLineWidth(.7)
    c.roundRect(x,H-y-h,w,h,r,stroke=int(bool(outline)),fill=1)
def seg(a,b,cl=line,weight=1):
    c.setLineWidth(weight);c.setStrokeColor(col(cl));c.line(a[0],H-a[1],b[0],H-b[1])
def tx(x,y,s,size=11,b=False,cl=ink,align='l'):
    s=str(s);used.update(s)
    c.setFont('B' if b else 'R',size);c.setFillColor(col(cl))
    {'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,H-y,s)
def measure(s,z=11,b=False):return pdfmetrics.stringWidth(str(s),'B' if b else 'R',z)
def wrap(t,avail,z=11,b=False):
    runs=[]
    for p in t.split('\n'):
        ln=''
        for ch in re.findall(r'[a-zA-Z0-9]+(?:[.·/][a-zA-Z0-9]+)*|.',p):
            if ln and measure(ln+ch,z,b)>avail-3 and ch not in '、。，！？）》「」％； ':
                if ln[-1] in '（“《「': runs.append(ln[:-1]);ln=ln[-1]
                else:runs.append(ln);ln=''
            ln+=ch
        runs.append(ln)
    return runs
def para(t,z=11.2,gap=8,cl=ink):
    global y
    for s in wrap(t,bw,z):tx(mg,y+z,s,z,False,cl);y+=z*1.62
    y+=gap
    md.extend([t,''])
def sub(t):
    global y
    y+=7;tx(mg,y+14,t,14,True);y+=25
    md.extend(['### '+t,''])
def stripe(t,desc,shade=sage):
    global y
    ls=wrap(desc,bw-32,10.8)
    h=39+len(ls)*16.5
    rect(mg,y,bw,h,shade,7)
    tx(mg+15,y+19,t,11.8,True,jade if shade==sage else red)
    for j,s in enumerate(ls):tx(mg+15,y+36+j*16.5,s,10.8)
    md.extend(['> **'+t+'**  ','> '+desc,''])
    y+=h+10
def table(headers,rows,ww,z=10.4,rowh=30,firstbold=True):
    global y
    assert sum(ww)==bw,(ww,sum(ww))
    rect(mg,y,bw,25,ink,3)
    x=mg
    for label,w in zip(headers,ww):
        assert measure(label,z,True)<w-8,(label,w)
        tx(x+7,y+16.8,label,z,True,white);x+=w
    y+=25
    md.append('| '+' | '.join(headers)+' |');md.append('|'+'---|'*len(headers))
    for i,row in enumerate(rows):
        assert len(ww)==len(row)
        cells=[wrap(str(v),w-12,z,firstbold and j==0) for j,(v,w) in enumerate(zip(row,ww))]
        h=max(rowh,10+max(map(len,cells))*z*1.4)
        rect(mg,y,bw,h,white if i%2==0 else pale)
        x=mg
        for j,(v,w) in enumerate(zip(cells,ww)):
            for li,s in enumerate(v):
                ty=y+h/2+z*.34+(li-(len(v)-1)*.5)*z*1.38
                tx(x+7,ty,s,z,firstbold and j==0,jade if j==0 else ink)
                if measure(s,z,firstbold and j==0)>w-6:print('WIDE',pg,s,w)
            x+=w
        md.append('| '+' | '.join(str(v).replace('\n',' / ') for v in row)+' |')
        y+=h
    md.append(''); y+=10
def page(cat,t,lead):
    global y,pg
    pg+=1
    rect(0,0,W,H,paper);rect(0,0,W,5,ink)
    tx(mg,30,'拱拱山    /    冬粮保卫战',9.5,True,jade);tx(W-mg,30,cat,9.5,True,red,'r')
    seg((mg,40),(W-mg,40))
    tx(mg,80,t,24,True)
    assert measure(t,24,True)<bw
    c.bookmarkPage('p'+str(pg));c.addOutlineEntry(t,'p'+str(pg))
    md.extend(['## '+str(pg-1).zfill(2)+'　'+t,''])
    y=94;para(lead,11.2,10,mute)
def end():
    print('page',pg,'last',round(y,1),'space',round(H-47-y,1))
    if y>H-41:print('OVERFLOW',pg)
    seg((mg,H-37),(W-mg,H-37));tx(mg,H-17,'野猪拱拱队     /     游戏设计稿     ·     v0.1',8.8,False,mute)
    tx(W-mg,H-17,str(pg).zfill(2)+'    /    09',9,True,jade,'r')
    c.showPage()
def polygon(pts,fc,sc=None,width=1):
    p=c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
    for a,b in pts[1:]:p.lineTo(a,H-b)
    p.close();c.setFillColor(col(fc));c.setStrokeColor(col(sc or fc));c.setLineWidth(width)
    c.drawPath(p,fill=1,stroke=int(bool(sc)))
def circle(x,y,r,color):
    c.setFillColor(col(color));c.circle(x,H-y,r,stroke=0,fill=1)
def diag(k):
    global y
    base=y
    def pt(a,b):return (a+mg,b+base)
    def area(points,fc):polygon([pt(*p) for p in points],fc)
    def road(points,fc,width=15):
        c.setLineJoin(1);c.setLineCap(1)
        for clr,b in [('#FDFBF3',width+5),(fc,width)]:
            for a,d in zip(points,points[1:]):seg(pt(*a),pt(*d),clr,b)
    def tag(x,z,name,clr=ink):
        w=measure(name,9,True)+13;rect(x+mg-w/2,z+base-9,w,18,clr,4)
        tx(x+mg,z+base+3.2,name,9,True,white,'c')
    def arrow(x,z,ang):
        def t(d,e):return pt(x+math.cos(ang)*d-math.sin(ang)*e,z+math.sin(ang)*d+math.cos(ang)*e)
        polygon([t(-5,-4.7),t(5,0),t(-5,4.7),t(-2,0)],white)
    def pad(x,z,lab,lock=False,hatch=False):
        r=13
        pts=[pt(x+math.cos(math.pi*i/3)*r,z+math.sin(math.pi*i/3)*r) for i in range(6)]
        polygon(pts,lemon if lock else red if hatch else ink,white,1.25)
        tx(x+mg,z+base+3.7,lab,10.3,True,ink if lock else white,'c')
    def num(x,z,n):
        circle(*pt(x,z),8,white)
        tx(x+mg,z+base+3.2,n,9.3,True,ink,'c')
    rect(mg,base,bw,254,'#E6EEE2',9)
    if k==0:
        area([(10,13),(458,13),(493,46),(459,108),(330,100),(177,126),(85,95),(10,97)],'#BACDB2')
        area([(418,116),(498,85),(531,144),(509,219),(378,227),(312,178)],'#D3DFC3')
        area([(212,10),(269,10),(288,121),(250,182),(201,242),(164,242),(209,145),(236,108)],'#B4D7D3')
        low=[(445,146),(413,188),(351,200),(285,189),(249,144),(249,48),(192,29),(126,42),(89,91),(89,201),(44,218)]
        road(low,sky)
        high=[(114,107),(201,107),(296,107),(377,105),(436,88),(471,104),(445,146)]
        road(high,'#B56329')
        seg(pt(224,94),pt(274,94),ink,1.7);seg(pt(224,120),pt(274,120),ink,1.7)
        tag(122,107,'进山',red);tag(44,218,'粮仓')
        for a,z,ang in [(177,107,0),(328,106,0),(462,122,2.12),(249,154,-1.57),(153,37,2.94),(89,113,1.57),(89,179,1.57),(311,193,3.31)]:arrow(a,z,ang)
        for a,z,n in [(154,107,1),(211,107,2),(401,98,3),(393,192,3),(249,67,4),(249,133,4),(101,75,5),(89,151,6)]:num(a,z,n)
        for a,z in [(190,107),(360,105),(268,168),(227,41),(89,128)]:
            if a==268:seg(pt(a-5.5,z+4.4),pt(a+5.5,z-4.4),white,1.3)
            elif a==89:seg(pt(a-7,z),pt(a+7,z),white,1.3)
            else:seg(pt(a,z-7),pt(a,z+7),white,1.3)
        for x1,z1,t in [(171,77,'A'),(337,77,'B'),(488,151,'C'),(205,56,'D'),(55,142,'E')]:pad(x1,z1,t)
        pad(283,83,'F',hatch=True);pad(296,156,'G',True)
        tag(364,36,'桥面  +6 m',red);tag(380,230,'桥下  0 m',sky)
        tx(mg+117,base+232,'路段 4 从桥下穿过，交叉处不换路',9.2,True,mute)
    else:
        area([(15,21),(247,9),(314,39),(330,105),(244,116),(109,106),(22,86)],'#BCCEB2')
        area([(18,150),(145,128),(264,159),(352,222),(175,245),(19,233)],'#B9DAD6')
        area([(382,49),(507,39),(531,69),(531,167),(458,205),(383,197),(346,140)],'#D2DDBD')
        road([(33,65),(108,47),(176,53),(234,69),(287,96),(349,130)],'#B56329')
        road([(33,197),(94,210),(161,196),(239,192),(292,165),(349,130)],sky)
        road([(349,130),(407,130),(458,102),(508,90)],jade)
        tag(40,65,'山道',red);tag(40,197,'溪道',sky);tag(503,90,'粮仓')
        tag(346,157,'汇合')
        for a,z in [(181,54),(181,195),(417,124)]:seg(pt(a,z-7),pt(a,z+7),white,1.3)
        for a,z,ang in [(148,50,.08),(299,102,.49),(144,200,-.2),(305,157,-.52),(398,130,0),(473,98,-.25)]:arrow(a,z,ang)
        for a,z,n in [(113,48,1),(246,76,2),(108,207,3),(246,189,4),(376,130,5),(441,112,6)]:num(a,z,n)
        for a,z,n in [(165,83,'H'),(167,165,'I'),(236,128,'J'),(415,93,'K'),(474,132,'L')]:pad(a,z,n)
        pad(335,83,'M',True);pad(389,170,'N',True)
        tag(72,24,'高处  +8 m',red);tag(73,233,'低处  0 m',sky)
        tx(mg+331,base+225,'汇合点高 4 m，仓门高 6 m',9.2,True,mute)
    c.setLineCap(0);c.setLineJoin(0)
    y+=265
    legend='白色数字为路段，绿底字母为台位，黄底需清障。'+('红底 F 是可拆木盖。' if k==0 else '两条支路各长 24 m。')
    tx(mg,y+6,legend,9.6,False,mute)
    y+=19
    md.extend(['**路线与地表**','',('进山 → 1 栈道 → 2 高桥 → 3 回旋坡 → 4 桥下 → 5 溪滩 → 6 仓前 → 粮仓。2 与 4 上下交叉，互不相通。' if k==0 else '山道 1 → 2 与溪道 3 → 4 在同一处汇合，随后走 5 → 6 到仓门。两条入口路线各 40 米。'),''])
def cover():
    global pg,y
    pg=1
    rect(0,0,W,H,paper)
    img=out.parents[1]/'美术参考/主视觉/冬粮保卫战-木刻封面.png'
    c.drawImage(str(img),0,H-W*2/3,width=W,height=W*2/3)
    rect(0,W*2/3,W,6,ink)
    tx(mg,455,'完整游戏设计稿     /     概念初版',11,True,red)
    tx(W-mg,455,'v0.1',12,True,jade,'r')
    tx(mg,522,'野猪拱拱队',44,True)
    tx(mg+252,520,'冬粮保卫战',23,True,red)
    y=551
    para('秋收最后一天，山下的运粮队把猪窝旁的冬粮仓认成了公仓。小猪还抱着金橡果打盹，山口已经响起了车轮声。你要调度野猪，把运输队赶回山下。',13,8)
    stripe('你能用同一份口粮，守住几段山路？','先看山路，再派野猪上台地。保留木盖能多站一只猪，掀开它则能让桥下的同伴打到桥上。')
    sub('两关小战役')
    table(['顺序','地图','要解决的难题','详见'],[['01','回声木桥','同一队人从桥上走到桥下，怎样让守卫拦两次？','第 5–6 页'],['02','双溪关','两队人从不同高度赶来，何时分守、何时合守？','第 7–8 页']],[50,89,323,80],10.3,28)
    tx(mg,817,'本版采用 4 种野猪、8 个进阶方向、5 类人类和 12 波队伍。数值供试玩调整。',9.8,False,mute)
    md.extend(['本版采用 4 种野猪、8 个进阶方向、5 类人类和 12 波队伍。数值供试玩调整。',''])
    end()
