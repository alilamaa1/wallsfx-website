"""Builds demo/index.html: a single self-contained preview of the redesigned home page."""
import re, pathlib
here = pathlib.Path(__file__).parent
src = (here / "_src.html").read_text()
d = re.search(r' d="([^"]+)"', (here.parent / "assets/img/map-dots.svg").read_text()).group(1)
out = src.replace("MAPPATH", d).replace("SITE/", "https://alilamaa1.github.io/wallsfx-website/")
(here / "index.html").write_text(out)
print(len(out), "bytes")
