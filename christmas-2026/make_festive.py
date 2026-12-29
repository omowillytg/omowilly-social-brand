from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib, math
HOME=pathlib.Path.home(); ROOT=HOME/'workspace/social-brand/day1-v2'; OUT=HOME/'workspace/your_files/christmas-2026'
W,H=1080,1350; S=2
PUR=(102,16,166); LIL=(196,154,255); WHT=(255,255,255); GOLD=(240,196,106); RED=(196,30,42); GREEN=(10,77,52); INK=(24,18,32)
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
def text(d,xy,s,font,fill,anchor='ma',tracking=0,shadow=None):
    x,y=xy[0]*S,xy[1]*S
    def draw_at(xx,yy,col):
        if tracking:
            widths=[d.textlength(ch,font=font) for ch in s];total=sum(widths)+tracking*S*(len(s)-1)
            cx=xx-total/2 if anchor[0]=='m' else xx-total if anchor[0]=='r' else xx
            for ch,w in zip(s,widths):
                d.text((cx,yy),ch,font=font,fill=col,anchor='l'+anchor[1]);cx+=w+tracking*S
        else:d.text((xx,yy),s,font=font,fill=col,anchor=anchor)
    if shadow:draw_at(x+3*S,y+4*S,shadow)
    draw_at(x,y,fill)
def bg(path):
    im=Image.open(path).convert('RGBA').resize((W*S,H*S),Image.LANCZOS);return im
def logo_pill(im,cx,y,dark=True):
    d=ImageDraw.Draw(im);label='OMOWILLY';f=sg(23,700)
    tw=d.textlength(label,font=f)/S+3*7; bw=int(54+16+tw+34);bh=72
    x0,y0=cx-bw//2,y
    d.rounded_rectangle([x0*S,y0*S,(x0+bw)*S,(y0+bh)*S],radius=36*S,fill=(8,20,16,205) if dark else (255,255,255,225),outline=(240,196,106,200),width=2*S)
    l=logo.resize((50*S,50*S),Image.LANCZOS)
    mask=Image.new('L',(50*S,50*S),0);ImageDraw.Draw(mask).rounded_rectangle([0,0,50*S,50*S],radius=12*S,fill=255);l.putalpha(mask)
    im.alpha_composite(l,((x0+12)*S,(y0+11)*S));d=ImageDraw.Draw(im)
    text(d,(x0+76,y0+36),label,f,WHT+(255,) if dark else INK+(255,),anchor='lm',tracking=3)
def paste_portrait(im,h,cx,bottom):
    w=int(portrait.width*h/portrait.height);p=portrait.resize((w*S,h*S),Image.LANCZOS)
    a=p.getchannel('A').filter(ImageFilter.GaussianBlur(14*S))
    black=Image.new('RGBA',p.size,(0,0,0,170));black.putalpha(a.point(lambda v:int(v*.55)))
    im.alpha_composite(black,(int((cx-w/2+8)*S),int((bottom-h+10)*S)))
    im.alpha_composite(p,(int((cx-w/2)*S),int((bottom-h)*S)))
def star(d,cx,cy,r,fill):
    pts=[]
    for i in range(8):
        ang=math.pi/2+i*math.pi/4;rad=r if i%2==0 else r*0.32
        pts.append(((cx+rad*math.cos(ang))*S,(cy-rad*math.sin(ang))*S))
    d.polygon(pts,fill=fill)
def name_pill(im,cx,y):
    d=ImageDraw.Draw(im);bw,bh=620,104;x0=cx-bw//2
    d.rounded_rectangle([x0*S,y*S,(x0+bw)*S,(y+bh)*S],radius=52*S,fill=PUR+(242,),outline=(255,255,255,220),width=2*S)
    text(d,(cx,y+34),'OMOBOWALE WILLIAMS',sg(30,700),WHT+(255,),tracking=2)
    text(d,(cx,y+74),'Founder, Omowilly  ·  @omoboworks',mr(20,600),(232,218,255,255))
