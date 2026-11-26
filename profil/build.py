from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=1080; img=Image.new('RGB',(S,S),(0,0,0))
# soft radial light
glow=Image.new('L',(S,S),0); ImageDraw.Draw(glow).ellipse((140,140,940,940),fill=40)
# CTAS: circular mask, slight inset removes white corners
c=Image.open('ctas.jpg').convert('RGB'); w,h=c.size; d=min(w,h)-6
c=c.crop(((w-d)//2,(h-d)//2,(w-d)//2+d,(h-d)//2+d))
D=520; c=c.resize((D,D),Image.LANCZOS)
m=Image.new('L',(D*4,D*4),0); ImageDraw.Draw(m).ellipse((0,0,D*4-1,D*4-1),fill=255); m=m.resize((D,D),Image.LANCZOS)
cx,cy=22,280; img.paste(c,(cx,cy),m)
# TL: crop around hexagon + prodAction
t=Image.open('tl.jpg').convert('RGB').crop((322,245,668,712))
th=600; tw=round(t.width*th/t.height); t=t.resize((tw,th),Image.LANCZOS)
tm=Image.new('L',(tw,th),0); ImageDraw.Draw(tm).rounded_rectangle((6,6,tw-7,th-7),20,fill=255); tm=tm.filter(ImageFilter.GaussianBlur(5))
img.paste(t,(560,cy+D//2-th//2),tm)
# separator
dr=ImageDraw.Draw(img)
for y in range(370,710):
    k=(y-370)/340; col=(int(46+(242-46)*k),int(140+(190-140)*k),int(50+(30-50)*k))
    dr.line((549,y,552,y),fill=col)
img.save('profil-ctas-by-tl.png')
r=img.copy(); mk=Image.new('L',(S,S),0); ImageDraw.Draw(mk).ellipse((0,0,S,S),fill=255)
bg=Image.new('RGB',(S,S),'white'); bg.paste(r,(0,0),mk); bg.save('/tmp/claude-0/-home-user-aha/afaf841f-37d6-5967-9dc4-1b5ca732da47/scratchpad/rond.png')
