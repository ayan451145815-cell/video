# IMG_3092 • style trial 01
Review copy only. Source seconds in timeline.json and words.json. Subtract 1.033333 for edited time. The working Urdu transcript is approximate. Check the final question and the possible repeated آپ near 4.2 seconds. hi.json and ur.json are uncorrected machine passes. Cards paraphrase speech.
Reference DWSM8782.MP4 uses staged year and bar reveals, switches to the speaker near 20s and back to comparison graphics near 28s. This cut keeps the speaker throughout.
Use Python with Pillow (RAQM), NumPy, OpenCV, faster-whisper and Flask, FFmpeg, DejaVu Sans Bold and Noto Naskh Arabic Bold. Media excluded. From this directory with raw/IMG_3092.MOV in place run
```
mkdir -p review assets
ffmpeg -i raw/IMG_3092.MOV -vf fps=30,scale=1080:1920 -c:v libx264 -preset ultrafast -crf 15 -c:a aac -movflags faststart review/original.mp4
ffmpeg -i raw/IMG_3092.MOV -vn -ac 1 -ar 16000 raw/IMG_3092.MOV.wav
python transcript.py ur
python render.py
```
render.py is for this vertical cut. Match audio trim constants to any timeline changes. components.py supplies additional panel templates for either orientation. Use short labels and inspect placement for each new shot.

Revision 02 uses a seconds counter, three 4.5% zoom increments, a return at source 10.4s and a 0.9s fade to black.
Revision 03 uses cut3.py then bash mix3.sh. Place HKPB4515.MP4 as raw/ref.mp4. Retain V2 as review/edit2.mp4 for dialogue. Titles use edited time. Outro starts at 13.7 seconds.
V4 uses bash mix4.sh with edit2.mp4 and edit3.mp4. Reference audio ends at 22.45 before the logo sting.