def save(im,name):
    im.convert('RGB').resize((W,H),Image.LANCZOS).save(OUT/name,quality=95);print(name)

# A festive dark green
im=bg(HOME/'workspace/christmas-2026/media-generation-festive-and-colourful-christma-0-de390452-6466-4d05-904d-abfad61a2359.webp')
# soft dark centre for text legibility
ov=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(ov).ellipse([120*S,90*S,960*S,760*S],fill=(2,26,18,110))
im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(70*S)))
logo_pill(im,540,54,dark=True);d=ImageDraw.Draw(im)
text(d,(540,168),"SEASON'S GREETINGS",mr(21,800),GOLD+(255,),tracking=7,shadow=(0,0,0,160))
text(d,(540,202),'MERRY',sg(150,700),WHT+(255,),tracking=6,shadow=(0,0,0,180))
text(d,(540,352),'CHRISTMAS',sg(112,700),GOLD+(255,),tracking=2,shadow=(0,0,0,180))
d.line([350*S,512*S,500*S,512*S],fill=(240,196,106,220),width=2*S);d.line([580*S,512*S,730*S,512*S],fill=(240,196,106,220),width=2*S)
star(d,540,512,16,GOLD+(255,))
text(d,(540,544),'Wishing you peace, joy and growth',mr(30,600),WHT+(255,),shadow=(0,0,0,170))
text(d,(540,586),'this Christmas and into the new year.',mr(30,600),WHT+(255,),shadow=(0,0,0,170))
paste_portrait(im,640,540,1362)
name_pill(im,540,1196)
save(im,'omowilly-merry-christmas-festive-green.jpg')

# B festive cream
im=bg(HOME/'workspace/christmas-2026/media-generation-festive-and-colourful-christma-0-0dad2bdc-ff36-48ac-95de-e498479f61d1.webp')
logo_pill(im,540,48,dark=False);d=ImageDraw.Draw(im)
d.rounded_rectangle([300*S,136*S,780*S,178*S],radius=21*S,fill=(255,255,255,235))
text(d,(540,146),"SEASON'S GREETINGS",mr(20,800),PUR+(255,),tracking=7)
text(d,(540,182),'MERRY',sg(118,700),GREEN+(255,),tracking=8)
text(d,(540,302),'CHRISTMAS',sg(100,700),RED+(255,),tracking=2)
d.line([360*S,438*S,500*S,438*S],fill=(196,30,42,200),width=2*S);d.line([580*S,438*S,720*S,438*S],fill=(196,30,42,200),width=2*S)
star(d,540,438,15,(214,160,60,255))
# purple arch portrait
arch=Image.new('RGBA',(460*S,520*S),(0,0,0,0));ad=ImageDraw.Draw(arch)
ad.rounded_rectangle([0,0,460*S,520*S],radius=230*S,fill=PUR+(255,));ad.rectangle([0,280*S,460*S,520*S],fill=PUR+(255,))
im.alpha_composite(arch,(310*S,472*S))
layer=Image.new('RGBA',im.size,(0,0,0,0));paste_portrait(layer,600,540,1016)
mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask)
md.rounded_rectangle([310*S,472*S,770*S,992*S],radius=230*S,fill=255);md.rectangle([310*S,720*S,770*S,992*S],fill=255)
layer.putalpha(Image.composite(layer.getchannel('A'),Image.new('L',im.size,0),mask));im.alpha_composite(layer)
d=ImageDraw.Draw(im)
# message pill
d.rounded_rectangle([215*S,1022*S,865*S,1116*S],radius=47*S,fill=(255,255,255,232),outline=(196,30,42,160),width=2*S)
text(d,(540,1046),'Wishing you peace, joy and growth',mr(27,700),(52,38,66,255))
text(d,(540,1084),'this Christmas and into the new year.',mr(27,700),(52,38,66,255))
name_pill(im,540,1146)
save(im,'omowilly-merry-christmas-festive-cream.jpg')
