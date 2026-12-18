# Physarum

**DESIGN 4197 · Final Project 1 · Nina Drummond**

**▶ Live site:** https://ninaa26.github.io/slime-mold/
**The specimen** (a single, lifelike colony on a recursive tree): https://ninaa26.github.io/slime-mold/specimen/

![Slime mould colonies build a road along a line of oat flakes](physarum.gif)

*Physarum polycephalum*, a slime mould, is one cell with millions of nuclei and no nervous system, yet it builds efficient networks between food. Here about a million sensing tips, split into rival colonies, each follow the same six rules. Every colour is a colony.

**The question.** How much of what looks designed needs a designer? Nothing here has a plan or sees the whole. The networks, borders and roads come from tips that smell only a few pixels ahead, and from colonies that know each other only through what they leave behind.

## The rules, in plain language
1. **Sense.** Each tip smells three spots ahead of it: left, straight and right.
2. **Turn.** It turns toward the strongest smell. Its own colony's trail smells good; other colonies' trails smell bad.
3. **Move.** It takes one step forward. The screen has no edges: leave one side, arrive on the other.
4. **Leave a trail.** It drops a little of its colony's chemical where it stands.
5. **Spread and fade.** Every trail blurs into its neighbours and fades a little each step.
6. **Food.** Oat flakes give off a scent every colony follows. The colonies race to a flake, crowd it and eat it away, then their networks relax.

## What emerges (nobody coded this)
- **Networks.** No tip knows the pattern, yet each colony weaves a branching web of veins.
- **Territories.** Because rival trails smell bad, each colony threads its network through the gaps the others leave.
- **Roads.** Lay a line of oat flakes and the colonies build a road along it, then dissolve it once the food is eaten.
- **Healing.** Stir a hole into the network and it closes up again.

## Switch a rule off
The "How it grows" panel has a switch for each rule that shapes the design. Keys 1 to 4 work too. Each switch shows what that rule is responsible for:

| Rule switched off | What happens |
|---|---|
| **1 · Follow your own trail** | No network forms. The tips scatter into a grainy fog. |
| **2 · Avoid other colonies** | The borders disappear. The colonies grow straight through each other. |
| **3 · Spread and fade** | Nothing is forgotten. Old paths never close and the dish silts up into blobs. |
| **4 · Smell food** | The colonies ignore the oats, so no roads form. |

## The oats
Every flake is generated on the spot from its own random seed, so no two are alike. Each one is a height field lit per pixel. It has a ragged, egg-shaped outline (sometimes broken), the crease down its middle, faint lengthwise striations from the roller, a curled golden rim, mottled cream-to-toast colour, and sometimes a strip of bran or a germ scar.

## Controls
| Input | Effect |
|---|---|
| **Click** | Drop an oat flake and watch the colonies compete for it |
| **Drag** | Lay a line of oat flakes: the colonies build a road along it |
| **Shift-drag** | Stir the colonies: the holes you carve heal |
| **‹ ›** | Step through numbered patterns. Each number always grows the same rules (Tidepool, Ember, Moss, Coral, Marigold, Lichen, Plasmodium, Kelp, …) |
| **1 2 3 4** | Switch a rule off or on: follow, avoid, fade, food |
| **Space · R · H** | Pause, start again, hide everything |

Each pattern changes the colony count and four numbers per colony (sensor angle, reach, turn and fade), shown in the "How it grows" panel. Same rules, different parameters, very different networks.

## The specimen
[`specimen/`](specimen/) is the companion piece: one colony that behaves like the living cell. It forages for food on a recursive tree (*The Nature of Code* 8.6), a Petri dish of oat flakes or leaf veins. A pale fan resolves into tubes, and you can switch each of its five rules off to see what that rule contributes.

## Inspiration and credits
- Jones (2010), *Characteristics of pattern formation and evolution in approximations of Physarum transport networks*, Artificial Life.
- Tero et al. (2010), *Rules for biologically inspired adaptive network design*, Science.
- Sage Jenson (2019), *Physarum*.
- Michael Fogleman, *physarum*, a multi-species simulation in Go.
- Patt Vira, *Slime Molds (Physarum)*, p5.js coding tutorial.
- Built with Claude Code.

## Tech
A single HTML file with WebGL2: agent positions live in textures and step on the GPU, which is how about a million tips run in real time. Needs a browser with WebGL2 (any current Chrome, Safari, Firefox or Edge).

## Re-rendering the GIF
```bash
python3 tools/capture_server.py        # serves the repo on http://127.0.0.1:8777
```
Open `http://127.0.0.1:8777/index.html?rec` (main piece) or `/specimen/index.html?rec` and let it run. The page POSTs each frame to `/frame`, which saves it into `.frames/`. Then:
```bash
python3 tools/make_gif.py .frames out.gif     # or ffmpeg for a smaller file
```
`physarum.gif` was encoded with ffmpeg at 540 px and 12 fps to keep it under 7 MB.
