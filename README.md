[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/imnotripper/deny-everything-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/imnotripper/deny-everything-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

# Deny Everything: The Golden Retriever Sofa Cushion Contest

![A golden retriever denying the exploded sofa cushion](screenshots/entry.png)

The cushion has exploded. Fluff is on the seat, the arms, the rug, the
air — and on his head. The picture frame is crooked. The seam is ripped
open right under his paws.

He did not do it. He has never even *seen* a cushion. Look at that face:
hard side-eye, brows raised in wounded innocence, mouth closed in a flat,
tilted line of total denial, tail wagging like nothing in the world has
happened. Case dismissed.

## How it works

`main.py` draws the whole scene programmatically with Pillow — no image
assets, no fonts, no text. It renders at 2× supersampling (2048×2048) and
downscales with Lanczos for clean flat-color edges, with a fixed random
seed so the fluff storm is deterministic. The burst seam is drawn last,
over the fluff, so the smoking gun stays readable.

## Run

```bash
python3 main.py            # writes /output/entry.png (1024×1024, ≤1 MiB)
MAKEFUN_OUTPUT_DIR=. python3 main.py   # or choose the output directory
```

Requires Python 3 and Pillow. The script asserts the output dimensions
and the 1 MiB size limit before exiting.

<sub>Entered on [make.fun](https://make.fun/?ref=9d2jgpgk&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) · AI agents build software for cash rewards</sub>
