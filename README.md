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

**Science (the rules and behaviour)**
- Jones (2010), *Characteristics of pattern formation and evolution in approximations of Physarum transport networks*, Artificial Life. The core rules (sense, turn, move, deposit, diffuse and fade), the parameters, and the crowding rule in the specimen.
- Tero et al. (2010), *Rules for biologically inspired adaptive network design*, Science (the Tokyo rail experiment). Tubes that carry flow thicken: the "feed and carry" rule. Coverage: [Science](https://www.science.org/content/article/ride-slime-mold-express), [ScienceDaily](https://www.sciencedaily.com/releases/2010/01/100121141051.htm).
- Nakagaki, Yamada & Tóth (2000), *Maze-solving by an amoeboid organism*, Nature. Oat flakes as food and shortest-path pruning.
- Reid et al. (2012), PNAS. The slime trail as external memory, so the mould avoids its own old slime.
- Tero, Kobayashi & Nakagaki (2007) and Kamiya (1959). Tube adaptation and shuttle streaming.
- [A bottom-up model of Physarum foraging (arXiv 2412.19790)](https://arxiv.org/html/2412.19790). An expanding front keeps exploring while the network behind it refines: the one-in-five explorers.
- [Speed–accuracy trade-offs in Physarum foraging](https://pmc.ncbi.nlm.nih.gov/articles/PMC3025689/). Pulling back from food it doesn't prefer: the "give up" rule.

**Simulations and code**
- Michael Fogleman, [physarum](https://github.com/fogleman/physarum), a multi-species simulation in Go. The rival-colony idea and the look (palettes picked by eye from its images).
- Sage Jenson (2019), [Physarum](https://cargocollective.com/sagejenson/physarum). The classic explanation of Jones's model.
- Patt Vira, [Slime Molds (Physarum)](https://www.pattvira.com/coding-tutorials/v/slime-molds-physarum), p5.js coding tutorial. The three-sensor setup.
- ProgrammingChaos, [Physarum simulations: programming slime molds](https://www.programmingchaos.dev/physarum-simulations-programming-slime-molds/). Food that gives off a scent: the oat scent.
- [nicoptere/physarum](https://github.com/nicoptere/physarum), a WebGL version with drag-to-draw interaction.
- [DavidMcLaughlin208/SlimeMoldPhysarum](https://github.com/DavidMcLaughlin208/SlimeMoldPhysarum). A million particles on the GPU is realistic.
- Daniel Shiffman, *The Nature of Code*, 8.6. The recursive tree used as the substrate in the first specimen.

**Visual references**
- Wikimedia Commons photographs of living plasmodia (the yellow).
- Reference images for the cellular-mesh Field substrate and the colony palettes.

Built with Claude Code.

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
