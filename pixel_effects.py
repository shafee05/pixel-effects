"""24 original animated pixel effects. Render frames or transparent sprite sheets."""
import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter

def p3(x):
    x=max(0,min(1,x)); return 1-(1-x)**3

EFFECTS=["SPIRIT LOTUS","CRIMSON X SLASH","METEOR IMPACT","JUDGMENT GREATSWORD","HUNDRED FIST BARRAGE","BUBBLE SHIELD","NEON SIGN","GRAVITY DOME","BOSS BAR ORNATE","VOID COLLAPSE","DRAGON UPPERCUT","SOUL LANTERN WARD","RAILGUN PIERCE","THUNDER MATRIX","FROST GLACIER SLASH","LIQUID ORB HP","SHADOW DASH AFTERIMAGE","CONSTELLATION FALL","STREET LAMP","CHEST TIER UPGRADE","STUN STARS HALO","TIDAL CREST SLASH","SACRED TOME ORBIT","MANA SIPHON VORTEX"]
COLS=[(255,140,200),(255,40,50),(255,150,60),(255,220,120),(255,190,90),(140,220,255),(255,80,220),(170,120,255),(255,200,70),(150,80,255),(255,110,60),(255,190,110),(120,240,255),(255,240,120),(160,235,255),(90,255,170),(180,160,255),(255,240,180),(255,210,130),(255,200,80),(255,240,150),(90,200,255),(240,220,170),(120,180,255)]
COLS=[(255,140,200),(255,40,50),(255,150,60),(255,220,120),(255,190,90),(140,220,255),(255,80,220),(170,120,255),(255,200,70),(150,80,255),(255,110,60),(255,190,110),(120,240,255),(255,240,120),(160,235,255),(90,255,170),(180,160,255),(255,240,180),(255,210,130),(255,200,80),(255,240,150),(90,200,255),(240,220,170),(120,180,255)]

def star(d,cx,cy,r,col):
 pts=[]
 for i in range(10):
  a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*0.45
  pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
 d.polygon(pts,fill=col)
