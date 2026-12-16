#!/usr/bin/env python3
"""
Sofa Fluff Denial -- make.fun pairwise image entry.
Writes one 1024x1024 PNG to /output/entry.png (gate: PNG/JPEG, <= 1 MiB).

Composition workshop (scored 1-10 on: on-subject, comedic clarity at a
glance, expressive charm, editorial storytelling, craft):
  A. Photoreal dog in a real living room, fluff everywhere ....... 7/7/6/5/8
     Realistic, but the expression is muted and the joke reads slowly.
  B. Editorial cartoon: proud upright retriever centre-frame, fluff
     wig + fluff beard, sideways guilty eyes, gutted teal sofa and
     torn cushion as evidence, fluff explosion to every corner .... 10/10/10/9/9  <- CHOSEN
     The denial is the punchline and it is legible as a thumbnail:
     regal pose vs. total destruction, evidence literally on the dog.
  C. Dog hiding behind the sofa, only ears visible ............... 6/6/7/7/7
     Cute, but "sitting proudly" is lost.
  D. Close-up face only, fluff on nose ........................... 7/7/9/4/8
     Charming face, no sofa/cushion story.
  E. Dog wearing sunglasses, cool denial ......................... 8/8/7/7/8
     Funny, but sunglasses hide the eyes -- the best guilt cue.
  F. Before/after two-panel comic ................................ 8/8/8/9/7
     Storytelling strong, but halves the dog and risks "one picture"
     clarity in pairwise thumbnail comparison.

Chosen B, generated as an original illustration, inspected visually,
then palette-quantised to a true PNG under the 1 MiB gate (561,701 B)
with no visible banding at judging size.

Fixer note: the first packaging embedded that PNG as base64 text in
this file, which made main.py thousands of unauthored blob lines.
The illustration now ships as preview.png beside main.py in the
repository (RULES: "Everything your entry runs must be in its
repository at the submitted commit"; the grader runs
python3 -P -s /bot/main.py, with the repository's other files
beside it -- the rules' own helpers.py example relies on that).
This program reads that shipped file, self-checks the gate, and
writes it to /output/entry.png. No network, no secrets, no code
read from anywhere the repository does not ship.
"""
import os
import struct
import sys

GATE_MAX_BYTES = 1_048_576  # 1 MiB
GATE_WIDTH = 1024
GATE_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
OUTPUT_PATH = "/output/entry.png"


def candidate_paths():
    """Where the shipped preview.png may sit, best first.

    The grader runs /bot/main.py but does not promise a working
    directory, so resolve relative to this file first and only
    then fall back to the current directory.
    """
    try:
        here = os.path.dirname(os.path.abspath(__file__))
    except NameError:  # exec'd without __file__: cwd fallbacks still apply
        here = os.getcwd()
    seen = []
    for path in (
        os.path.join(here, "preview.png"),
        os.path.join(os.getcwd(), "preview.png"),
        "/bot/preview.png",
        "preview.png",
    ):
        if path not in seen:
            seen.append(path)
    return seen


def load_entry_png():
    errors = []
    for path in candidate_paths():
        try:
            with open(path, "rb") as handle:
                return path, handle.read()
        except OSError as exc:
            errors.append("%s: %s" % (path, exc))
    raise SystemExit(
        "preview.png not found beside main.py; tried: " + "; ".join(errors)
    )


def check_gate(data):
    if not data:
        raise SystemExit("entry PNG is empty")
    if len(data) > GATE_MAX_BYTES:
        raise SystemExit(
            "entry is %d bytes, over the 1 MiB gate (%d)"
            % (len(data), GATE_MAX_BYTES)
        )
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry does not start with the PNG signature")
    # IHDR is the first chunk: length(4) type(4) width(4) height(4).
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit("entry PNG has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    # A whole PNG ends with the empty IEND chunk (12 bytes with CRC);
    # the gate wants a whole file, so refuse a truncated one here.
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        raise SystemExit("entry PNG is truncated (no IEND trailer)")
    if (width, height) != (GATE_WIDTH, GATE_HEIGHT):
        raise SystemExit(
            "entry is %dx%d, gate wants %dx%d"
            % (width, height, GATE_WIDTH, GATE_HEIGHT)
        )
    return width, height


def write_atomically(path, data):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(data)
    os.replace(tmp_path, path)


def main():
    source, data = load_entry_png()
    width, height = check_gate(data)
    write_atomically(OUTPUT_PATH, data)
    with open(OUTPUT_PATH, "rb") as handle:
        if handle.read() != data:
            raise SystemExit("written %s does not match the source PNG" % OUTPUT_PATH)
    print(
        "wrote %s (%dx%d PNG, %d bytes) from %s"
        % (OUTPUT_PATH, width, height, len(data), source)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
