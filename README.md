# fridge-3am-operation-leftovers

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-operation-leftovers/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/warcomander/fridge-3am-operation-leftovers/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

## Operation Leftovers

3 A.M. The fridge light clicks on — and the leftovers are already being
extracted. A miniature SWAT team has breached the shelves: two operators
rappel down from the jam jar past the milk and pickles, an officer with
binoculars guards a pizza slice bigger than he is, a ladder team secures
the takeout box, the navigator reads the map by the mustard — and one
operator dangles upside down on the cheese block.

One image, one raid: bright fridge light, very serious faces, and a
pizza that never stood a chance.

## How it works

- `source.jpg` — the original 1344x756 scene.
- `build_entry.py` — deterministic Pillow build: square crop on the fridge
  interior (dropping the dark kitchen and open door), resize to
  1024x1024, adaptive 256-colour palette PNG so the result stays under
  the 1 MiB cap. Writes `entry.png`.
- `main.ts` — Node standard library only. Copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (or `/output`) as `entry.png`, failing loudly if
  the file is missing, empty, or over 1 MiB.

## Rebuild

```sh
python3 build_entry.py
node main.ts
```
