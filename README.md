# Physarum: a slime mould on a recursive tree

**DESIGN 4197 · Final Project 1 · Nina**

**▶ Live site:** https://ninaa26.github.io/slime-mold/

![A yellow slime mould spreading up a recursive tree and resolving into a network of tubes](slime-mold.gif)

## Thesis
A slime mould has no brain, no plan and no view of the whole. It still designs a transport network that links food with close to the shortest tubes. I gave it a designed form to work on: the recursive tree from *The Nature of Code* (8.6), which is itself a few rules repeated. **Two rule systems meet here.** The tree's branching rules make the playing field, and the mould's local rules redraw it as a network of its own. The question is how much of what we call design can come from feedback alone, without intent.

## The rules, in plain language
Thousands of sensing tips belong to one cell. Each tip only knows what is right in front of it:

1. **Sense and steer.** Each tip smells three points ahead (left, centre and right) and turns toward the strongest smell.
2. **Lay tube.** Where it steps, it leaves trail, more on food than on bare ground, so paths that get used get stronger.
3. **Forget.** Every trail spreads and fades a little each step, so tubes nobody uses disappear.
4. **Avoid where you've been.** It leaves slime behind and dislikes the smell of it, so it keeps exploring instead of circling.
5. **Eat.** Food it reaches is slowly used up, and a few tips hop back onto food the colony has already found.

## What emerges (nobody coded this)
- A pale **fan** pushes out over the tree, then **resolves behind itself into veins**.
- The veins **thicken along the routes that carry the most traffic** (trunk and main branches) while unused side paths fade. No tip knows where the food is.
- When you inoculate a second colony, the two **fuse into one network**.
- When you hold the attractant somewhere new, the network **reroutes** and the old tubes are reabsorbed.

**Switch a rule off to see what it does** (the *Rules* buttons):

| Rule switched off | What happens (checked in the browser) |
|---|---|
| Sense | No network at all, just a shapeless blob diffusing out from the base |
| Lay tube | Nothing forms. Tips wander, but no path is ever reinforced, so the mould is invisible |
| Forget | Every path ever taken stays, so the colony silts up into a thick smear |
| Avoid slime | It keeps going back over its own paths and covers about a fifth less of the tree |
| Eat | Food never runs out, so instead of thinning into a few strong tubes it keeps smearing over everything (about 30% more ground after 1,500 steps, fewer thick tubes) |

## Controls
| Input | Effect |
|---|---|
| **Click** (or drag) | Inoculate: a new plasmodium starts there |
| **Move the mouse** | Hold a chemoattractant over that spot |
| **Rules buttons** | Switch each of the five rules on or off |
| **1 · 2 · 3** | Substrate: Tree · Petri dish with oat flakes · Leaf veins |
| **Space · R** | Pause · reseed |
| **I · H** | Show or hide the rules panel · hide all panels |
| Sliders | Speed, number of sensing tips, sensor angle, tube decay, slime avoidance |

Works on touch screens too.

## Inspiration and credits
- Jeff Jones (2010), *Characteristics of pattern formation and evolution in approximations of Physarum transport networks*, the agent model behind rules 1–3.
- Tero, Kobayashi and Nakagaki (2007), tube adaptation: tubes carrying flow thicken.
- Reid et al. (2012), slime as externalised spatial memory (rule 4).
- Daniel Shiffman, *The Nature of Code*: 8.6 recursive tree (the substrate), and Ch. 5 autonomous agents.
- Sage Jenson, *Physarum* (2019), for the visual idea.
- Colours sampled from photographs of living *P. polycephalum* (Wikimedia Commons).
- Built with Claude (Claude Code), with me directing each design decision.

## Run it locally
Open `slime-mold.html` in a browser. It's a single file with no dependencies.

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


Open `http://127.0.0.1:8777/slime-mold.html?rec` to run the scripted capture.
