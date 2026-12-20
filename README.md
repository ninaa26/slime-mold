# Physarum

DESIGN 4197 · Final Project 1 · Nina Drummond

**Live site:** https://ninaa26.github.io/slime-mold/
**The specimen** (one colony on a recursive tree, my first version): https://ninaa26.github.io/slime-mold/specimen/

![Slime mould colonies build a road along a line of oat flakes](physarum.gif)

*6-second loop: a line of oats lands and two colonies turn it into a road.*

*Physarum polycephalum* is a slime mould. It's one cell with millions of nuclei and no nervous system, but it still builds efficient networks between pieces of food. In this piece about a million tiny sensing tips, split into two or three rival colonies, all follow the same six rules. Each colour is a colony.

I study biological engineering and design, so I spend a lot of time being the designer. A slime mould got my attention because it does something that looks like design work, linking up food sources efficiently, with nobody in charge. I wanted to see how much of that I could get out of a handful of rules.

## The question

How much of what looks designed needs a designer? Nothing here has a plan or sees the whole screen. The networks, borders and roads come from tips that only smell a few pixels ahead, and from colonies that only know about each other through the trails they leave.

## What's new here

The base rules (sense, turn, move, leave a trail, spread and fade) are Jeff Jones's 2010 Physarum model. The idea of several colonies that like their own trail and dislike the others' comes from Michael Fogleman's multi-species version, and I picked the colour palettes by eye from his images. What I added on top:

- Oats you drop yourself. Each flake gives off a scent all the colonies follow (a known trick, see ProgrammingChaos), but here the flake also gets eaten away by how crowded it is, so a line of oats turns into a road and then the road dissolves once the food is gone.
- Rule switches as the argument. You can turn off four of the rules one at a time and see which part of the "design" each one is responsible for.
- Four sliders that bend the numbers behind a pattern without losing the pattern.
- Oat flakes generated one by one from their own seed, so none look alike.
- The specimen: my first version, a single colony foraging on a recursive tree, kept as a companion piece.

## The rules, in plain language

1. **Sense.** Each tip smells three spots ahead of it: left, straight and right.
2. **Turn.** It turns toward the strongest smell. Its own colony's trail smells good. Other colonies' trails smell bad.
3. **Move.** It takes one step forward. The screen has no edges, so leaving one side puts you on the other.
4. **Leave a trail.** It drops a little of its colony's chemical where it stands.
5. **Spread and fade.** Every trail blurs into its neighbours and fades a little each step.
6. **Food.** Oat flakes give off a scent every colony follows. The colonies race to a flake, crowd it and eat it away, and then their networks relax.

## What emerges (nobody coded this)

None of the rules mention networks, borders or roads. They show up anyway:

- Each colony weaves a branching web of veins, even though no tip knows the pattern.
- Because rival trails smell bad, each colony threads its web through the gaps the others leave, and dark seams form between them.
- A line of oats becomes a road, which falls apart after the food is eaten.
- If you stir a hole into the network it closes back up.

## Switch a rule off

There are six rules but only four switches. Sense, move and leave a trail are the machinery: switch any of them off and nothing happens at all, which doesn't teach you anything. Rule 2 has two halves (follow your own trail, avoid the others), so it gets two switches. The switches are in the "How it grows" panel, or use keys 1 to 4.

| Switch off | What happens |
|---|---|
| 1 · Follow your own trail (rule 2) | No network forms. The tips scatter into a grainy fog. |
| 2 · Avoid other colonies (rule 2) | The borders disappear and the colonies grow straight through each other. |
| 3 · Spread and fade (rule 5) | Nothing gets forgotten. Old paths never close and the dish silts up into blobs. |
| 4 · Smell food (rule 6) | The colonies ignore the oats, so no roads form. |

![Same pattern with "avoid other colonies" on (left) and off (right)](docs/process/avoid_on_off.jpg)

