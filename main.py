"""A prompt that travels between subjects.

The reusable part is the camera setup: eye level, window light,
shallow depth. The part that keeps every picture honest is one
small object nobody would stage -- a house key left soaking in
rainwater, as if someone came home wet and forgot it there.
"""

import os

CAMERA = "[subject], eye-level photograph, window light from the left"
DEPTH = "shallow depth"
DETAIL = "a house key resting in a saucer of rainwater at the edge"
FORCED_DETAIL = "A house key resting in a saucer of rainwater"


def compose():
    prompt = ", ".join([CAMERA, DEPTH, DETAIL])
    banned = ("stunning", "beautiful", "realistic", "8k")
    assert len(prompt) <= 140, len(prompt)
    assert not any(word in prompt.lower() for word in banned)
    assert "house key" in prompt and "house key" in FORCED_DETAIL
    return prompt, FORCED_DETAIL


def main():
    prompt, detail = compose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(prompt + "\n" + detail + "\n")
    print(f"image prompt written: {len(prompt)} chars, detail named")


if __name__ == "__main__":
    main()
