"""Copy the bundled news collage to the output directory.

The image next to this script is a four-panel editorial collage of the
day's verified world news for Friday 4 December 2026: a tanker blast in
the Strait of Hormuz, a strike on a Kyiv shopping centre with 4 killed,
flooding worsening the crisis in Gaza, and an El Nino event described as
the strongest on record. This program simply places that finished image
where the entry runner expects it, changing nothing about it.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    size = os.path.getsize(target)
    if size != os.path.getsize(source):
        source_size = os.path.getsize(source)
        print(
            "Error: copied file size mismatch — target {} is {} bytes, "
            "but source {} is {} bytes; copy may be incomplete".format(
                target, size, source, source_size
            ),
            file=sys.stderr,
        )
        return 1
    print("Wrote {} ({} bytes, source {} bytes)".format(target, size, os.path.getsize(source)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