*Pattern No. 3 after the same number of steps. Left: avoid on, so each colony keeps to its own channels. Right: avoid off, and the three colonies tangle through each other.*

## Tune it

Under "Tune it" in the panel there are four sliders. Each one multiplies a number for every colony at once, from ×0.25 to ×2:

- **Sensor angle:** how wide apart the left and right sensors look.
- **Reach:** how far ahead each tip smells.
- **Turn:** how sharply a tip turns each step.
- **Fade:** how fast trails disappear.

The table above the sliders shows the actual values. Picking a new pattern sets the sliders back to ×1, so a pattern number always means the same thing.

![Pattern No. 1 with reach at ×1 (left) and ×0.4 (right)](docs/process/reach_slider.jpg)

*Shorter reach makes smaller cells: the tips can only "see" nearby trail, so the web gets finer.*

## Controls

| Input | Effect |
|---|---|
| Click | Drop an oat flake and watch the colonies compete for it |
| Drag | Lay a line of oat flakes. The colonies build a road along it |
| Shift-drag | Stir the colonies. The holes you carve heal |
| ‹ › | Step through numbered patterns. Each number always grows the same way (Tidepool, Ember, Moss, Coral, Marigold, Lichen, Plasmodium, Kelp, …) |
| 1 2 3 4 | Switch a rule off or on: follow, avoid, fade, food |
| Sliders | Scale sensor angle, reach, turn and fade (see "Tune it") |
| Space · R · H | Pause, start again, hide everything |

A pattern sets the number of colonies and four numbers for each one (sensor angle, reach, turn and fade). Same rules, different numbers, very different networks.

## The oats

