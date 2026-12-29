from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib, random, math
HOME=pathlib.Path.home(); ROOT=HOME/'workspace/social-brand/day1-v2'; OUT=HOME/'workspace/your_files/christmas-2026'
W,H=1080,1350; S=2
PUR=(102,16,166); VIO=(146,64,224); LIL=(196,154,255); WHT=(255,255,255); GOLD=(232,184,75); RED=(200,30,43); GREEN=(12,59,46); CREAM=(250,243,230); INK=(18,10,28)
portrait=Image.open(HOME/'workspace/user/media_library/image/Transparent_Portrait_of_Young_Man.png').convert('RGBA')
portrait=portrait.crop(portrait.getchannel('A').getbbox())
logo=Image.open(HOME/'workspace/user/media_library/image/Omowilly_Simple_Logo.png').convert('RGBA')
SERIF='/usr/share/fonts/truetype/noto/NotoSerifDisplay-BlackItalic.ttf'
def F(name,size,weight=600):
    f=ImageFont.truetype(str(ROOT/'fonts'/name),size*S)
    try:f.set_variation_by_axes([weight])
    except:pass
    return f
def sg(s,w=700):return F('SpaceGrotesk.ttf',s,w)
def mr(s,w=500):return F('Manrope.ttf',s,w)
def serif(s):return ImageFont.truetype(SERIF,s*S)
def text(d,xy,s,font,fill,anchor='la',tracking=0):
    x,y=xy[0]*S,xy[1]*S
    if tracking:
        widths=[d.textlength(ch,font=font) for ch in s];total=sum(widths)+tracking*S*(len(s)-1)
        cx=x-total/2 if anchor[0]=='m' else x-total if anchor[0]=='r' else x
        for ch,w in zip(s,widths):
            d.text((cx,y),ch,font=font,fill=fill,anchor='l'+anchor[1]);cx+=w+tracking*S
    else:d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def base(top,bottom):
    im=Image.new('RGB',(W*S,H*S));px=im.load()
    for y in range(H*S):
        t=y/(H*S);c=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3))
        for x in range(0,W*S,16):
            for dx in range(16):px[x+dx,y]=c
    return im.convert('RGBA')
def glow(im,cx,cy,r,color,alpha):
    ov=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(ov).ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=color+(alpha,))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(90*S)))
def snow(im,n,seed):
    random.seed(seed);ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    for _ in range(n):
        x,y=random.uniform(0,W),random.uniform(0,H);r=random.uniform(1,3.6)
        d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=(255,255,255,random.randint(35,150)))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1*S)))
