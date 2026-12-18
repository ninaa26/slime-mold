# DRAFT for Final Project 1. Edit it, then replace README.md with it if you like.

# Physarum: a slime mould foraging on a recursive tree
**DESIGN 4197 · Final Project 1 · Nina**

**Live site:** https://ninaa26.github.io/slime-mold/ *(only works after the repo is made public and Pages is turned on, both your call)*
**Teaser:** ![teaser](slime-mold.gif)

## Thesis
[1–2 sentences in your words: what design question this explores. For example, how a brainless organism "designs" an efficient network, and what that says about form emerging without a designer.]

## The rules, in plain language
Tens of thousands of sensing tips, and each one only knows what is right in front of it:
1. **Sense:** each tip smells the trail just ahead of it, ahead-left and ahead-right (sensor angle slider).
2. **Turn:** it turns toward the strongest smell. If straight ahead is strongest, it holds course.
3. **Move and deposit:** it steps forward and leaves trail behind. Trail laid on nutrient is reinforced harder than trail on bare ground.
4. **Avoid old slime:** it shies away from the slime track it has already left (slime avoidance slider), so it keeps exploring.
5. **Diffuse and decay:** trail spreads and fades every step (tube decay slider). Unused tubes disappear.
6. **Eat:** the colony slowly uses up the nutrient it finds, and some tips resettle onto food that isn't exhausted yet.

## What emerges (nobody coded this)
- A network of tubes linking food sources, close to a shortest-path network.
- An advancing fan-shaped front that explores, then thins out into veins.
- Rerouting when you move the attractor or inoculate a new colony.

## Controls
| Input | Effect |
|---|---|
| Click | Inoculate: a new plasmodium starts there |
| Move the mouse | Hold a chemoattractant over that spot |
| 1 / 2 / 3 | Substrate: Tree · Petri · Leaf |
| Space · R | Pause · reseed |
| Sliders | Speed, sensing tips, sensor angle, tube decay, slime avoidance |

## Inspiration and credits
- Jeff Jones (2010), *Characteristics of pattern formation and evolution in approximations of Physarum transport networks*.
- Sage Jenson, "Physarum" (2019).
- The Nature of Code, autonomous agents.
- Built with Claude (prompts: [number]).

## Rebuilding the GIF
See README.md (capture_server.py → make_gif.py). Open `slime-mold.html?rec` to run the scripted capture.
