from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=1080; img=Image.new('RGB',(S,S),(0,0,0))
# soft radial light
glow=Image.new('L',(S,S),0); ImageDraw.Draw(glow).ellipse((140,140,940,940),fill=40)
# CTAS: circular mask, slight inset removes white corners
c=Image.open('ctas.jpg').convert('RGB'); w,h=c.size; d=min(w,h)-6
c=c.crop(((w-d)//2,(h-d)//2,(w-d)//2+d,(h-d)//2+d))
D=420; c=c.resize((D,D),Image.LANCZOS)
m=Image.new('L',(D*4,D*4),0); ImageDraw.Draw(m).ellipse((0,0,D*4-1,D*4-1),fill=255); m=m.resize((D,D),Image.LANCZOS)
cx,cy=90,300; img.paste(c,(cx,cy),m)
# TL: crop around hexagon + prodAction
t=Image.open('tl.jpg').convert('RGB').crop((320,240,670,715))
th=470; tw=round(t.width*th/t.height); t=t.resize((tw,th),Image.LANCZOS)
tm=Image.new('L',(tw,th),0); ImageDraw.Draw(tm).rounded_rectangle((0,0,tw-1,th-1),40,fill=255); tm=tm.filter(ImageFilter.GaussianBlur(14))
img.paste(t,(595,cy+D//2-th//2),tm)
# separator
dr=ImageDraw.Draw(img)
for y in range(370,650):
    k=(y-370)/280; col=(int(46+(242-46)*k),int(140+(190-140)*k),int(50+(30-50)*k))
    dr.line((540,y,543,y),fill=col)
# caption
f=lambda s,b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
parts=[('CTAS',f(52),(60,170,60)),(' by ',f(40,False),(170,170,170)),('TL',f(52),(242,190,30))]
W=sum(dr.textlength(s,font=fo) for s,fo,_ in parts); x=(S-W)/2
for s,fo,col in parts:
    dr.text((x,850),s,font=fo,fill=col,anchor='ls'); x+=dr.textlength(s,font=fo)
img.save('profil-ctas-by-tl.png')
r=img.copy(); mk=Image.new('L',(S,S),0); ImageDraw.Draw(mk).ellipse((0,0,S,S),fill=255)
bg=Image.new('RGB',(S,S),'white'); bg.paste(r,(0,0),mk); bg.save('/tmp/claude-0/-home-user-aha/afaf841f-37d6-5967-9dc4-1b5ca732da47/scratchpad/rond.png')
