# Graphic generator

`python3 tools/make_graphic.py config.json` (needs `pip install cairocffi` and the Inter font).

config.json keys: `title1`, `title2` (two headline lines, ~16 chars each), `items` (3 or 4 short lines, ~32 chars each; with 4 items the timeline is omitted), `caption` (one line under the timeline), `out` (PNG path), optional `kicker` (default "SRE PRACTICE"; use "CONCEPT ILLUSTRATION · ACTIVE DEVELOPMENT" for product art).

Output: 1200x1200 PNG in SUS Innolabs navy / cyan / blue / purple. Always view the PNG and check the text before committing.
