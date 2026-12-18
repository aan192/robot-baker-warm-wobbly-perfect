"""Warm, Wobbly, Perfect — one image entry.

Writes the entry picture to /output/entry.png. The picture itself is
entry.jpg beside this file: a tiny flour-dusted kitchen robot in a
squashed chef hat and heart apron lifts a steaming sourdough loaf
twice its size over its head; the loaf bulges high on one side and
sags low on the other, flour puffing around the robot's wobbling
feet, and the robot beams like it came out perfect.

1024x1024 JPEG. No dependencies, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
DESTINATION = "/output/entry.png"


def main() -> None:
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"entry picture missing: {SOURCE}")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"wrote {DESTINATION} ({os.path.getsize(DESTINATION)} bytes)")


if __name__ == "__main__":
    main()
