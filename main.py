import os, zlib, struct, math, random
W=H=1024
px=bytearray(W*H*3)
def setp(x,y,c):
    x=int(x); y=int(y)
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def blend(x,y,c,a):
    x=int(x); y=int(y)
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3
        for k in range(3): px[i+k]=int(px[i+k]*(1-a)+c[k]*a)
def hline(y,x0,x1,c,a=1.0):
    y=int(y); x0=max(0,int(x0)); x1=min(W,int(x1))
    if 0<=y<H and x1>x0:
        if a>=1:
            i=(y*W+x0)*3; px[i:i+(x1-x0)*3]=bytes(c)*(x1-x0)
        else:
            for x in range(x0,x1): blend(x,y,c,a)
def rect(x0,y0,x1,y1,c,a=1.0):
    for y in range(max(0,int(y0)),min(H,int(y1))): hline(y,x0,x1,c,a)
def ellipse(cx,cy,rx,ry,c,a=1.0):
    for y in range(int(cy-ry),int(cy+ry)+1):
        t=(y-cy)/ry
        if abs(t)<=1:
            dx=rx*math.sqrt(1-t*t); hline(y,cx-dx,cx+dx+1,c,a)
def circle(cx,cy,r,c,a=1.0): ellipse(cx,cy,r,r,c,a)
def poly(pts,c,a=1.0):
    ys=[p[1] for p in pts]
    for y in range(max(0,int(min(ys))),min(H,int(max(ys))+1)):
        nodes=[]
        for i in range(len(pts)):
            x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]
            if (y1<=y<y2) or (y2<=y<y1): nodes.append(x1+(y-y1)*(x2-x1)/(y2-y1))
        nodes.sort()
        for i in range(0,len(nodes)-1,2): hline(y,nodes[i],nodes[i+1]+1,c,a)
def line(x1,y1,x2,y2,w,c,a=1.0):
    n=max(abs(x2-x1),abs(y2-y1),1)
    for i in range(int(n)+1):
        t=i/n; circle(x1+(x2-x1)*t,y1+(y2-y1)*t,w/2,c,a)
def arc(cx,cy,r,a0,a1,w,c):
    prev=None
    for i in range(81):
        t=a0+(a1-a0)*i/80; p=(cx+r*math.cos(t),cy+r*math.sin(t))
        if prev: line(prev[0],prev[1],p[0],p[1],w,c)
        prev=p

# night sky
for y in range(730):
    t=y/730; rect(0,y,W,y+1,(int(12+22*t),int(22+38*t),int(58+52*t)))
random.seed(7)
for _ in range(150):
    x=random.randrange(W); y=random.randrange(560); r=random.choice([2,2,3,4])
    circle(x,y,r,(255,244,200),0.9)
    if r==4: line(x-9,y,x+9,y,2,(255,244,200),0.6); line(x,y-9,x,y+9,2,(255,244,200),0.6)
# moon + glow
circle(872,128,64,(255,240,190))
circle(848,110,12,(238,220,165)); circle(892,150,16,(238,220,165)); circle(880,102,8,(238,220,165))
# distant hills / sea
poly([(0,700),(220,650),(430,700),(700,655),(1024,705),(1024,760),(0,760)],(24,48,78))
rect(0,730,W,H,(18,64,96))
for y in range(730,H):
    t=(y-730)/294; rect(0,y,W,y+1,(int(18+10*t),int(64-14*t),int(96-20*t)))
# moon glitter + waves
for i in range(46):
    y=748+i*6; x=800+((i*67)%170)-40; w=26+((i*31)%54)
    line(x,y,x+w,y,4,(255,232,160),0.35)
for i in range(38):
    x=(i*173)%1000; y=760+(i*47)%240
    arc(x,y,26,math.radians(200),math.radians(340),4,(110,180,210))
# rocky island
poly([(60,1024),(120,850),(250,790),(520,790),(660,860),(700,1024)],(52,58,74))
poly([(120,850),(250,790),(420,790),(340,900),(180,950)],(72,80,98))
poly([(420,790),(520,790),(660,860),(560,960),(430,920)],(62,68,86))
for x,y in [(210,880),(330,940),(520,880),(600,950)]:
    poly([(x,y),(x+70,y-24),(x+110,y+30),(x+30,y+44)],(84,92,112))
ellipse(390,812,300,34,(10,16,30),0.35)

# light beams (behind lamp glow, over sky/sea)
poly([(392,238),(1024,540),(1024,820),(392,300)],(255,206,92),0.42)
poly([(392,238),(1024,620),(1024,770),(392,300)],(255,230,140),0.45)
poly([(330,250),(0,430),(0,620),(330,300)],(255,224,130),0.13)

# lighthouse tower, tapered stripes
# tower x from 292..492 at base, 322..462 at top, y 300..800
def tower_slice(y0,y1,c):
    def edge(y):
        t=(y-300)/500; return 322-30*t,462+30*t
    a,b=edge(y0); d,e=edge(y1); poly([(a,y0),(b,y0),(e,y1),(d,y1)],c)
for i,(y0,y1,c) in enumerate([(300,390,(246,240,224)),(390,480,(214,64,58)),(480,570,(246,240,224)),(570,660,(214,64,58)),(660,800,(246,240,224))]):
    tower_slice(y0,y1,c)
# shading right side
poly([(430,300),(462,300),(492,800),(448,800)],(30,30,60),0.16)
# windows warm
for wy in [430,610]:
    rect(372,wy,416,wy+58,(70,48,40)); rect(380,wy+8,408,wy+50,(255,204,92))
    line(394,wy+8,394,wy+50,5,(70,48,40))
