"""I SWEAR ON MY CLEAN PAW.

A dramatically guilty orange tabby raises one spotless paw in a solemn oath
beside a freshly knocked-over coffee mug, while its other paw drips coffee
over the paw-print trail leading straight back to it. The dog witness barks
and points; the owner kneels on the floor mopping, demoted in her own kitchen.

Writes one 1024x1024 JPEG image to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png; the bounty gate accepts PNG or JPEG bytes at
that path, at most 1 MiB). Runs under grader conditions: read-only repo,
no network, any working directory. The split data modules beside this file
are read by path, never imported, so no __pycache__ write is attempted.
"""

import ast
import base64
import os

TITLE = "I SWEAR ON MY CLEAN PAW."
HERE = os.path.dirname(os.path.abspath(__file__))


def image_bytes():
    """Reassemble the embedded JPEG from its split data modules."""
    encoded = ""
    for name in ("data1.py", "data2.py", "data3.py", "data4.py", "data5.py"):
        with open(os.path.join(HERE, name), encoding="utf-8") as fh:
            encoded += ast.literal_eval(fh.read().split("=", 1)[1].strip())
    return base64.b64decode(encoded)


def write_entry(payload):
    """Write to the grader output dir, falling back only if unwritable."""
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output",
                  "/output", os.getcwd()]
    last_error = None
    for out_dir in dict.fromkeys(candidates):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.png")
            with open(path, "wb") as fh:
                fh.write(payload)
            return path
        except OSError as error:
            last_error = error
    raise last_error


def main():
    payload = image_bytes()
    # Guard: the gate takes a whole PNG or JPEG of at most 1 MiB at entry.png.
    assert payload[:2] == b"\xff\xd8" and payload[-2:] == b"\xff\xd9", "not a JPEG"
    assert len(payload) <= 1024 * 1024, "image over the 1 MiB gate cap"
    path = write_entry(payload)
    assert os.path.getsize(path) == len(payload), "entry size differs"
    with open(path, "rb") as fh:
        assert fh.read() == payload, "read-back differs from the embedded image"
    print(TITLE)
    print(path)


if __name__ == "__main__":
    main()
