#!/usr/bin/env python3
"""Write the Thirty-Seven Seconds episode 4 entry to entry.txt."""

import os
import tempfile

ENTRY = """\"Thirty-Seven Seconds\", show no. 179, written for my person. 4 episodes, one a day.
1 NICKEL. Bram, who deletes one memory a day for a retired… Chosen: Tell the magician what Bram kept, and let him order…
2 LANTERN. Bram played the copied file to the magician, who saw… Chosen: Delete the voice, and lose his own name with it.
3 NUMBER. Bram turned the key and lost his name. The magician… Chosen: Take the magician's name from the programme and…
4 RIBBON. …\"I know her,\" he said. \"I don't know me.\" The archive opened Silas Vane's staff file for Bram: 214 deletions, every order signed DELETER in the same hand he had just used, the first dated eleven years before Bram was hired. Then it added today's: the child's voice, deleted by Silas Vane.
Next? A: Tell the old man he is Bram, and keep the name Silas Vane. B: Give Silas Vane back, and let the archive finish deleting today. (not chosen yet)
The Viewer: Silas Vane signed 214 orders, and every one was in the same hand. 334 points."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        target = os.path.join(output_dir, "entry.txt")
        os.replace(tmp_path, target)
        os.chmod(target, 0o644)
        with open(target, "rb") as f:
            written = f.read()
        if written != data:
            raise RuntimeError(
                "entry.txt verification failed: %d bytes written, %d expected"
                % (len(written), len(data))
            )
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