# door
poly([(362,800),(362,716),(394,690),(426,716),(426,800)],(96,58,42))
circle(414,758,6,(255,204,92))
# gallery + lamp room
rect(296,282,488,306,(38,44,62))
for x in range(306,484,26): rect(x,248,x+6,284,(38,44,62))
rect(296,244,488,252,(38,44,62))
rect(330,168,454,250,(38,44,62)); rect(342,178,442,242,(255,214,102))
circle(392,210,42,(255,244,190)); circle(392,210,26,(255,255,235))
for x in [342,374,406,436]: rect(x,178,x+6,242,(38,44,62))
poly([(314,170),(392,104),(470,170)],(190,52,50))
circle(392,100,12,(38,44,62)); line(392,100,392,74,6,(38,44,62))


# sleepy little boat in the beam, right
ellipse(884,896,128,18,(8,24,44),0.45)
poly([(796,862),(984,862),(950,912),(830,912)],(146,84,50))
rect(796,848,984,868,(178,108,62))
line(890,848,890,700,9,(96,62,40))
poly([(898,712),(898,836),(964,836)],(250,240,218))   # droopy sail
poly([(882,728),(882,836),(830,836)],(238,222,192))
arc(930,778,20,math.radians(20),math.radians(160),6,(120,96,70))  # closed sleepy eye on sail
arc(856,778,14,math.radians(20),math.radians(160),5,(120,96,70))
circle(890,686,13,(255,204,92))
for x in [838,890,940]: circle(x,886,11,(255,226,170))
# wake
for i in range(4): arc(830-i*8,922+i*15,40+i*15,math.radians(190),math.radians(320),4,(140,205,230))

# ---- penguin hero, foreground right of tower ----
ellipse(618,902,150,28,(10,16,30),0.4)
# feet
ellipse(560,892,52,20,(244,150,52)); ellipse(676,892,52,20,(244,150,52))
for fx in [528,556,584,644,672,700]: line(fx,880,fx,898,5,(200,110,36))
# body
ellipse(618,712,132,188,(34,42,60))
ellipse(618,700,118,176,(48,58,80))
# belly
ellipse(618,744,88,138,(250,246,236))
# flippers: left down, right holding mug up
ellipse(492,716,34,104,(34,42,60)); ellipse(744,690,34,96,(34,42,60))
# head integrated; face
ellipse(618,540,104,96,(48,58,80))
ellipse(578,552,44,58,(250,246,236)); ellipse(658,552,44,58,(250,246,236))
# sleepy-but-proud eyes looking toward boat
circle(580,542,13,(22,26,36)); circle(656,542,13,(22,26,36))
circle(585,537,4,(255,255,255)); circle(661,537,4,(255,255,255))
arc(580,536,20,math.radians(190),math.radians(330),7,(34,42,60))
arc(656,536,20,math.radians(210),math.radians(350),7,(34,42,60))
ellipse(548,584,18,11,(244,160,150),0.75); ellipse(688,584,18,11,(244,160,150),0.75)
arc(580,530,22,math.radians(200),math.radians(340),10,(48,58,80))
arc(656,530,22,math.radians(200),math.radians(340),10,(48,58,80))
# beak
poly([(592,572),(644,572),(618,606)],(244,150,52))
line(598,578,638,578,4,(200,110,36))
# knit hat
arc(618,512,104,math.radians(180),math.radians(360),46,(214,64,58))
rect(510,492,726,528,(190,52,50))
for x in range(526,720,24): line(x,496,x,524,5,(160,40,42))
circle(618,402,30,(250,240,218)); circle(618,402,20,(255,248,232))
# scarf
rect(522,612,714,656,(230,96,64))
for x in range(540,710,28): line(x,616,x,652,6,(196,70,46))
poly([(664,648),(716,648),(700,758),(652,736)],(230,96,64))
for i in range(4): line(660+i*13,742,656+i*13,772,6,(196,70,46))
circle(618,634,13,(255,214,102))
# mug of cocoa in right flipper + steam
line(738,700,788,730,34,(34,42,60))
rect(772,700,846,778,(64,140,170)); ellipse(809,702,37,12,(110,70,44)); ellipse(809,700,28,8,(146,96,58))
circle(792,694,10,(255,250,240)); circle(820,692,12,(255,250,240))  # marshmallows bobbing on the cocoa
arc(852,738,24,math.radians(-80),math.radians(80),10,(64,140,170))
circle(809,742,17,(255,240,210))
for sx in [792,818]:
    pts=[(sx+10*math.sin(i/9*math.pi),684-i*6) for i in range(10)]
    for i in range(9): line(pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],5,(235,245,250))
# lantern at feet, with a soft warm halo so it reads as a second light source
circle(477,858,58,(255,206,92),0.16); circle(477,858,38,(255,220,130),0.18)
rect(452,826,502,890,(38,44,62)); rect(460,836,494,880,(255,204,92)); circle(477,858,13,(255,244,190))
arc(477,828,20,math.radians(180),math.radians(360),6,(38,44,62))

# foreground snow/foam specks on rocks
for x,y in [(180,920),(300,970),(560,960),(660,930)]:
    ellipse(x,y,30,8,(220,236,248),0.55)

out=os.environ.get("ENTRY_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
raw=b"".join(b"\x00"+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
png=b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0))+chunk(b"IDAT",zlib.compress(raw,9))+chunk(b"IEND",b"")
path=os.path.join(out,"entry.png"); open(path,"wb").write(png)
print(path, W, H, len(png))
