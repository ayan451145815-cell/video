"""Pillow overlays. Pass a PIL frame for portraits, stills or decoded video."""
from PIL import Image,ImageDraw,ImageFont,ImageOps
def panel(kind,items,progress,frame=None,landscape=False):
 p=min(1,max(0,progress));im=Image.new('RGBA',(720,340));d=ImageDraw.Draw(im);blue='#2854ec'
 d.rounded_rectangle((10,10,710,330),40,'white')
 def text(x,y,s,size=44,color='#10182f'):
  font=ImageFont.truetype('/usr/share/fonts/truetype/'+('dejavu/DejaVuSans' if s.isascii() else 'noto/NotoNaskhArabic')+'-Bold.ttf',size)
  d.text((x,y),s,font=font,fill=color,anchor='mm')
 if frame is not None:
  im.paste(ImageOps.fit(frame,(240,260)),(40,40));text(485,170,items[0])
 elif kind=='bars':
  for j,(s,fraction) in enumerate(items):
   y=65+j*130;text(360,y,s);d.rounded_rectangle((60,y+35,60+600*p*fraction,y+61),13,blue)
 elif kind in ('timeline','diagram'):
  d.line((95,160,95+530*p,160),blue,6)
  for j,s in enumerate(items):
   u=j/max(1,len(items)-1);x=95+530*u
   if u<=p:d.ellipse((x-14,146,x+14,174),blue);text(x,225,s,33)
 elif kind=='counter':text(360,170,str(round(items[0]*p)),100,blue)
 elif kind=='points':text(360,170,items[min(len(items)-1,int(p*len(items)))])
 else:
  for j,s in enumerate(items):text(360,100+85*j,s,40,blue if j==0 else '#10182f')
 return im,((1120,360) if landscape else (180,100))
