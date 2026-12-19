set -e
ffmpeg -y -v error -i review/edit2.mp4 -ss 13.7 -i review/edit3.mp4 -i raw/ref.mp4 -filter_complex "[0:v]setsar=1,setpts=PTS-STARTPTS[v];[1:v]trim=duration=4.9,setpts=PTS-STARTPTS,setsar=1,fade=out:st=4.35:d=0.5[e];[v][e]concat=n=2:v=1:a=0[o];[0:a]aresample=48000,atrim=end=14.6,afade=out:st=14.38:d=0.22[a];[2:a]atrim=start=17.55:end=22.45,asetpts=PTS-STARTPTS,aresample=48000,volume=-6dB,afade=in:d=0.055,afade=out:st=4.71:d=0.19[b];[a][b]concat=n=2:v=0:a=1[m]" -map '[o]' -map '[m]' -r 30 -c:v libx264 -preset veryfast -crf 17 -c:a aac -b:a 192k -movflags faststart review/edit4.mp4
ffmpeg -v error -y -i review/edit4.mp4 -vf 'fps=1/2,scale=115:-2,tile=5x2' -frames:v 1 -an qa4.jpg
ffprobe -v error -show_entries stream=duration review/edit4.mp4
md5sum review/edit4.mp4
