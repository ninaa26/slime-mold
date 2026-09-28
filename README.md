# Physarum

*Physarum polycephalum* is a slime mould: one cell with millions of nuclei and no brain, which
still builds efficient networks between food. This piece gives about a million tips, split into
two or three colonies, the same few rules and lets them share one screen. Each colony follows
its own trail and avoids the others', so each weaves its network through the gaps the others leave.
Drop an oat flake and every colony races to it, crowds it and eats it away.

**Try it:** https://ninaa26.github.io/slime-mold/

![Pattern No. 1: a teal colony's walls close into cells, then a line of oat flakes lands and the colonies pull their veins into a road along it](slime-mold.gif)

## Play

| | |
|---|---|
| **Click** | Drop an oat flake. The colonies compete for it and eat it away. |
| **Drag** | Lay a line of oat flakes. The colonies build a road along it. |
| **Shift-drag** | Stir the colonies. The holes you carve heal. |
| **‹ ›** or **← →** | Step through numbered patterns. Each number always grows the same rules. |
| **Space · R · H** | Pause, start the pattern again, hide everything. |

The interface fades when you stop moving. **How it grows** explains the rules and lists the
current pattern's settings. The first 24 numbers are a curated order; every number after that
is a new pattern.

## The rules

Every tip, every step:

1. **Sense.** Smell three spots ahead: left, straight and right.
2. **Turn.** Turn toward the strongest smell. Its own colony's trail smells good; other
   colonies' trails smell bad.
3. **Move.** Take one step forward. The screen has no edges: leave one side, arrive on the other.
4. **Leave a trail.** Drop a little of the colony's chemical.
5. **Spread and fade.** Every trail blurs into its neighbours and fades a little.
6. **Food.** Oat flakes give off a scent that every colony follows. Where the colonies crowd a
   flake, they eat it; when it is gone, their networks relax.

Each colony has its own sensor angle, sensor reach, turn angle, step length and fade rate, and
its own likes and dislikes of the other colonies' trails. Those few numbers are all that separate
cells from stripes from mazes.

Rules 1 to 5 are Jeff Jones's agent model of *Physarum* (2010), run without his crowding rule (in
Jones's model a tip can't step onto an occupied site). Giving several colonies their own chemicals
and letting them repel each other follows Michael Fogleman's multi-species version. The food rule is
mine, carried over from the specimen: real *Physarum* is studied by feeding it oat flakes.

## How it's built

`index.html` is one self-contained file. It runs on the graphics card with WebGL 2:

- each tip is one pixel of a float texture holding its position, heading and colony;
- a fragment shader does sense, turn and move for every tip at once;
- every tip is then drawn as a single additive point into a trail texture, one colour channel
  per colony;
- a second shader blurs and fades the trails on a wrapped grid;
- oat flakes are passed to the sensing shader as a short list; each adds a soft halo of scent,
  and every few steps the page reads the trail under each flake to see how much of it is eaten;
- the final pass normalises each colony's trail by its expected steady-state level, shapes it
  with a gamma curve and lays the colonies' colours over a dark ground.

It needs a browser with WebGL 2 and float textures (any recent desktop Chrome, Edge, Firefox or
Safari).

## The specimen

[`specimen/`](specimen/index.html) is the version that behaves like the living organism: one
colony on an agar plate foraging for oat flakes, where tubes that carry food thicken and dead ends
retract (after Tero et al. 2010). The first prototype is kept in [`prototype/`](prototype/).

## Files

| | |
|---|---|
| `index.html` | The colonies, on the GPU. |
| `specimen/index.html` | The foraging organism, on the CPU. |
| `prototype/` | The first version. |
| `slime-mold.gif` | Teaser loop of pattern No. 1, with a line of oat flakes dropped in. |
| `tools/capture_server.py` | Serves the repo and saves frames the page posts back. |
| `tools/make_gif.py` | Builds a GIF from those frames on one palette. |

To re-render the GIF: run `python3 tools/capture_server.py`, open
`http://127.0.0.1:8777/index.html?rec&n=1` (`n` is the pattern number) and wait for it to finish,
then `python3 tools/make_gif.py .frames slime-mold.gif 0.6`.

## References

- Jones (2010). Characteristics of pattern formation and evolution in approximations of
  Physarum transport networks. *Artificial Life* 16(2).
- Jenson (2019). *Physarum*. https://cargocollective.com/sagejenson/physarum
- Fogleman. *physarum*. https://github.com/fogleman/physarum
- Vira, P. *Slime Molds (Physarum)*, p5.js coding tutorial. https://www.pattvira.com/coding-tutorials/v/slime-molds-physarum
- Tero et al. (2010). Rules for biologically inspired adaptive network design. *Science* 327.
- Nakagaki, Yamada & Tóth (2000). Maze-solving by an amoeboid organism. *Nature* 407.

---

Nina Drummond · DESIGN 4197/6197 AI, Design & Creativity · Cornell University, Fall 2026.
Built with Claude Code.