def grain(im,amt=7):
    random.seed(5);n=Image.effect_noise((W*S//2,H*S//2),26).resize(im.size).convert('L')
    im.alpha_composite(Image.merge('RGBA',(n,n,n,Image.new('L',im.size,amt))))
def star(d,cx,cy,r,fill):
    pts=[]
    for i in range(8):
        a=math.pi/2+i*math.pi/4;rad=r if i%2==0 else r*0.3
        pts.append(((cx+rad*math.cos(a))*S,(cy-rad*math.sin(a))*S))
    d.polygon(pts,fill=fill)
def bauble(im,x,top,r,color,y0=0):
    d=ImageDraw.Draw(im);d.line([x*S,y0*S,x*S,top*S],fill=(255,255,255,130),width=2*S)
    d.rounded_rectangle([(x-9)*S,top*S,(x+9)*S,(top+15)*S],radius=4*S,fill=GOLD+(255,))
    glow(im,x,top+15+r,r*1.8,color,65);d=ImageDraw.Draw(im)
    d.ellipse([(x-r)*S,(top+13)*S,(x+r)*S,(top+13+2*r)*S],fill=color+(255,),outline=(255,255,255,100),width=2*S)
    d.ellipse([(x-r*.55)*S,(top+13+r*.25)*S,(x-r*.12)*S,(top+13+r*.68)*S],fill=(255,255,255,120))
def paste_portrait(im,h,cx,bottom):
    w=int(portrait.width*h/portrait.height);p=portrait.resize((w*S,h*S),Image.LANCZOS)
    a=p.getchannel('A').filter(ImageFilter.GaussianBlur(15*S));black=Image.new('RGBA',p.size,(0,0,0,170));black.putalpha(a.point(lambda v:int(v*.5)))
    im.alpha_composite(black,(int((cx-w/2+8)*S),int((bottom-h+11)*S)));im.alpha_composite(p,(int((cx-w/2)*S),int((bottom-h)*S)))
def paste_logo(im,size,x,y):
    l=logo.resize((size*S,size*S),Image.LANCZOS);mask=Image.new('L',(size*S,size*S),0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,size*S,size*S],radius=13*S,fill=255);l.putalpha(mask);im.alpha_composite(l,(x*S,y*S))
def script_word(im,word,cx,cy,size,color,angle=-4):
    f=serif(size);tmp=Image.new('RGBA',(900*S,320*S),(0,0,0,0));d=ImageDraw.Draw(tmp)
    d.text((450*S,160*S),word,font=f,fill=color+(255,),anchor='mm')
    tmp=tmp.rotate(angle,expand=True,resample=Image.BICUBIC)
    im.alpha_composite(tmp,(int(cx*S-tmp.width/2),int(cy*S-tmp.height/2)))
def save(im,name):
    grain(im);im.convert('RGB').resize((W,H),Image.LANCZOS).save(OUT/name,quality=95);print(name)

# ---- 1 Portrait hero + oversized stacked type (black-purple, festive accents) ----
im=base((22,10,40),(5,3,12));glow(im,800,700,520,PUR,170);glow(im,180,240,340,(52,18,96),110)
# big arch behind portrait right
d=ImageDraw.Draw(im)
d.rounded_rectangle([560*S,300*S,1030*S,1350*S],radius=235*S,fill=(66,14,112,255))
d.rectangle([560*S,700*S,1030*S,1350*S],fill=(66,14,112,255))
d.arc([560*S,300*S,1030*S,770*S],180,360,fill=GOLD+(200,),width=3*S)
d.line([560*S,535*S,560*S,1350*S],fill=GOLD+(200,),width=3*S);d.line([1030*S,535*S,1030*S,1350*S],fill=GOLD+(200,),width=3*S)
snow(im,70,4)
paste_portrait(im,950,800,1356)
for x,top,r,c in [(952,0,34,RED),(1018,90,25,GOLD),(884,150,22,VIO)]:
    bauble(im,x,top,r,c)
d=ImageDraw.Draw(im)
paste_logo(im,56,64,56);text(d,(136,72),'OMOWILLY',sg(24,700),WHT+(255,),tracking=3)
text(d,(66,196),'SEASON\'S GREETINGS',mr(20,800),GOLD+(255,),tracking=5)
text(d,(60,238),'MERRY',sg(138,700),WHT+(255,))
text(d,(60,378),'CHRIS',sg(138,700),LIL+(255,))
text(d,(60,518),'TMAS',sg(138,700),LIL+(255,))
star(ImageDraw.Draw(im),492,470,20,GOLD+(255,))
d=ImageDraw.Draw(im)
for i,line in enumerate(['Wishing you peace,','joy and growth this','Christmas and into','the new year.']):
    text(d,(66,730+i*46),line,mr(31,500),(238,232,250,255))
d.rectangle([66*S,946*S,150*S,952*S],fill=RED+(255,))
text(d,(66,982),'OMOBOWALE WILLIAMS',sg(27,700),WHT+(255,),tracking=1)
text(d,(66,1024),'Founder, Omowilly',mr(22,600),LIL+(255,))
text(d,(66,1246),'@omoboworks',mr(21,700),(205,192,228,255),tracking=2)
star(d,486,690,18,GOLD+(255,));star(d,120,1140,13,GOLD+(220,))
save(im,'omowilly-christmas-pinterest-1-portrait-hero.jpg')

# ---- 2 Minimal premium emerald, one motif ----
im=base((14,66,50),(6,38,29));glow(im,540,820,500,(18,92,68),130)
snow(im,45,8)
d=ImageDraw.Draw(im)
paste_logo(im,54,64,58);text(d,(134,74),'OMOWILLY',sg(23,700),CREAM+(255,),tracking=3)
text(d,(1016,74),'25 · 12',mr(20,700),(214,228,218,255),anchor='ra',tracking=3)
text(d,(540,196),'SEASON\'S GREETINGS FROM OMOWILLY',mr(19,800),GOLD+(255,),anchor='ma',tracking=5)
text(d,(540,238),'Merry',sg(124,700),CREAM+(255,),anchor='ma')
text(d,(540,362),'Christmas',sg(124,700),CREAM+(255,),anchor='ma')
# arch portrait with gold ring + wreath dots
arch=Image.new('RGBA',(470*S,540*S),(0,0,0,0));ad=ImageDraw.Draw(arch)
ad.rounded_rectangle([0,0,470*S,540*S],radius=235*S,fill=PUR+(255,));ad.rectangle([0,300*S,470*S,540*S],fill=PUR+(255,))
im.alpha_composite(arch,(305*S,548*S));glow(im,540,760,230,VIO,90)
layer=Image.new('RGBA',im.size,(0,0,0,0));paste_portrait(layer,620,540,1112)
mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask)
md.rounded_rectangle([305*S,548*S,775*S,1088*S],radius=235*S,fill=255);md.rectangle([305*S,820*S,775*S,1088*S],fill=255)
layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',im.size,0),mask));im.alpha_composite(layer)
d=ImageDraw.Draw(im)
d.arc([305*S,548*S,775*S,1018*S],180,360,fill=GOLD+(255,),width=3*S)
d.line([305*S,783*S,305*S,1088*S],fill=GOLD+(255,),width=3*S);d.line([775*S,783*S,775*S,1088*S],fill=GOLD+(255,),width=3*S)
star(d,540,522,20,GOLD+(255,))
for x,top,r,c in [(92,210,24,RED),(988,210,24,GOLD)]:
    bauble(im,x,top,r,c,y0=128)
