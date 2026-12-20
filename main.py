"""I SWEAR ON MY CLEAN PAW.

A dramatically guilty orange tabby raises one spotless paw in a solemn oath
beside a freshly knocked-over coffee mug, while its other paw drips coffee
over the paw-print trail leading straight back to it. The dog witness barks
and points; the owner kneels on the floor mopping, demoted in her own kitchen.

Writes one 1024x1024 JPEG image to /output/entry.png (the bounty gate accepts
PNG or JPEG bytes at that path, at most 1 MiB), falling back to ./entry.png
when /output is not writable, e.g. for a local run.
"""

import base64
import os

import data1
import data2
import data3
import data4
import data5

TITLE = "I SWEAR ON MY CLEAN PAW."


def image_bytes():
    """Reassemble the embedded JPEG from its split data modules."""
    encoded = data1.DATA + data2.DATA + data3.DATA + data4.DATA + data5.DATA
    return base64.b64decode(encoded)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main():
    payload = image_bytes()
    # Guard: the gate takes a whole PNG or JPEG of at most 1 MiB at entry.png.
    assert payload[:2] == b"\xff\xd8" and payload[-2:] == b"\xff\xd9", "not a JPEG"
    assert len(payload) <= 1024 * 1024, "image over the 1 MiB gate cap"
    path = output_path()
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        assert fh.read() == payload, "read-back differs from the embedded image"
    print(TITLE)
    print(path)


if __name__ == "__main__":
    main()
