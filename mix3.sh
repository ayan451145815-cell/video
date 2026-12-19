set -e
ffmpeg -v error -y -i visual3.mp4 -i review/edit2.mp4 -i raw/ref.mp4 -filter_complex '[1:a]atrim=end=13.7,asetpts=PTS-STARTPTS,afade=t=out:st=13.61:d=0.09,aresample=48000[a];[2:a]atrim=start=17.55:end=23.85,asetpts=PTS-STARTPTS,aresample=48000,volume=-6dB,afade=t=in:d=0.055,afade=t=out:st=6.13:d=0.17,apad=whole_dur=6.3,atrim=end=6.3[b];[a][b]concat=n=2:v=0:a=1[m]' -map 0:v -map '[m]' -c:v copy -c:a aac -b:a 192k -movflags faststart review/edit3.mp4
ffmpeg -v error -y -i review/edit3.mp4 -vf "select='eq(n,57)+eq(n,144)+eq(n,200)+eq(n,238)+eq(n,267)+eq(n,325)+eq(n,403)+eq(n,450)',scale=162:288,tile=4x2" -frames:v 1 check3.jpg
ffprobe -v error -show_entries stream=duration review/edit3.mp4
ffmpeg -v error -i review/edit3.mp4 -f null -
