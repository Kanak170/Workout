"""Builds the app icons (white dumbbell on orange) into native/icons/."""
import os
from PIL import Image, ImageDraw
BG=(255,77,26,255)
W=(255,255,255,255)
OUT=os.path.join(os.path.dirname(__file__),"icons")
def fg(size):
    S=size*4; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    u=S/108*0.8; c=S/2
    def box(x0,y0,x1,y1,r):
        d.rounded_rectangle([c+x0*u,c+y0*u,c+x1*u,c+y1*u],radius=r*u,fill=W)
    box(-17,-3,17,3,1.5)          # handle
    box(-27,-17,-18,17,3)         # inner plates
    box(18,-17,27,17,3)
    box(-34,-12,-26,12,3)         # outer plates
    box(26,-12,34,12,3)
    box(-37,-3,-33,3,1.2)         # end caps
    box(33,-3,37,3,1.2)
    im=im.rotate(35,resample=Image.BICUBIC)
    return im.resize((size,size),Image.LANCZOS)
def legacy(size,round_):
    S=size*4; base=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(base)
    if round_: d.ellipse([0,0,S-1,S-1],fill=BG)
    else: d.rounded_rectangle([0,0,S-1,S-1],radius=S*0.22,fill=BG)
    f=fg(S).resize((int(S*1.5),int(S*1.5)),Image.LANCZOS)
    off=(S-f.width)//2
    base.alpha_composite(f.crop((-off,-off,-off+S,-off+S)),(0,0))
    return base.resize((size,size),Image.LANCZOS)
dens={"mdpi":(48,108),"hdpi":(72,162),"xhdpi":(96,216),"xxhdpi":(144,324),"xxxhdpi":(192,432)}
for n,(l,f) in dens.items():
    p=os.path.join(OUT,"mipmap-"+n); os.makedirs(p,exist_ok=True)
    legacy(l,False).save(os.path.join(p,"ic_launcher.png"))
    legacy(l,True).save(os.path.join(p,"ic_launcher_round.png"))
    fg(f).save(os.path.join(p,"ic_launcher_foreground.png"))
print("icons built")
