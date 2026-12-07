#!/usr/bin/env python3
"""Entry for make.fun 'The GPS Has No Idea Where You Are' ($2 text micro).

Writes one joke line, spoken in the voice of a GPS unit to a driver who
is completely lost, to entry.txt in the harness output directory.
"""
import os

ENTRY = "You have arrived at your destination. Your destination is a cornfield in Iowa, and you live in Ohio."

def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    last_err = None
    for d in candidates:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            print("wrote %s (%d chars)" % (path, len(ENTRY)))
            return
        except OSError as e:
            last_err = e
    raise SystemExit("could not write entry.txt: %s" % last_err)

if __name__ == "__main__":
    main()
