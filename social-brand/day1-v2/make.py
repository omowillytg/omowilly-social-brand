from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import pathlib, random, math
ROOT=pathlib.Path.home()/'workspace/social-brand/day1-v2'
W,H=1080,1350; S=2
PUR=(102,16,166); LIL=(183,140,255); WHT=(255,255,255)
portrait=Image.open(pathlib.Path.home()/'workspace/user/media_library/image/Transparent_Portrait_of_Young_Man.png').convert('RGBA')
portrait=portrait.crop(portrait.getchannel('A').getbbox())
logo=Image.open(pathlib.Path.home()/'workspace/user/media_library/image/Omowilly_Simple_Logo.png').convert('RGBA')
def F(name,size,weight=600):
    f=ImageFont.truetype(str(ROOT/'fonts'/name),size*S)
    try:f.set_variation_by_axes([weight])
    except:pass
    return f
def sg(s,w=700):return F('SpaceGrotesk.ttf',s,w)
def mr(s,w=500):return F('Manrope.ttf',s,w)
def canvas(top=(8,5,14),bottom=(0,0,0)):
    im=Image.new('RGB',(W*S,H*S))
    px=im.load()
    for y in range(H*S):
        t=y/(H*S);c=tuple(int(top[i]+(bottom[i]-top[i])*t) for i in range(3))
        for x in range(0,W*S,8):
            for dx in range(8):px[x+dx,y]=c
    return im.convert('RGBA')
def glow(im,cx,cy,r,color=PUR,alpha=150):
    ov=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    d.ellipse([(cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S],fill=color+(alpha,))
    im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(90*S)))
