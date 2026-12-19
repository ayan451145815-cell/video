# video
## IMG_3092 · vertical video editor

Current cut [V4](review/edit4.mp4) runs 19.5 seconds at 1080 × 1920. V2 supplies the speaker, cards and zoom. V3 supplies the final title. The reference soundtrack ends before the Instagram sting.

### Review
Use Python 3.12, FFmpeg with libass, DejaVu, Liberation Serif and Noto Naskh Arabic. Install with `python -m pip install -r requirements.txt`. Run `python server.py` and visit http://localhost:3000 on the editing computer. Keep the review server private.

### Rebuild
Run from the repository root with the original media and review proxy in place. Back up exports before rerendering.

1. V1 uses `python render.v1` with the original timeline in review/project.zip in a separate working copy.
2. V2 uses `python render.py` and timeline.json.
3. V3 uses `python cut3.py && bash mix3.sh` with titles.ass.
4. V4 uses `bash mix4.sh` after V2 and V3.

See docs/production.md for proxy preparation and transcription. The original camera recording and two references are in raw/. ref.mp4 is HKPB4515.MP4. words.json is the working transcript. Verify the closing line before publishing. All media and transcripts are personal project materials.

### Download all media
Install Git LFS before cloning. Run `git lfs install`, then `git clone https://github.com/ayan451145815-cell/video.git`. In an existing checkout run `git lfs pull` and `git lfs fsck`. Check the full working files with `sha256sum -c SHA256SUMS`.
