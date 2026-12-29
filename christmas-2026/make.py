from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib, random, math
HOME=pathlib.Path.home()
ROOT=HOME/'workspace/social-brand/day1-v2'
OUT=HOME/'workspace/your_files/christmas-2026'
W,H=1080,1350; S=2
PUR=(102,16,166); DEEP=(38,6,66); LIL=(183,140,255); WHT=(255,255,255); GOLD=(232,190,106); INK=(18,8,30)
portrait=Image.open(HOME/'workspace/user/media_library/image/Transparent_Portrait_of_Young_Man.png').convert('RGBA')
portrait=portrait.crop(portrait.getchannel('A').getbbox())
logo=Image.open(HOME/'workspace/user/media_library/image/Omowilly_Simple_Logo.png').convert('RGBA')
def F(name,size,weight=600):
    f=ImageFont.truetype(str(ROOT/'fonts'/name),size*S)
    try:f.set_variation_by_axes([weight])
    except:pass
    return f
def sg(s,w=700):return F('SpaceGrotesk.ttf',s,w)
def mr(s,w=500):return F('Manrope.ttf',s,w)
def text(d,xy,s,font,fill=WHT,anchor='la',tracking=0):
    x,y=xy[0]*S,xy[1]*S
    if tracking:
        widths=[d.textlength(ch,font=font) for ch in s];total=sum(widths)+tracking*S*(len(s)-1)
        if anchor[0]=='m':x-=total/2
        elif anchor[0]=='r':x-=total
        for ch,w in zip(s,widths):
            d.text((x,y),ch,font=font,fill=fill,anchor='l'+anchor[1]);x+=w+tracking*S
    else:d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def vgrad(top,bottom):
    im=Image.new('RGB',(W*S,H*S));px=im.load()
    for y in range(H*S):
        t=y/(H*S);c=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3))
        for x in range(0,W*S,16):
            for dx in range(16):px[x+dx,y]=c
    return im.convert('RGBA')
def glow(im,cx,cy,r,color,alpha):
    ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=color+(alpha,))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(90*S)))
def snow(im,n,seed,ymax=1350,alpha=200):
    random.seed(seed);ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    for _ in range(n):
        x,y=random.uniform(0,W),random.uniform(0,ymax);r=random.uniform(1.2,4.2)
        d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=(255,255,255,random.randint(50,alpha)))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1*S)))
def star(d,cx,cy,r,fill):
    pts=[]
    for i in range(8):
        ang=math.pi/2+i*math.pi/4; rad=r if i%2==0 else r*0.32
        pts.append(((cx+rad*math.cos(ang))*S,(cy-rad*math.sin(ang))*S))
    d.polygon(pts,fill=fill)
def bauble(im,x,top_y,r,color):
    d=ImageDraw.Draw(im)
    d.line([x*S,0,x*S,top_y*S],fill=(255,255,255,110),width=2*S)
    d.rounded_rectangle([(x-9)*S,top_y*S,(x+9)*S,(top_y+16)*S],radius=4*S,fill=GOLD+(255,))
    glow(im,x,top_y+16+r,r*1.7,color,70);d=ImageDraw.Draw(im)
    d.ellipse([(x-r)*S,(top_y+14)*S,(x+r)*S,(top_y+14+2*r)*S],fill=color+(255,),outline=(255,255,255,90),width=2*S)
    d.ellipse([(x-r*0.55)*S,(top_y+14+r*0.25)*S,(x-r*0.12)*S,(top_y+14+r*0.68)*S],fill=(255,255,255,110))
def paste_portrait(im,h,cx,bottom):
    w=int(portrait.width*h/portrait.height);p=portrait.resize((w*S,h*S),Image.LANCZOS)
    sh=Image.new('RGBA',im.size,(0,0,0,0));a=p.getchannel('A').filter(ImageFilter.GaussianBlur(16*S))
    black=Image.new('RGBA',p.size,(0,0,0,160));black.putalpha(a.point(lambda v:int(v*.5)))
    im.alpha_composite(black,(int((cx-w/2+8)*S),int((bottom-h+12)*S)))
    im.alpha_composite(p,(int((cx-w/2)*S),int((bottom-h)*S)))
def paste_logo(im,size,x,y):
    l=logo.resize((size*S,size*S),Image.LANCZOS)
    mask=Image.new('L',(size*S,size*S),0);ImageDraw.Draw(mask).rounded_rectangle([0,0,size*S,size*S],radius=14*S,fill=255)
    l.putalpha(mask);im.alpha_composite(l,(x*S,y*S))
