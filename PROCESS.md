# Process notes

How this piece got from a single slime mould on a tree to rival colonies, based on the commit history and my sessions with Claude Code. Claude Code wrote the code. The decisions below are mine.

## The versions

1. **A slime mould on a tree.** The first version was one colony foraging over a recursive tree (*The Nature of Code* 8.6), drawn in 2D canvas, with a small pipeline that captures frames and turns them into a GIF. That's what's in `specimen/` now.
2. **A foraging rewrite (side branch, not kept).** This version tried to act more like the real organism: tips carried food so busy routes thickened, starving tips pulled back, one tip in five kept exploring, and spots got crowded. It also dropped the sliders and panels for a quieter dock and a "How it grows" sheet. None of those extra rules made it into the final piece, which is why they're no longer in the credits.
3. **Rival colonies on the GPU.** About a million tips in two or three colonies, each following its own trail and avoiding the others', in WebGL2. Clicking drops an oat flake, which every colony races for and eats. Dragging lays a line of oats, which the colonies turn into a road. Shift-drag stirs.
4. **Getting the tree version ready to hand in.** A Pages entry point, a plain-language rules panel, switches to turn its rules off, a phone layout, and a README. All of this was done on the tree version first.
5. **The main site swap.** Claude had set the tree version up as the main site. I said that was the wrong slime mould and pointed it at the multi-colony piece. That piece became `index.html` and the tree became `specimen/`.
6. **Real oats.** The oats were 12 pre-drawn sprites that looked like chips. I asked for photorealistic flakes that are a little different every time, like an oatmeal oat and not like a Ruffles chip. Each flake is now generated from its own seed.
7. **Making it explainable.** Four sliders that bend a pattern without losing it, a note on why six rules only get four switches, and a "What's new here" section that separates what I added from what I borrowed.

## Decisions and what I didn't pick

| Decision | Rejected alternative | Why |
|---|---|---|
| Rival colonies as the main piece | The single colony on a tree | One colony only answers half the question: it never has to negotiate with anything. Rival colonies make borders nobody drew, and they only sense each other through their trails, which is the week 4 "two systems sensing each other" prompt. I told Claude the tree was the wrong one when it set that up as the main site. |
| Keep the tree as `specimen/` | Delete it | It's where the project started, and it's closer to the real cell (a fan that turns into tubes), so it works as the organism next to the argument. |
| Rule switches | Only listing the numbers | Switching a rule off is the most direct answer to "how much needs a designer": you see exactly what each rule builds. |
| No switch for sense, move or leave a trail | Six switches | With any of those off nothing happens, so the switch would only show a blank screen. |
| Per-flake generated oats | 12 fixed sprites | I asked for this. The sprites read as chips, not oats. |
| Four sliders that multiply the whole pattern | One slider per colony per number (up to 12) | Twelve sliders is too many to read. Resetting to ×1 on a new pattern keeps "pattern No. 3" meaning the same thing. |
| Food that gets eaten by crowding | Food that lasts forever | If food lasted forever a road would just be a line I drew. Eating faster when crowded means the colonies take the road apart themselves once the food is gone. |

## Where I changed or overruled Claude

- It made the tree sim the main site. I said it was the wrong slime mould and had it swap in the multi-colony piece.
- Its oats looked like ruffled chips. I asked for oatmeal-looking flakes that differ each time.

What I actually typed (copied as is):

> this is the wrong slime mold thing

> wait make the oat photorealistic but still clighly different w each one u generate

> like oatmeal oat not like ruffils chip

## What failed and what changed

- **Oats that looked like chips.** The first oats were 12 pre-drawn sprites with ragged, ridged edges. On screen they read as potato chips, which pulled attention off the colonies and made the dish look like a snack instead of an experiment. Each flake is now generated from its own seed with the crease, roller marks and colour of a real rolled oat.
- **No roads.** In the first version with food you could only drop one flake at a time, and dragging stirred the colonies. They swarmed each dot, ate it and moved on, so nothing like a road ever formed. Making drag lay a line of evenly spaced flakes is what made roads appear, and stirring moved to shift-drag.
- **Guessed rule effects.** The first table of what each specimen rule does was written from guesses, and the entries for "avoid where you've been" and "eat" were wrong. We replaced them with measurements by stepping the sim with each rule off (slime-avoiding off: about 18% less of the dish covered).

## Limitations

- It's an agent model (Jones), not a biology model. There's no flow through tubes, so it doesn't actually solve shortest paths the way the Tokyo rail experiment shows. That's the hook, not a claim.
- Oats you drop aren't seeded, so only the starting pattern is reproducible, not a whole session.
- It needs WebGL2. Phones get fewer tips (about 600k instead of up to 1.4 million).

## Screenshots

| | |
|---|---|
| ![](docs/process/tree_vs_colonies.jpg) | The specimen's single colony (left) and the rival colonies (right). |
| ![](docs/process/oats_before_after.jpg) | The first sprite oats (left) and per-flake oats (right). |
| ![](docs/process/avoid_on_off.jpg) | Pattern No. 3 with "avoid other colonies" on (left) and off (right). |
| ![](docs/process/reach_slider.jpg) | Pattern No. 1 with the reach slider at ×1 (left) and ×0.4 (right). |
