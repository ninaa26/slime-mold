# slime-mold

*Physarum polycephalum* — a slime mould foraging on a recursive tree.
A single self-contained HTML sketch, plus the two-step pipeline that turns it
into a looping GIF.

Open `slime-mold.html` in a browser. No install, no build step.

## Files

| | |
|---|---|
| `slime-mold.html` | The simulation. Everything is inline — no dependencies. |
| `slime-mold.gif` | The rendered loop, 5.7 MB. |
| `tools/capture_server.py` | Serves the sketch and catches the frames it POSTs back. |
| `tools/make_gif.py` | Assembles those frames into a GIF on one stable palette. |

## Re-rendering the GIF

```bash
python3 tools/capture_server.py
```

Serves the repo on <http://127.0.0.1:8777> and writes each frame the page POSTs
to `/frame` into `.frames/` as `f0000.png`, `f0001.png`, … Open the sketch from
that URL and let it run. `PORT` and `FRAME_DIR` override the defaults.

Then:

```bash
python3 tools/make_gif.py .frames slime-mold.gif
```

Arguments are `src`, `out`, `scale`, `duration_ms`, `dither`, `colors` —
defaults `.frames`, `slime-mold.gif`, `1.0`, `40`, `fs`, `255`. It samples every
sixth frame to build one palette for the whole clip, so colours don't crawl
between frames. Needs `Pillow`.

`.frames/` is gitignored — it runs to ~92 MB for a full capture and this
pipeline regenerates it.

## Where this came from

Built inside a worktree of the `nin-alb` repo and carried its files around by
accident; the two projects are unrelated. Extracted to its own repo on
2026-09-21. The `slime-mold.gif`, `slime-mold.html` and `tools/` here are
byte-identical to the versions on nin-alb's
`claude/slime-mold-interactive-viz-bc9bc0` branch.
