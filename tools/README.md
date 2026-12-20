# Re-rendering the GIF

```bash
python3 tools/capture_server.py        # serves the repo on http://127.0.0.1:8777
```

Open `http://127.0.0.1:8777/index.html?rec` (or `/specimen/index.html?rec`) and let it run. The page POSTs each frame to `/frame`, which saves it into `.frames/`. Then turn the frames into a video or GIF, for example:

```bash
python3 tools/make_gif.py .frames out.gif
```

`physarum.mp4` is the full 12.5-second capture (1080 px, 12 fps). `physarum.gif` is seconds 2.5 to 8.5 of it: 400 px wide, 8 fps, 6 seconds, set to loop forever, about 2.7 MB. It was cut with:

```bash
ffmpeg -ss 2.5 -t 6 -i physarum.mp4 -vf "fps=8,scale=400:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=40:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle" -loop 0 physarum.gif
```