def grain(im,amt=10):
    random.seed(7);n=Image.effect_noise((W*S//2,H*S//2),28).resize(im.size).convert('L')
    ov=Image.merge('RGBA',(n,n,n,Image.new('L',im.size,amt)));im.alpha_composite(ov)
def text(d,xy,s,font,fill=WHT,anchor='la',tracking=0,stroke=0,stroke_fill=None):
    x,y=xy[0]*S,xy[1]*S
    if tracking:
        widths=[d.textlength(ch,font=font) for ch in s];total=sum(widths)+tracking*S*(len(s)-1)
        if anchor[0]=='m':x-=total/2
        elif anchor[0]=='r':x-=total
        for ch,w in zip(s,widths):
            d.text((x,y),ch,font=font,fill=fill,anchor='l'+anchor[1],stroke_width=stroke*S,stroke_fill=stroke_fill);x+=w+tracking*S
    else:d.text((x,y),s,font=font,fill=fill,anchor=anchor,stroke_width=stroke*S,stroke_fill=stroke_fill)
def paste_portrait(im,h,cx,bottom):
    w=int(portrait.width*h/portrait.height);p=portrait.resize((w*S,h*S),Image.LANCZOS)
    # soft shadow
    sh=Image.new('RGBA',im.size,(0,0,0,0));a=p.getchannel('A').filter(ImageFilter.GaussianBlur(18*S))
    black=Image.new('RGBA',p.size,(0,0,0,170));black.putalpha(a.point(lambda v:int(v*.55)))
    im.alpha_composite(black,(int((cx-w/2+10)*S),int((bottom-h+14)*S)))
    im.alpha_composite(p,(int((cx-w/2)*S),int((bottom-h)*S)))
def paste_logo(im,size,x,y):
    l=logo.resize((size*S,size*S),Image.LANCZOS)
    mask=Image.new('L',(size*S,size*S),0);ImageDraw.Draw(mask).rounded_rectangle([0,0,size*S,size*S],radius=14*S,fill=255)
    l.putalpha(mask);im.alpha_composite(l,(x*S,y*S))
def pill(d,box,fill,outline=None,width=1):
    d.rounded_rectangle([box[0]*S,box[1]*S,box[2]*S,box[3]*S],radius=(box[3]-box[1])//2*S,fill=fill,outline=outline,width=width*S)
def save(im,name):
    grain(im,7);im.convert('RGB').resize((W,H),Image.LANCZOS).save(ROOT/name,quality=94)
    print(name)

# A editorial split
im=canvas((16,8,28),(0,0,0));glow(im,900,420,430,PUR,170);d=ImageDraw.Draw(im)
# right panel diagonal
d.polygon([(650*S,0),(1080*S,0),(1080*S,1350*S),(520*S,1350*S)],fill=(58,8,96,255))
d.line([(650*S,0),(520*S,1350*S)],fill=LIL+(255,),width=3*S)
paste_logo(im,64,64,56);text(d,(144,72),'OMOWILLY',sg(25,700),tracking=3)
text(d,(64,150),'BRAND & BUSINESS BUILDER',mr(17,700),LIL+(255,),tracking=3)
for i,(line,col) in enumerate([('I BUILD',WHT),('BRANDS',WHT),('& BUSINESSES.',LIL)]):
    text(d,(60,205+i*104),line,sg(88 if i<2 else 72,700),col+(255,))
d.rectangle([64*S,535*S,150*S,541*S],fill=PUR+(255,))
for i,line in enumerate(['Starting with the store.','I help Shopify brands build','the store, build the brand,','and grow sales.']):
    text(d,(64,575+i*40),line,mr(27,500),(225,218,240,255))
# vertical descriptor in purple field
vt=Image.new('RGBA',(700*S,60*S),(0,0,0,0));vd=ImageDraw.Draw(vt)
text(vd,(350,8),'BRANDING  ·  CONVERSION',mr(19,700),(220,200,255,220),anchor='ma',tracking=4)
im.alpha_composite(vt.rotate(90,expand=True),(930*S,120*S));d=ImageDraw.Draw(im)
paste_portrait(im,760,835,1350)
text(d,(64,1015),'Omobowale',sg(42,700));text(d,(64,1065),'Williams',sg(42,700))
text(d,(64,1125),'Founder, Omowilly',mr(22,600),LIL+(255,))
pill(d,(64,1200,500,1272),WHT+(255,));text(d,(282,1236),'DM “STORE” — FREE REVIEW',mr(21,800),(20,5,35,255),anchor='mm',tracking=1)
text(d,(64,1305),'@omoboworks',mr(19,600),(190,180,210,255))
save(im,'option-a.jpg')

# B repeated type center
im=canvas((10,4,20),(0,0,0));glow(im,540,650,520,PUR,155);d=ImageDraw.Draw(im)
paste_logo(im,58,64,52);text(d,(138,68),'OMOWILLY',sg(24,700),tracking=3)
text(d,(1016,68),'@omoboworks',mr(20,600),(200,190,220,255),anchor='ra')
lines=[('BUILD THE STORE',(150,90,220,90)),('BUILD THE BRAND',(255,255,255,42)),('GROW SALES',(150,90,220,90)),('BUILD THE STORE',(255,255,255,30))]
for i,(line,col) in enumerate(lines):text(d,(540,205+i*118),line,sg(92,700),col,anchor='ma',tracking=1)
paste_portrait(im,760,540,1160)
# descriptor labels
for (x,y,label,anch) in [(70,675,'SHOPIFY STORES','la'),(1010,675,'BRAND STRATEGY','ra'),(70,760,'CONVERSION','la'),(1010,760,'BUSINESS BUILDER','ra')]:
    f=mr(18,800);w=d.textlength(label,font=f)/S+34
    x0=x if anch=='la' else x-w
    pill(d,(x0,y,x0+w,y+44),(10,5,18,210),LIL+(180,),1)
    text(d,(x0+w/2,y+22),label,f,WHT+(255,),anchor='mm',tracking=2)
d.rectangle([0,1160*S,1080*S,1350*S],fill=(0,0,0,235))
text(d,(540,1182),'OMOBOWALE WILLIAMS',sg(44,700),anchor='ma',tracking=2)
text(d,(540,1242),'Brand & Business Builder  ·  Founder, Omowilly',mr(21,600),LIL+(255,),anchor='ma')
pill(d,(320,1280,760,1332),WHT+(255,));text(d,(540,1306),'DM “STORE” — FREE REVIEW',mr(20,800),(20,5,35,255),anchor='mm',tracking=1)
pill(d,(330,1310,750,1342),PUR+(255,)) if False else None
save(im,'option-b.jpg')

# C minimal luxury arch
im=canvas((14,10,20),(2,2,4));glow(im,540,560,460,PUR,120);d=ImageDraw.Draw(im)
d.rounded_rectangle([36*S,36*S,1044*S,1314*S],radius=28*S,outline=(150,120,190,160),width=2*S)
paste_logo(im,54,72,66);text(d,(142,80),'OMOWILLY',sg(23,700),tracking=4)
text(d,(1008,82),'FOR SHOPIFY BRANDS',mr(16,700),(190,175,215,255),anchor='ra',tracking=2)
text(d,(540,165),'OMOBOWALE',sg(96,700),anchor='ma',tracking=2)
text(d,(540,268),'WILLIAMS',sg(96,700),LIL+(255,),anchor='ma',tracking=14)
# arch portrait
arch=Image.new('RGBA',(520*S,560*S),(0,0,0,0));ad=ImageDraw.Draw(arch)
ad.rounded_rectangle([0,0,520*S,560*S],radius=260*S,fill=(42,10,72,255))
ad.rectangle([0,300*S,520*S,560*S],fill=(42,10,72,255))
im.alpha_composite(arch,(280*S,405*S))
# portrait clipped to arch
layer=Image.new('RGBA',im.size,(0,0,0,0));paste_portrait(layer,650,540,1010)
mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask)
md.rounded_rectangle([280*S,405*S,800*S,965*S],radius=260*S,fill=255);md.rectangle([280*S,700*S,800*S,965*S],fill=255)
layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',im.size,0),mask));im.alpha_composite(layer)
d=ImageDraw.Draw(im)
text(d,(540,1005),'Brand & Business Builder',sg(36,700),anchor='ma')
text(d,(540,1058),'I help Shopify brands build the store,',mr(25,500),(225,218,240,255),anchor='ma')
text(d,(540,1095),'build the brand, and grow sales.',mr(25,500),(225,218,240,255),anchor='ma')
pill(d,(300,1160,780,1232),WHT+(255,));text(d,(540,1196),'DM “STORE” FOR A FREE REVIEW',mr(21,800),(20,5,35,255),anchor='mm',tracking=1)
text(d,(540,1262),'@omoboworks  ·  Founder, Omowilly',mr(20,600),(190,180,210,255),anchor='ma')
save(im,'option-c.jpg')
