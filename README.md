# Physarum

*Physarum polycephalum* is a single cell with millions of nuclei and no brain. Fed oat
flakes on agar, it spreads out, finds the food, and then pulls back into a network of tubes
that links the flakes by short, sturdy routes. It is the organism that solved a maze
(Nakagaki 2000) and redrew the Tokyo rail network (Tero 2010).

This is a live simulation of that behaviour. About 20,000 growing tips each follow the same
six simple rules. None of them knows the shape of the network. It emerges anyway.

**Try it:** https://ninaa26.github.io/slime-mold/

![The plasmodium spreads from the centre of an agar plate, finds the oat flakes and hardens into veins between them](slime-mold.gif)

## Play

| | |
|---|---|
| **Click** | Drop an oat flake. A tube reaches it and joins it to the network. |
| **Hold** | Start a new colony at that spot. |
| **1 · 2 · 3** | Agar plate, tree, leaf. |
| **Space · R · H** | Pause, start over, hide everything. |

The interface fades away when you stop moving. **How it grows** (bottom right) explains
the rules with diagrams.

## The six rules

Every tip, every step:

1. **Sense.** Smell three spots just ahead: left, straight and right.
2. **Turn.** Turn toward the strongest smell. Food and the colony's own tubes smell good;
   its old slime trail smells bad.
3. **Step and build.** Move forward one step and lay down a little tube. If the spot ahead is
   too crowded, stay put and turn somewhere random.
4. **Fade.** Everything blurs a little and fades 5.5% per step. Busy tubes stay thick;
   abandoned ones disappear.
5. **Feed and carry.** A tip that reaches food carries it back through the tubes, and tube laid
   while carrying is thicker. The routes between food become the main veins.
6. **Give up.** A tip that searches too long without food withdraws into food the colony already
   holds, so dead-end branches thin away. One tip in five never gives up, and keeps the front
   exploring.

Rules 1 to 4 are Jeff Jones's agent model of *Physarum* (2010). Rules 5 and 6 add the two
behaviours that make the real organism forage: tubes carrying flow thicken (Tero et al. 2010),
and tubes that find nothing retract, while an expansion front keeps searching.

## Reading the colours

The colours are sampled from photographs of living plasmodia. The organism is lemon-yellow
and reflective, not luminous, so everything is lit by one lamp from the upper left.

- **Deep yellow:** thick tubes carrying the most flow.
- **Pale cream:** the advancing fan, before it resolves into tubes.
- **Grey film:** the old slime trail. The organism avoids it, which works as an external
  memory of where it has already searched (Reid et al. 2012).
- Tubes swell and relax on a slow cycle, like the organism's shuttle streaming.

## Substrates

- **Agar plate:** seven oat flakes in a glass dish, the classic lab setup.
- **Tree:** a recursive tree after *The Nature of Code* 8.6. The branches are nutrient.
- **Leaf:** a decaying leaf whose veins are nutrient.

## Files

| | |
|---|---|
| `index.html` | The simulation. One self-contained file, no build step. |
| `slime-mold.gif` | The teaser loop. |
| `prototype/` | The first version, kept for reference. |
| `tools/capture_server.py` | Serves the sketch and saves the frames it posts back. |
| `tools/make_gif.py` | Builds a GIF from those frames on one stable palette. |

### Re-rendering the GIF

```bash
python3 tools/capture_server.py          # serves the repo on http://127.0.0.1:8777
# open http://127.0.0.1:8777/index.html?rec and let it run to the end
python3 tools/make_gif.py .frames slime-mold.gif 0.8
```

`?rec` runs a scripted 150-frame take at 900×560, dropping oat flakes as it goes. `make_gif.py`
takes `src out scale duration_ms dither colors` and needs Pillow.

## References

- Nakagaki, Yamada & Tóth (2000). Maze-solving by an amoeboid organism. *Nature* 407.
- Tero et al. (2010). Rules for biologically inspired adaptive network design. *Science* 327.
- Jones (2010). Characteristics of pattern formation and evolution in approximations of
  Physarum transport networks. *Artificial Life* 16(2).
- Reid et al. (2012). Slime mold uses an externalized spatial "memory" to navigate in complex
  environments. *PNAS* 109.
- Jenson (2019). *Physarum*. The agent model as a drawing tool.
- Vira, P. *Slime Molds (Physarum)*, p5.js coding tutorial. https://www.pattvira.com/coding-tutorials/v/slime-molds-physarum
- Shiffman, *The Nature of Code*, chapter 8.

---

Nina Drummond · DESIGN 4197/6197 AI, Design & Creativity · Cornell University, Fall 2026.
Built with Claude Code.
