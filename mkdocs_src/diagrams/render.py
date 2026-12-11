"""Render SVG diagrams (or a built docs page) to PNG with headless Chrome, for
checking them by eye. Uses its own throwaway Chrome profile.

  python3 render.py diagram.svg [width_px]       -> diagram.png at 2x
  python3 render.py --page URL out.png [width_px] -> a screenshot of a page
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE = os.path.join(HERE, "chrome-profile")
CHROME = "/usr/bin/google-chrome"


def chrome_shot(url, out, width, height, scale=2):
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
           "--no-first-run", "--no-default-browser-check", "--disable-extensions",
           "--user-data-dir=" + PROFILE, "--force-device-scale-factor=%s" % scale,
           "--window-size=%d,%d" % (width, height), "--virtual-time-budget=4000",
           "--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE localhost",
           "--screenshot=" + out, url]
    env = dict(os.environ, FONTCONFIG_FILE="/etc/fonts/fonts.conf")
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=120, env=env)
    if not os.path.exists(out):
        sys.exit("chrome failed: %s" % res.stderr[-2000:])
    return out


def render_svg(svg, width=780):
    src = open(svg).read()
    vb = re.search(r'viewBox="([\d.\s-]+)"', src)
    if not vb:
        sys.exit("no viewBox in %s" % svg)
    _, _, w, h = (float(x) for x in vb.group(1).split())
    height = int(round(width * h / w)) + 40
    html = os.path.abspath(os.path.splitext(svg)[0] + ".preview.html")
    with open(html, "w") as fh:
        fh.write('<!doctype html><html><body style="margin:20px;background:#fff">'
                 '<img src="%s" style="width:%dpx;display:block"></body></html>'
                 % (os.path.basename(svg), width))
    out = os.path.abspath(os.path.splitext(svg)[0] + ".png")
    chrome_shot("file://" + html, out, width + 40, height)
    os.remove(html)
    print(out)


if __name__ == "__main__":
    if sys.argv[1] == "--page":
        url, out = sys.argv[2], sys.argv[3]
        width = int(sys.argv[4]) if len(sys.argv) > 4 else 1280
        chrome_shot(url, out, width, int(sys.argv[5]) if len(sys.argv) > 5 else 2400, scale=1)
        print(out)
    else:
        render_svg(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 780)
