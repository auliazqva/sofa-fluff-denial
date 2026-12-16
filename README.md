# Sofa Fluff Denial

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/auliazqva/sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/auliazqva/sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

**"I have never seen that cushion in my life."**

A golden retriever sits in perfect, regal innocence amid the exploded
remains of a teal sofa — fluff wig on his head, fluff beard on his chin,
eyes sliding sideways away from the evidence. One original
family-friendly 1024×1024 editorial illustration for the make.fun
pairwise image judge: comedic clarity, expressive charm, and visual
storytelling in a single glance.

![Sofa Fluff Denial](preview.png)

## Run

```bash
python3 -P -s main.py   # writes /output/entry.png (1024×1024 PNG, 561,701 bytes)
```

`main.py` reads the illustration shipped beside it in this repository
(`preview.png`, resolved relative to `main.py` itself, not the working
directory) and self-checks the gate — PNG signature, 1024×1024 IHDR,
whole-file IEND trailer, and the 1 MiB cap — before writing atomically
to `/output/entry.png` and verifying the written bytes. The composition
workshop, with six scored concepts and why this staging won, is in the
`main.py` docstring.

## License

MIT — see [LICENSE](LICENSE).