d=ImageDraw.Draw(im)
paste_logo(im,54,64,58);text(d,(134,74),'OMOWILLY',sg(23,700),CREAM+(255,),tracking=3)
text(d,(1016,74),'25 · 12',mr(20,700),(214,228,218,255),anchor='ra',tracking=3)
text(d,(540,1136),'Wishing you peace, joy and growth this Christmas.',mr(27,600),CREAM+(255,),anchor='ma')
text(d,(540,1196),'OMOBOWALE WILLIAMS  ·  @omoboworks',mr(20,800),GOLD+(255,),anchor='ma',tracking=3)
save(im,'omowilly-christmas-pinterest-2-minimal-emerald.jpg')

# ---- 3 Typographic poster, tonal purple ----
im=base((20,9,38),(7,4,16));glow(im,820,1050,460,PUR,150)
snow(im,55,12);d=ImageDraw.Draw(im)
paste_logo(im,54,64,56);text(d,(134,72),'OMOWILLY',sg(23,700),WHT+(255,),tracking=3)
text(d,(1016,72),'@omoboworks',mr(20,600),(205,192,228,255),anchor='ra')
for i,line in enumerate(['CHRIS','TMAS','CHRIS','TMAS']):
    col=(58,28,102,255) if i%2==0 else (44,20,82,255)
    text(d,(36,150+i*238),line,sg(252,700),col)
script_word(im,'Merry',470,520,190,GOLD,-5)
paste_portrait(im,700,790,1356)
for x,top,r,c in [(896,150,26,RED),(968,226,19,GOLD)]:
    bauble(im,x,top,r,c,y0=112)
d=ImageDraw.Draw(im)
star(d,930,300,22,GOLD+(255,));star(d,150,930,16,GOLD+(230,))
text(d,(64,1090),'Wishing you peace,',mr(32,600),WHT+(255,))
text(d,(64,1136),'joy and growth',mr(32,600),WHT+(255,))
text(d,(64,1182),'this Christmas.',mr(32,600),WHT+(255,))
d.rectangle([64*S,1246*S,148*S,1252*S],fill=RED+(255,))
text(d,(64,1272),'OMOBOWALE WILLIAMS',sg(24,700),WHT+(255,),tracking=1)
save(im,'omowilly-christmas-pinterest-3-typographic.jpg')
