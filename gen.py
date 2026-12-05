from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SANS=lambda s:F('DejaVuSans-Bold.ttf',s); REG=lambda s:F('DejaVuSans.ttf',s)
INK=(24,28,34); PAPER=(233,228,203); TEAL=(13,52,56); RED=(178,34,34); GOLD=(201,145,39); CREAM=(250,246,232)
img=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(img)
def wrap(t,f,mw):
    out=[]; cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur); cur=w
    if cur: out.append(cur)
    return out
def txt(x,y,t,f,c=INK,mw=900,lh=None,maxl=9):
    lh=lh or int(f.size*1.18)
    for i,ln in enumerate(wrap(t,f,mw)[:maxl]): d.text((x,y+i*lh),ln,font=f,fill=c)
    return y+min(len(wrap(t,f,mw)),maxl)*lh
def pill(x,y,t,bg):
    f=SANS(11); w=d.textlength(t,font=f)+16
    d.rounded_rectangle([x,y,x+w,y+19],9,fill=bg); d.text((x+8,y+3),t,font=f,fill=CREAM); return x+w
# masthead: dark teal, date right-weighted (unique geometry)
d.rectangle([0,0,W,116],fill=TEAL); d.rectangle([0,116,W,122],fill=GOLD)
d.text((26,16),'THE WORLD IN A DAY',font=SANS(17),fill=GOLD)
d.text((26,42),'24 STORIES - 13 PICTURED',font=SANS(13),fill=CREAM)
d.text((26,68),'Every number checked',font=REG(13),fill=(190,215,210))
dt='Saturday 5 December 2026'; f=SER(43)
d.text((W-26-d.textlength(dt,font=f),34),dt,font=f,fill=CREAM)
d.text((W-26-d.textlength('ONE DAY - SIX CONTINENTS',font=SANS(12)),88),'ONE DAY - SIX CONTINENTS',font=SANS(12),fill=GOLD)
# red ticker
d.rectangle([0,122,W,148],fill=RED)
d.text((18,127),'LATEST:  KYIV BARRAGE  -  GAMBIA VOTES  -  FORT HOOD 1PM CST  -  HORMUZ JET DOWN  -  BITCOIN BELOW $50K',font=SANS(14),fill=(255,240,220))
# KPI strip, uneven widths
kpis=[('1.15M','Gambia voters'),('123','drones on Kyiv'),('25','cruise missiles'),('26','dead, Fujian fire'),('~30','Reko Diq hostages'),('1961','last such execution'),('3rd','night, Riyadh')]
x=14; widths=[148,148,158,148,158,138,112]
for (v,l),w in zip(kpis,widths):
    d.rounded_rectangle([x,156,x+w-6,212],8,fill=CREAM,outline=(180,168,140),width=2)
    d.text((x+10,160),v,font=SER(27),fill=RED)
    txt(x+10,192,l,REG(11),INK,w-18,12,2); x+=w
# heroes unequal widths, order Kyiv / Gambia / Fort Hood
heroes=[
 ('1','UKRAINE - WAR','123 drones, 25 missiles hit Kyiv and Kaniv','Overnight barrage killed 4. Kaniv dam: CLAIM.','WHY: biggest strike of the day.','CONFIRMED',(70,90,130)),
 ('2','GAMBIA - ELECTION','Gambia votes: Barrow seeks a 3rd term','1.15M voters, marble voting, 7 candidates on the ballot.','WHY: third term tests democracy.','CONFIRMED',(38,120,80)),
 ('3','USA - JUSTICE','Fort Hood: Hasan firing squad set 1pm CST','First since 1961; he killed 13 in 2009. Scheduled only.','WHY: a 65-year precedent returns.','CONFIRMED',(120,80,40))]
