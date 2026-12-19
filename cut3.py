import cv2,subprocess as sp
cv2.setNumThreads(2)
cap=cv2.VideoCapture('review/original.mp4');cap.set(1,31)
out=sp.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -vf format=yuv420p,eq=contrast=1.05:brightness=-0.022:saturation=0.93,colorbalance=bs=0.06:bm=0.035,fade=in:d=0.25,tpad=stop_mode=add:stop_duration=6.3,ass=titles.ass -c:v libx264 -threads 3 -preset veryfast -crf 17 visual3.mp4'.split(),stdin=sp.PIPE)
def ease(x):return 1-(1-min(1,max(0,x)))**3
for i in range(31,442):
 t=i/30;ok,F=cap.read();assert ok
 z=1+.045*sum(ease((t-beat)/.72) for beat in [7.4,8.54,9.56])*(1-ease((t-10.4)/.55))
 if z>1:F=cv2.warpAffine(F,cv2.getRotationMatrix2D((540,820),0,z),(1080,1920))
 out.stdin.write(F.tobytes())
out.stdin.close();assert out.wait()==0