The real slime mould experiments (like Nakagaki's maze) fed it oat flakes, so that's the food here too. Each flake is drawn on the spot from its own random seed, so no two look the same. It's a small height map lit from one side, with the crease down the middle, faint ridges from the roller and a mottled cream-to-toast colour.

## The specimen

[`specimen/`](specimen/) is where this started: one colony that acts more like the living cell, foraging across a recursive tree (*The Nature of Code* 8.6), a dish of oat flakes or leaf veins. A pale fan spreads out and turns into tubes behind it. It has five rules, and you can switch each one off:

1. **Sense and steer.** Each tip smells three points ahead and turns toward the strongest.
2. **Lay tube.** It leaves trail where it steps, more on food than on bare ground, so used paths get stronger.
3. **Forget.** Trails spread and fade. Tubes nobody uses disappear.
4. **Avoid where you've been.** It leaves slime behind and dislikes the smell of it, so it keeps exploring.
5. **Eat.** Food it reaches gets used up, and a few tips hop back onto food the colony has already found.

## Process and critique

The short version is below. The longer one, with what changed between versions, is in [PROCESS.md](PROCESS.md).

Claude Code wrote the code (every commit is co-authored with it). The calls below are where the piece changed direction.

- **One colony on a tree → rival colonies on an open field.** The first version was the specimen. When I was getting the submission ready, Claude set the tree version up as the main site, and I told it "this is the wrong slime mold thing": the piece I meant was the multi-colony one. The tree moved to `specimen/`. One colony on a tree makes a nice network, but it only answers half the question, because a single colony never has to negotiate with anything. With rival colonies every border is something nobody drew, and the colonies only know about each other through their trails, which is also the week 4 prompt about two systems sensing each other. The borders ended up being the best evidence for the thesis.
- **Chip-looking oats → oatmeal oats.** The first oats were 12 pre-drawn sprites with ruffled edges. My prompts were "make the oat photorealistic but still clighly different w each one u generate" and then "like oatmeal oat not like ruffils chip". Now each flake is generated from its own seed.
- **Rule switches instead of only showing numbers.** Being able to switch a rule off is the clearest way to answer the question, because you see exactly what each rule builds.
- **Sliders as multipliers.** An earlier foraging version swapped its sliders for a minimal dock, and the main piece only listed its numbers. I added four sliders back, but as multipliers on the whole pattern instead of twelve per-colony sliders, and they reset when you change pattern so the numbered patterns stay reproducible. Twelve sliders would have buried the panel, and I wanted the patterns to stay part of the piece.
- **Food that gets eaten.** If oats lasted forever, a road would just be a permanent line I drew. Having the colonies eat a flake faster the more crowded it is means they take the road apart themselves once the food is gone, so it looks like a decision even though nothing decided it.

**Something that failed.** My first oats. They were 12 pre-drawn sprites with ragged, ridged edges, and on screen they read as potato chips. That pulled attention off the colonies and made the dish look like a snack instead of an experiment. Generating each flake on its own, with the crease and roller marks of a real rolled oat, fixed it. A second one: the first version with food only let you drop single flakes (dragging stirred the colonies), so they just swarmed dots and nothing like a road ever formed. Making drag lay a line of evenly spaced flakes is what made roads show up at all, and stirring moved to shift-drag.

**A limitation.** This is Jones's agent model, not the biology. There's no flow through the tubes, so the networks don't actually find shortest paths between oats the way the real mould does in the Tokyo rail experiment. That comparison is an analogy, not something the sim proves. It also needs WebGL2 and a decent GPU, and the oats you drop aren't seeded, so a session with oats can't be replayed exactly.

![Before and after: the first oat sprites (left) and the per-flake oats (right)](docs/process/oats_before_after.jpg)

![Before and after: the specimen's single colony on a tree (left) and the rival colonies (right)](docs/process/tree_vs_colonies.jpg)

## Inspiration and credits

**Science**
- Jones (2010), *Characteristics of pattern formation and evolution in approximations of Physarum transport networks*, Artificial Life. The core rules (sense, turn, move, deposit, spread and fade) and the parameter names.
- Tero et al. (2010), *Rules for biologically inspired adaptive network design*, Science. The Tokyo rail experiment behind the question. Coverage: [Science](https://www.science.org/content/article/ride-slime-mold-express), [ScienceDaily](https://www.sciencedaily.com/releases/2010/01/100121141051.htm).
- Nakagaki, Yamada & Tóth (2000), *Maze-solving by an amoeboid organism*, Nature. Oat flakes as food.
- Reid et al. (2012), PNAS. The slime trail as outside memory: the specimen's "avoid where you've been" rule.
- Tero, Kobayashi & Nakagaki (2007) and Kamiya (1959). Tubes that carry flow thicken and pulse: the specimen's "lay tube" rule and the way its tubes throb.

**Simulations and code**
- Michael Fogleman, [physarum](https://github.com/fogleman/physarum), a multi-species simulation in Go. The rival-colony idea and the palettes.
- Sage Jenson (2019), [Physarum](https://cargocollective.com/sagejenson/physarum). The classic explanation of Jones's model.
- Patt Vira, [Slime Molds (Physarum)](https://www.pattvira.com/coding-tutorials/v/slime-molds-physarum), p5.js tutorial. The three-sensor setup.
- ProgrammingChaos, [Physarum simulations: programming slime molds](https://www.programmingchaos.dev/physarum-simulations-programming-slime-molds/). Food that gives off a scent.
- [nicoptere/physarum](https://github.com/nicoptere/physarum), a WebGL version with drag-to-draw.
- [DavidMcLaughlin208/SlimeMoldPhysarum](https://github.com/DavidMcLaughlin208/SlimeMoldPhysarum). Showed that a million particles on the GPU is realistic.
- Daniel Shiffman, *The Nature of Code*, 8.6. The recursive tree in the specimen.

**Visual references**
- Wikimedia Commons photographs of living plasmodia (the specimen's yellow).

Built with Claude Code.

## Tech

One HTML file with WebGL2. Each tip's position lives in a texture and updates on the GPU, which is how about a million of them run in real time (fewer on a phone). It needs a browser with WebGL2, which is any current Chrome, Safari, Firefox or Edge.

## Re-rendering the GIF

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