x=14; hw=[392,304,300]
for (n,kick,head,deck,why,st,col),w in zip(heroes,hw):
    d.rounded_rectangle([x,220,x+w-8,452],10,fill=CREAM,outline=(170,158,128),width=2)
    d.rectangle([x,220,x+w-8,318],fill=col)
    # scene: skyline / ballot marbles / fort wall per hero
    if n=='1':
        for i in range(7): d.rectangle([x+18+i*48,268-(i%3)*22,x+52+i*48,318],fill=(30,38,58))
        for i in range(9): d.ellipse([x+24+i*40,232+(i%3)*10,x+34+i*40,242+(i%3)*10],fill=(255,190,80))
        d.line([x+20,250,x+w-40,300],fill=(255,220,150),width=3)
    elif n=='2':
        d.rounded_rectangle([x+70,238,x+220,312],8,fill=(240,235,215))
        d.rectangle([x+118,252,x+172,262],fill=INK)
        for i,c in enumerate([(200,60,50),(50,140,80),(60,90,200),(220,170,40)]): d.ellipse([x+92+i*34,272,x+116+i*34,296],fill=c)
    else:
        d.rectangle([x+30,262,x+w-60,318],fill=(150,120,90))
        for i in range(6): d.rectangle([x+38+i*42,240,x+66+i*42,266],fill=(150,120,90))
        d.rectangle([x+w//2-6,226,x+w//2+6,262],fill=INK); d.polygon([(x+w//2+6,226),(x+w//2+44,234),(x+w//2+6,244)],fill=RED)
    d.ellipse([x+10,228,x+46,264],fill=RED); d.text((x+22,234),n,font=SANS(20),fill=CREAM)
    d.text((x+12,324),kick,font=SANS(12),fill=RED)
    y=txt(x+12,342,head,SER(21 if w>350 else 19),INK,w-32,24,3)
    y=txt(x+12,y+2,deck,REG(13),INK,w-32,16,2)
    txt(x+12,428,why,SANS(11),(90,70,30),w-32,14,1)
    pill(x+w-118,324,st,TEAL); x+=w
# 10 small cards 5x2 with scene strips
cards=[
 ('4','SAUDI - DEFENCE','Missile downed over Riyadh','Houthi missile intercepted, 3rd night.','REPORTED',(150,90,50)),
 ('5','HORMUZ - AIR','US F-16 down off Oman','Pilot ejected, rescued by drone boat. Cause disputed.','CLAIM',(60,110,160)),
 ('6','CHINA - FIRE','Fujian tunnel truck fire','Blaze in tunnel kills 26 people.','CONFIRMED',(180,70,40)),
 ('7','PAKISTAN - MINE','Reko Diq mine attacked','5 killed; hostages taken at copper mine.','REPORTED',(140,110,60)),
 ('8','MARKETS - CRYPTO','Bitcoin below $50,000','Traded about $41-45k intraday.','REPORTED',(190,140,30)),
 ('9','UKRAINE - POWER','All-day power cuts','Grid strikes force nationwide cuts.','CONFIRMED',(80,80,120)),
 ('10','QATAR - DIPLOMACY','Doha Forum opens','Iran/US stalemate; Araghchi attends.','REPORTED',(40,130,130)),
 ('11','UAE - SHIPPING','Tankers hit off Fujairah','Ships hit / on fire near Hormuz.','REPORTED',(50,90,140)),
 ('12','RUSSIA - BLAST','Sarov explosion, 5 dead','Radiation reported normal.','REPORTED',(120,60,90)),
 ('13','UKRAINE - DAM','Kaniv dam hit claim','Strike claimed; traffic closed.','CLAIM',(70,120,110))]
cw=199; ch=126
for i,(n,kick,head,deck,st,col) in enumerate(cards):
    x=14+(i%5)*cw; y=460+(i//5)*(ch+8)
    d.rounded_rectangle([x,y,x+cw-8,y+ch],8,fill=CREAM,outline=(180,168,140),width=2)
    d.rectangle([x,y,x+cw-8,y+44],fill=col)
    # simple scene glyphs
    cx,cy=x+cw//2-4,y+22
    if i%5==0: d.polygon([(cx-40,cy+12),(cx+30,cy-14),(cx+44,cy-4),(cx-16,cy+14)],fill=CREAM)
    elif i%5==1: d.ellipse([cx-34,cy-16,cx+34,cy+16],outline=CREAM,width=4); d.line([cx-44,cy+16,cx+44,cy-16],fill=CREAM,width=3)
    elif i%5==2: d.polygon([(cx,cy-18),(cx+22,cy+16),(cx-22,cy+16)],fill=(255,180,60))
    elif i%5==3: d.rectangle([cx-38,cy-6,cx+38,cy+14],fill=CREAM); d.rectangle([cx-8,cy-20,cx+8,cy-6],fill=CREAM)
    else: d.ellipse([cx-17,cy-17,cx+17,cy+17],fill=(255,205,70)); d.text((cx-7,cy-11),'B',font=SANS(16),fill=(120,80,0))
    d.ellipse([x+7,y+7,x+33,y+33],fill=RED); d.text((x+13 if len(n)<2 else x+9,y+11),n,font=SANS(13),fill=CREAM)
    d.text((x+9,y+48),kick,font=SANS(10),fill=RED)
    yy=txt(x+9,y+62,head,SANS(14),INK,cw-26,16,2)
    txt(x+9,yy,deck,REG(11),INK,cw-26,13,2)
    pill(x+cw-92,y+12,st,TEAL)
# map left (wide) + ALSO dark right: geometry swap vs fleet norm
my=736
d.rounded_rectangle([14,my,606,my+196],10,fill=(214,226,220),outline=(150,160,150),width=2)
d.text((26,my+8),'WHERE IT HAPPENED - pins match story numbers',font=SANS(13),fill=TEAL)
# stylised continents
cont=[[(40,80),(150,62),(210,92),(180,140),(120,168),(70,140)],[(150,150),(205,150),(190,196),(160,196)],
[(300,66),(380,58),(420,92),(390,150),(340,176),(305,120)],[(400,60),(560,54),(590,96),(520,140),(440,120),(405,92)],
[(500,150),(575,148),(585,182),(520,190)]]
for poly in cont: d.polygon([(x,my+y) for x,y in poly],fill=(150,175,140),outline=(110,140,105))
pins=[('1',392,86),('2',292,132),('3',118,96),('4',430,104),('5',452,112),('6',540,104),('7',478,104),('8',210,120),('9',380,76),('10',442,122),('11',466,126),('12',420,66),('13',404,96)]
for n,px,py in pins:
    d.ellipse([px-11,my+py-11,px+11,my+py+11],fill=RED,outline=CREAM,width=2)
    d.text((px-(4 if len(n)<2 else 8),my+py-7),n,font=SANS(11),fill=CREAM)
d.text((26,my+172),'Map is schematic; pin = story number above.',font=REG(11),fill=(70,90,80))
# ALSO panel
ax=622
d.rounded_rectangle([ax,my,1010,my+196],10,fill=TEAL)
d.text((ax+14,my+8),'ALSO TODAY',font=SANS(16),fill=GOLD)
also=[('14','Barrow bid: 7 candidates, marbles','wire'),('15','Farasan pier hit, limited damage','wire'),('16','Hasan killed 13 in 2009','court'),('17','Hormuz cause: rival claims','officials'),('18','Reko Diq: ~24-30 hostages, foreigners','reports'),('19','Bitcoin: quantum / AI fears cited','markets'),('20','Doha: Iran/US stalemate holds','forum'),('21','Waltz named WH press secretary','reports'),('22','Hezbollah: Qassem protest drive','reports'),('23','Artex hack claim; China denies','claim'),('24','Reko Diq: 950+ people secured','reports')]
yy=my+34
for n,t,src in also:
    d.ellipse([ax+12,yy,ax+34,yy+15],fill=RED); d.text((ax+16,yy+1),n,font=SANS(10),fill=CREAM)
    d.text((ax+40,yy),t,font=REG(12),fill=CREAM)
    d.text((1010-14-d.textlength(src,font=REG(10)),yy+1),src,font=REG(10),fill=(170,205,198)); yy+=15
# DATE CHECK two lines + footer legend
dy=my+204
d.rounded_rectangle([14,dy,1010,dy+46],8,fill=(255,244,214),outline=GOLD,width=2)
d.text((26,dy+6),'DATE CHECK: Bolton 6 months, US jobs -6,000 (Nov) and Tunisia 23 dead are 4 Dec finals - kept out of leads.',font=SANS(13),fill=(110,80,20))
d.text((26,dy+26),'Hormuz cause and Kaniv dam are CLAIM; Fort Hood execution is scheduled 1pm CST, not reported done.',font=REG(12),fill=(110,80,20))
d.rectangle([0,1000,W,1024],fill=INK)
d.text((18,1005),'Sources: wire reports + official statements, cross-checked 5 Dec 2026  -  CONFIRMED / REPORTED / CLAIM = status pill  -  Numbers as reported',font=REG(12),fill=CREAM)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png')
img.save(out); print(out,img.size)
