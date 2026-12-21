"""Only Over the Laundry: rain starts the second the washing goes out.

The finished wordless picture (entry.png, 1024x1024) ships beside this
script. Running it copies that picture, byte for byte, into the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, default /output),
creating the directory first when it does not exist yet.
"""

import os
import shutil
from pathlib import Path


def deliver_picture() -> Path:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.png"
    shutil.copyfile(source, destination)
    # The harness reads the file as a different user, so make the copy
    # world-readable rather than inheriting this process's umask.
    os.chmod(destination, 0o644)
    return destination


if __name__ == "__main__":
    deliver_picture()
