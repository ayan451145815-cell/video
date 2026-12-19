from PIL import Image,ImageDraw,ImageFont,ImageFilter
import cv2,numpy as np, json,subprocess as sp,math,wave
cv2.setNumThreads(2)
cfg=json.load(open('timeline.json'));blue=cfg['blue'];ink=cfg['ink'];beats=cfg['beats']
def ease(x):return 1-(1-min(1,max(0,x)))**3
def card(t,a,b,k):
 im=Image.new('RGBA',(760,320));d=ImageDraw.Draw(im)
 d.rounded_rectangle((44,48,716,288),46,(9,19,50,96));im=im.filter(ImageFilter.GaussianBlur(18));d=ImageDraw.Draw(im);d.rounded_rectangle((44,34,716,274),46,'white')
 def label(x,y,s,size,c=ink):
  font=ImageFont.truetype('/usr/share/fonts/truetype/'+('noto/NotoNaskhArabic' if not s.isascii() else 'dejavu/DejaVuSans')+'-Bold.ttf',size)
  l,u,r,v=d.textbbox((0,0),s,font=font);d.text((x-(l+r)/2,y-(u+v)/2),s,c,font=font)
 if k=='timer':
  d.ellipse((105,77,255,227),'#edf2ff');d.arc((105,77,255,227),-90,-90+360*ease((t-a)/1.2),blue,12);label(180,150,'3',77,blue);label(461,154,'SECONDS',63)
 elif k=='seconds':
  n=max(1,sum(t>=beat for beat in beats))
  u=ease((t-beats[n-1])/.32)
  d.ellipse((100,62,284,246),'#edf2ff')
  d.arc((100,62,284,246),-90,-90+120*(n-1+u),blue,13)
  label(192,154,str(n),int(98+12*math.sin(math.pi*u)),blue)
  label(477,154,'SECOND' if n==1 else 'SECONDS',59)
 elif k=='honesty':label(380,150,'سچ سچ بتائیں',93)
 elif k=='you':
  label(395,152,'خود کو بھی؟',98,blue)
 else:label(380,150,k,58)
 p=ease((t-a)/.29)*ease((b-t)/.21);im.putalpha(im.getchannel('A').point(lambda x:x*p))
 return im,round(106+48*(1-p))
s=np.zeros(48000*17);x=np.arange(7200)/48000
for t,f in zip(beats,[540,680,810]):
 i=int(t*48000);s[i:i+len(x)]=.035*np.sin(2*np.pi*f*x)*np.exp(-32*x)*(1-np.exp(-500*x))
with wave.open('assets/ticks.wav','wb') as w:w.setparams((1,2,48000,0,'NONE','NONE'));w.writeframes((s*32767).astype('int16'))
cap=cv2.VideoCapture('review/original.mp4');start=round(cfg['in']*30);cap.set(1,start)
out=sp.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -ss 1.033333 -t 14.6 -i raw/IMG_3092.MOV -ss 1.033333 -t 14.6 -i assets/ticks.wav -filter_complex [1:a]highpass=f=75,afftdn=nr=6:nf=-45,acompressor=threshold=0.16:ratio=2:makeup=1.3[voice];[voice][2:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9:level=0:latency=1[a] -map 0:v -map [a] -c:v libx264 -threads 3 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags faststart review/edit2.mp4'.split(),stdin=sp.PIPE)
for i in range(start,round(cfg['out']*30)):
 t=i/30;ok,F=cap.read();assert ok
 z=1+.045*sum(ease((t-beat)/.72) for beat in beats)*(1-ease((t-10.4)/.55))
 F=cv2.warpAffine(F,cv2.getRotationMatrix2D((540,820),0,z),(1080,1920))
 F=cv2.convertScaleAbs(F,alpha=1.012,beta=2)
 for a,b,k in cfg['cards']:
  if a<t<b:
   im,y=card(t,a,b,k);A=np.asarray(im);p=A[:,:,3:4].astype('float32')/255;roi=F[y:y+320,160:920];roi[:]=roi*(1-p)+A[:,:,2::-1]*p
   if abs(t-a-.5)<.017:im.save('assets/'+k+'.png')
 if t>14.7:F=cv2.convertScaleAbs(F,alpha=.5+.5*math.cos(math.pi*min(1,(t-14.7)/.9)))
 out.stdin.write(F.tobytes())
out.stdin.close();assert out.wait()==0