def grain(im,amt=6):
    random.seed(11);n=Image.effect_noise((W*S//2,H*S//2),26).resize(im.size).convert('L')
    im.alpha_composite(Image.merge('RGBA',(n,n,n,Image.new('L',im.size,amt))))
def save(im,name):
    grain(im);im.convert('RGB').resize((W,H),Image.LANCZOS).save(OUT/name,quality=95);print(name)

# ---------- A: dark premium ----------
im=vgrad((24,6,44),(4,2,10));glow(im,540,560,540,PUR,165);glow(im,120,1180,300,(70,20,120),90);glow(im,980,180,260,(120,60,180),80)
for x,ty,r,c in [(48,170,28,PUR),(48,360,20,GOLD),(1032,150,30,(140,60,210)),(1032,340,20,GOLD)]:
    bauble(im,x,ty,r,c)
snow(im,240,3)
d=ImageDraw.Draw(im)
paste_logo(im,58,64,52);text(d,(138,68),'OMOWILLY',sg(24,700),tracking=3)
text(d,(540,168),"SEASON'S GREETINGS",mr(21,800),GOLD+(255,),anchor='ma',tracking=7)
text(d,(540,212),'MERRY',sg(158,700),WHT+(255,),anchor='ma',tracking=6)
text(d,(540,372),'CHRISTMAS',sg(118,700),LIL+(255,),anchor='ma',tracking=2)
# divider
d.line([330*S,545*S,500*S,545*S],fill=(183,140,255,170),width=2*S)
d.line([580*S,545*S,750*S,545*S],fill=(183,140,255,170),width=2*S)
star(d,540,545,17,GOLD+(255,))
text(d,(540,582),'Wishing you peace, joy and growth',mr(31,600),(238,232,250,255),anchor='ma')
text(d,(540,624),'this Christmas and into the new year.',mr(31,600),(238,232,250,255),anchor='ma')
paste_portrait(im,665,540,1350)
# bottom fade + name
fade=Image.new('RGBA',im.size,(0,0,0,0));fd=ImageDraw.Draw(fade)
for y in range(1150,1350):
    a=int(235*(y-1150)/200);fd.line([0,y*S,W*S,y*S],fill=(3,1,8,a),width=S)
im.alpha_composite(fade);d=ImageDraw.Draw(im)
text(d,(540,1218),'OMOBOWALE WILLIAMS',sg(38,700),WHT+(255,),anchor='ma',tracking=2)
text(d,(540,1272),'Brand & Business Builder  ·  Founder, Omowilly',mr(21,600),LIL+(255,),anchor='ma')
save(im,'omowilly-merry-christmas-dark.jpg')

# ---------- B: light editorial ----------
im=vgrad((253,250,255),(240,232,252));glow(im,540,760,520,(205,175,250),120)
snow(im,0,9)
for x,ty,r,c in [(88,205,26,PUR),(88,350,18,GOLD),(992,195,28,(140,60,210)),(992,345,18,GOLD)]:
    bauble(im,x,ty,r,c)
d=ImageDraw.Draw(im)
d.rounded_rectangle([34*S,34*S,1046*S,1316*S],radius=30*S,outline=(160,120,215,170),width=2*S)
paste_logo(im,54,72,66);text(d,(142,80),'OMOWILLY',sg(23,700),INK+(255,),tracking=4)
text(d,(1008,82),"SEASON'S GREETINGS",mr(16,800),(120,90,170,255),anchor='ra',tracking=3)
text(d,(540,150),'MERRY',sg(112,700),INK+(255,),anchor='ma',tracking=8)
text(d,(540,266),'CHRISTMAS',sg(104,700),PUR+(255,),anchor='ma',tracking=2)
d.line([360*S,412*S,500*S,412*S],fill=(183,140,255,200),width=2*S)
d.line([580*S,412*S,720*S,412*S],fill=(183,140,255,200),width=2*S)
star(d,540,412,15,GOLD+(255,))
# arch
arch=Image.new('RGBA',(500*S,560*S),(0,0,0,0));ad=ImageDraw.Draw(arch)
ad.rounded_rectangle([0,0,500*S,560*S],radius=250*S,fill=DEEP+(255,));ad.rectangle([0,300*S,500*S,560*S],fill=DEEP+(255,))
im.alpha_composite(arch,(290*S,452*S));glow(im,540,700,240,PUR,110)
layer=Image.new('RGBA',im.size,(0,0,0,0));paste_portrait(layer,640,540,1036)
mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask)
md.rounded_rectangle([290*S,452*S,790*S,1012*S],radius=250*S,fill=255);md.rectangle([290*S,720*S,790*S,1012*S],fill=255)
layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',im.size,0),mask));im.alpha_composite(layer)
d=ImageDraw.Draw(im)
text(d,(540,1052),'Wishing you peace, joy and growth',mr(29,600),(60,40,90,255),anchor='ma')
text(d,(540,1094),'this Christmas and into the new year.',mr(29,600),(60,40,90,255),anchor='ma')
text(d,(540,1172),'OMOBOWALE WILLIAMS',sg(34,700),INK+(255,),anchor='ma',tracking=2)
text(d,(540,1222),'Brand & Business Builder  ·  Founder, Omowilly',mr(20,600),PUR+(255,),anchor='ma')
save(im,'omowilly-merry-christmas-light.jpg')