def render_effect(idx,t=0.0,palette_shift=0,transparent=True):
 lt=t
 # low-res pixel canvas 108x130, upscaled nearest
 im=Image.new('RGBA',(108,130),(0,0,0,0) if transparent else (16,8,28,255)); d=ImageDraw.Draw(im,'RGBA')
 for gx in range(0,108,9): d.line([(gx,0),(gx,130)],fill=(70,45,110,90),width=1)
 for gy in range(0,130,9): d.line([(0,gy),(108,gy)],fill=(70,45,110,90),width=1)
 c=COLS[(idx+palette_shift)%len(COLS)]; cx,cy=54,65
 ph=(lt*0.85+idx*0.37)%1.0; pulse=0.82+0.28*math.sin(lt*6+idx)
 # particles
 for i in range(52):
  a=i*2.4+lt*1.7; r=18+22*((i*37)%10)/10
  x=cx+r*math.cos(a); y=cy+r*0.8*math.sin(a)-((lt*14+i*9)%26)
  sz=1+(i%3); d.rectangle([x,y,x+sz,y+sz],fill=(255,255,255,230) if i%5==0 else c+(210,))
  if i%4==0: d.line([(x,y),(x-6*math.cos(a),y-6*math.sin(a))],fill=c+(140,),width=1)
 if idx==0: # lotus
  for k in range(-2,3):
   x=cx+k*15; h=int((30-abs(k)*7)*pulse)
   d.polygon([(x-9,cy+22),(x,cy+22-h),(x+9,cy+22)],fill=c); d.polygon([(x-5,cy+22),(x,cy+26-h),(x+5,cy+22)],fill=(255,220,240))
  d.arc([cx-38,cy+8,cx+38,cy+42],0,180,fill=c,width=3)
 elif idx==1: # X slash
  s=int(34*pulse); d.line([(cx-s,cy-s),(cx+s,cy+s)],fill=c,width=9); d.line([(cx+s,cy-s),(cx-s,cy+s)],fill=(255,120,120),width=9)
  d.line([(cx-s,cy-s),(cx+s,cy+s)],fill=(255,255,255),width=3)
 elif idx==2: # meteor
  mx=20+ph*55; my=18+ph*55
  for i in range(6): d.line([(mx-i*7,my-i*7),(mx-i*7-12,my-i*7-12)],fill=(255,170,80,220-i*30),width=5-i//2)
  d.ellipse([mx-13,my-13,mx+13,my+13],fill=c); d.ellipse([mx-6,my-6,mx+6,my+6],fill=(255,240,200))
  if ph>0.75: d.ellipse([cx-34,cy+18,cx+34,cy+42],outline=c,width=3)
 elif idx==3: # greatsword falling
  y=cy-38+int(16*math.sin(lt*3.2))
  d.polygon([(cx-8,y),(cx+8,y),(cx+5,y+58),(cx,y+72),(cx-5,y+58)],fill=(230,235,255))
  d.line([(cx,y+4),(cx,y+62)],fill=c,width=3); d.rectangle([cx-20,y-6,cx+20,y],fill=c); d.rectangle([cx-3,y-20,cx+3,y-6],fill=(120,80,50))
  d.ellipse([cx-30,cy+42,cx+30,cy+56],outline=c,width=2)
 elif idx==4: # fists
  for r in range(3):
   for col in range(4):
    x=18+col*24; y=34+r*30+int(6*math.sin(lt*9+col+r)); s=int(9*pulse)
    d.ellipse([x-s,y-s,x+s,y+s],fill=c); d.rectangle([x-s,y-2,x+s,y+4],fill=(255,220,180))
 elif idx==5: # bubble shield
  r=int(38*pulse); d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=c,width=4); d.ellipse([cx-r+7,cy-r+7,cx+r-7,cy+r-7],outline=(220,250,255,160),width=2)
  d.arc([cx-r+10,cy-r+8,cx-4,cy-6],180,300,fill=(255,255,255),width=4)
  star(d,cx,cy,10,(255,255,255))
 elif idx==6: # neon sign
  flick=255 if (lt*7)%1>0.12 else 90
  d.rounded_rectangle([14,38,94,92],radius=8,outline=c+(flick,),width=4)
  d.rounded_rectangle([20,44,88,86],radius=6,outline=(120,240,255,flick),width=2)
  d.text((cx,cy),"OPEN",font=ImageFont.load_default(size=22),fill=c+(flick,),anchor="mm")
 elif idx==7: # gravity dome
  d.arc([cx-42,cy-8,cx+42,cy+76],180,360,fill=c,width=5); d.line([(cx-42,cy+34),(cx+42,cy+34)],fill=c,width=3)
  for i in range(8):
   a=math.pi+i*math.pi/7; rr=42-18*ph; x=cx+rr*math.cos(a); y=cy+34+rr*0.9*math.sin(a)
   d.rectangle([x-2,y-2,x+2,y+2],fill=(255,255,255))
  d.ellipse([cx-8,cy+24,cx+8,cy+40],fill=c)
 elif idx==8: # boss bar
  d.rectangle([10,52,98,78],outline=c,width=4); d.rectangle([14,56,14+int(80*ph),74],fill=c)
  for x in (10,98): star(d,x,65,9,c)
  d.text((cx,40),"BOSS",font=ImageFont.load_default(size=16),fill=c,anchor="mm"); d.polygon([(cx,84),(cx-8,98),(cx+8,98)],fill=c)
 elif idx==9: # void
  for r in range(40,6,-7):
   a0=lt*160+r*6; d.arc([cx-r,cy-r,cx+r,cy+r],a0,a0+250,fill=c,width=4)
  d.ellipse([cx-10,cy-10,cx+10,cy+10],fill=(0,0,0),outline=c,width=3)
 elif idx==10: # dragon uppercut
  pts=[(cx-34+ i*4, cy+36-int(58*math.sin(i/17*math.pi*0.72))) for i in range(18)]
  d.line(pts,fill=c,width=9); d.line(pts,fill=(255,200,140),width=3)
  hx,hy=pts[-1]; d.polygon([(hx,hy-14),(hx+20,hy-2),(hx,hy+8)],fill=c); d.ellipse([hx+4,hy-8,hx+9,hy-3],fill=(0,0,0))
 elif idx==11: # lanterns orbit
  for i in range(5):
   a=lt*2.2+i*2*math.pi/5; x=cx+34*math.cos(a); y=cy+24*math.sin(a)
   d.rectangle([x-7,y-10,x+7,y+10],fill=c,outline=(255,240,200),width=2); d.ellipse([x-3,y-4,x+3,y+4],fill=(255,255,220))
  star(d,cx,cy,9,(255,255,255))
 elif idx==12: # railgun
  y=cy+int(4*math.sin(lt*8)); d.rectangle([6,y-4,102,y+4],fill=c); d.rectangle([6,y-1,102,y+1],fill=(255,255,255))
  for i in range(4):
   x=18+i*24+int(ph*18); d.ellipse([x-11,y-11,x+11,y+11],outline=c,width=3)
 elif idx==13: # thunder matrix
  for col in range(4):
   x=18+col*24; off=int(8*math.sin(lt*11+col*2))
   pts=[(x,22),(x-7+off,52),(x+3,52),(x-8-off,92),(x+10,58),(x,58),(x+8,22)]
   d.polygon(pts,fill=c)
 elif idx==14: # frost slash
  d.line([(18,102),(90,28)],fill=c,width=10); d.line([(18,102),(90,28)],fill=(255,255,255),width=3)
  for i in range(7):
   x=22+i*11; y=96-i*10; d.line([(x-7,y),(x+7,y)],fill=c,width=2); d.line([(x,y-7),(x,y+7)],fill=c,width=2)
 elif idx==15: # liquid orb
  r=36; d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=c,width=4)
  lvl=cy+r-int(2*r*(0.35+0.5*ph))
  for x in range(cx-r+4,cx+r-3):
   yy=lvl+int(4*math.sin(x/7+lt*7))
   if (x-cx)**2+(yy-cy)**2<r*r: d.line([(x,yy),(x,cy+r-5)],fill=c,width=2)
  d.arc([cx-r+9,cy-r+8,cx-6,cy-4],180,300,fill=(255,255,255),width=4)
 elif idx==16: # dash afterimages
  for i in range(4):
   x=24+i*20+int(8*math.sin(lt*6)); a=70+i*60
   d.ellipse([x-8,cy-26,x+8,cy-10],fill=c+(a,)); d.rectangle([x-9,cy-10,x+9,cy+26],fill=c+(a,))
   d.line([(x-18,cy+8),(x-4,cy+8)],fill=c+(a,),width=3)
 elif idx==17: # constellation fall
  for i in range(9):
   x=12+(i*29)%86; y=14+int((lt*46+i*31)%96); star(d,x,y,7,c)
   d.line([(x-12,y-16),(x-3,y-4)],fill=(255,240,190,170),width=2)
 elif idx==18: # street lamp
  d.polygon([(cx,34),(cx-34,108),(cx+34,108)],fill=(255,210,130,55))
  d.rectangle([cx-3,44,cx+3,110],fill=(90,90,110)); d.line([(cx,44),(cx+20,44)],fill=(90,90,110),width=5)
  d.ellipse([cx+12,38,cx+28,54],fill=c); d.ellipse([cx+16,42,cx+24,50],fill=(255,255,230))
 elif idx==19: # chest
  d.rectangle([24,66,84,104],fill=(140,85,45),outline=c,width=3)
  lid_y=66-int(20*p3(ph)); d.rectangle([24,lid_y-18,84,lid_y],fill=(170,105,55),outline=c,width=3)
  for i in range(7):
   a=-math.pi/2+(i-3)*0.35; d.line([(cx,64),(cx+38*math.cos(a),64+38*math.sin(a))],fill=c,width=3)
  star(d,cx,58,10,c); d.rectangle([cx-6,76,cx+6,90],fill=c)
 elif idx==20: # stun stars
  for i in range(6):
   a=lt*3.4+i*math.pi/3; x=cx+36*math.cos(a); y=cy-18+13*math.sin(a); star(d,x,y,8,c)
  d.ellipse([cx-17,cy-2,cx+17,cy+32],fill=(255,215,180)); d.line([(cx-9,cy+12),(cx-3,cy+18)],fill=(0,0,0),width=2); d.line([(cx+9,cy+12),(cx+3,cy+18)],fill=(0,0,0),width=2)
 elif idx==21: # tidal crest
  for k in range(3):
   pts=[(8+i*4,86-k*18-int(20*math.sin(i/4+lt*6+k))) for i in range(24)]
   d.line(pts,fill=c,width=6-k)
  d.arc([44,22,96,74],300,130,fill=c,width=7); star(d,82,34,8,(255,255,255))
 elif idx==22: # tome orbit
  d.rectangle([cx-20,cy-14,cx+20,cy+24],fill=(120,70,160),outline=c,width=3); d.line([(cx,cy-14),(cx,cy+24)],fill=c,width=3)
  for i in range(5):
   a=lt*2.6+i*2*math.pi/5; x=cx+40*math.cos(a); y=cy+5+26*math.sin(a); star(d,x,y,7,c)
 elif idx==23: # vortex
  for r in range(42,5,-6):
   a0=-lt*220+r*9; d.arc([cx-r,cy-r,cx+r,cy+r],a0,a0+210,fill=c,width=4)
  d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=(255,255,255))
 # shockwave rings + floor reflection + core flash
 for k in range(3):
  rr=10+((lt*38+k*17)%46); al=int(190*(1-rr/58))
  d.ellipse([cx-rr,cy-rr*0.82,cx+rr,cy+rr*0.82],outline=c+(max(0,al),),width=2)
 d.ellipse([cx-36,cy+40,cx+36,cy+54],fill=c+(70,))
 fl=int(10+8*abs(math.sin(lt*5+idx))); d.ellipse([cx-fl,cy-fl,cx+fl,cy+fl],fill=(255,255,255,60))
 big=im.resize((432,520),Image.NEAREST)
 alpha=big.getchannel('A') if transparent else None
 big_rgb=Image.new('RGB',big.size,(8,3,16)); big_rgb.paste(big,mask=alpha) if transparent else None
 big=big_rgb if transparent else big.convert('RGB')
 # fast bloom: glow computed small, upscaled, screen blend via PIL
 from PIL import ImageChops,ImageEnhance
 small=Image.new('RGB',(108,130),(8,3,16)); small.paste(im,mask=im.getchannel('A')) if transparent else None; small=(small if transparent else im.convert('RGB')).resize((108,130),Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
 glow=small.resize((432,520),Image.BILINEAR)
 glow=ImageEnhance.Brightness(glow).enhance(1.5)
 out=ImageChops.screen(big,glow)
 out=ImageEnhance.Color(out).enhance(1.25)
 out=ImageEnhance.Contrast(out).enhance(1.08)
 if transparent:
  a=alpha.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2))
  out=out.convert('RGBA'); out.putalpha(a)
 return out

def sprite_sheet(idx,frames=8,fps=12,palette_shift=0):
    """One horizontal transparent PNG strip; frame size 432x520."""
    strip=Image.new('RGBA',(432*frames,520),(0,0,0,0))
    for i in range(frames):
        strip.alpha_composite(render_effect(idx,i/fps,palette_shift,True),(432*i,0))
    return strip

def export_all(outdir="sprites",frames=8):
    import os
    os.makedirs(outdir,exist_ok=True)
    for i,name in enumerate(EFFECTS):
        slug=name.lower().replace(" ","-")
        sprite_sheet(i,frames).save(f"{outdir}/{i+1:02d}-{slug}.png")
    return len(EFFECTS)

if __name__=="__main__":
    print(export_all(),"sprite sheets exported to sprites/")
