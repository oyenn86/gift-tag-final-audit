#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree.

Writes one short fictional gift tag (88 characters, inside the 1-120
character gate) to /output/entry.txt. Standard library only, no network.
The joke: a familiar pair of socks becomes the verdict of Santa's audit
of a dad who was only mostly good this year.
"""

import os

TEXT = (
    "To: Dad. From: Santa. You were mostly good this year. "
    "The socks reflect the final audit."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 120
    data = TEXT.encode("utf-8")
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
        except OSError:
            continue
        print(f"wrote {path} ({len(data)} bytes)")
        return
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
