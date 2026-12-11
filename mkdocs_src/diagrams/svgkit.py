"""svgkit: hand-placed SVG diagrams for the Cloud-V docs, in one shared style.

Every coordinate is explicit (no automatic layout), text is measured with
Roboto's real advance widths, and the finished SVG embeds a WOFF2 subset of
Roboto (Apache License 2.0) holding only the glyphs it uses, so the diagram
looks the same in every browser, also inside an <img> tag where page fonts
do not apply.
"""
import base64
import io
from xml.sax.saxutils import escape

from fontTools import subset as ftsubset
from fontTools.ttLib import TTFont

ROBOTO_DIR = "/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/"
ROBOTO = {400: ROBOTO_DIR + "Roboto-Regular.ttf",
          500: ROBOTO_DIR + "Roboto-Medium.ttf",
          700: ROBOTO_DIR + "Roboto-Bold.ttf"}
FAMILY = "CVRoboto"
SANS = "CVRoboto, Roboto, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"
MONO_ADV = 0.61      # advance of one monospace character, in em (Menlo/DejaVu ~0.602)

# One palette for every diagram.
INK = "#1F2937"
MUTED = "#4B5563"
SOFT = "#6B7280"
LINE = "#64748B"
FRAME = "#E5E7EB"
INDIGO = "#3F51B5"
GREEN = "#2E7D32"
RED = "#C62828"
AMBER = "#B26A00"

KINDS = {
    # name: (fill, stroke, title colour)
    "you":      ("#EEF0FB", "#5C6BC0", "#283593"),   # you and your computer (the docs' indigo)
    "platform": ("#F8FAFC", "#94A3B8", "#334155"),   # GitHub, GitLab, mail, the internet
    "cloudv":   ("#E7F4FB", "#2B8FCB", "#0D4F7A"),   # Cloud-V's website and service
    "board":    ("#F3F8EC", "#7CA84A", "#3A6413"),   # a RISC-V board
    "env":      ("#FFFFFF", "#43A047", "#1B5E20"),   # your container on a board
    "other":    ("#F7F7F8", "#B8C2CC", "#6B7280"),   # other people's containers
    "blocked":  ("#FDEDED", "#D9534F", "#A61B1B"),   # what is blocked
    "note":     ("#FFF8E5", "#E0A526", "#5B4300"),   # a callout
    "plain":    ("#FFFFFF", "#CBD5E1", INK),
    "chip":     ("#F1F5F9", "#E2E8F0", INK),         # a code chip
}


class _Font:
    def __init__(self, path):
        f = TTFont(path)
        self.cmap = f.getBestCmap()
        self.adv = f["hmtx"].metrics
        self.upm = f["head"].unitsPerEm

    def width(self, s, size):
        total = 0
        for ch in s:
            g = self.cmap.get(ord(ch))
            if g is None:
                raise ValueError("Roboto has no glyph for %r (in %r)" % (ch, s))
            total += self.adv[g][0]
        return total * size / self.upm


_FONTS = {}


def font(weight):
    if weight not in _FONTS:
        _FONTS[weight] = _Font(ROBOTO[weight])
    return _FONTS[weight]


def text_width(s, size, weight=400, mono=False):
    if mono:
        return len(s) * MONO_ADV * size
    return font(weight).width(s, size)


def wrap(s, size, max_w, weight=400):
    """Greedy word wrap with real Roboto widths."""
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        t = (cur + " " + w) if cur else w
        if not cur or text_width(t, size, weight) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _woff2(weight, chars):
    opts = ftsubset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk"]
    opts.name_IDs = ["*"]          # keep the copyright and licence records
    opts.name_languages = ["*"]
    opts.notdef_outline = True
    opts.hinting = False
    f = TTFont(ROBOTO[weight], recalcTimestamp=False)   # same input, same bytes: no save time in the font
    sub = ftsubset.Subsetter(opts)
    sub.populate(text="".join(sorted(chars)))
    sub.subset(f)
    f.flavor = "woff2"
    buf = io.BytesIO()
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


class Diagram:
    def __init__(self, width, height, title, desc):
        self.w, self.h = width, height
        self.title, self.desc = title, desc
        self.parts = []
        self.defs = []
        self.used = {400: set(), 500: set(), 700: set()}
        self.markers = {}

    # -- low level ------------------------------------------------------------
    def raw(self, s):
        self.parts.append(s)

    def comment(self, s):
        self.parts.append("<!-- %s -->" % s.replace("--", "-"))

    def _use(self, s, weight):
        font(weight).width(s, 10)     # raises if a glyph is missing
        self.used[weight].update(s)

    # -- text -----------------------------------------------------------------
    def text(self, x, y, s, size=13, weight=400, anchor="start", fill=INK, mono=False,
             italic=False, extra="", max_w=None):
        if not mono:
            self._use(s, weight)
        if max_w is not None and text_width(s, size, weight, mono) > max_w:
            raise ValueError("text too wide (%.0f > %.0f): %r" % (text_width(s, size, weight, mono), max_w, s))
        attrs = ['x="%g"' % x, 'y="%g"' % y, 'font-size="%g"' % size]
        if mono:
            attrs.append('font-family="%s"' % MONO.replace('"', "'"))
        if weight != 400:
            attrs.append('font-weight="%d"' % weight)
        if anchor != "start":
            attrs.append('text-anchor="%s"' % anchor)
        if fill != INK:
            attrs.append('fill="%s"' % fill)
        if italic:
            attrs.append('font-style="italic"')
        if extra:
            attrs.append(extra)
        self.parts.append("<text %s>%s</text>" % (" ".join(attrs), escape(s)))
        return text_width(s, size, weight, mono)

    def para(self, x, y, s, size=13, max_w=200, gap=None, weight=400, anchor="start", fill=INK):
        """Wrapped text; returns the baseline y of the line after the last one."""
        gap = gap or round(size * 1.38, 1)
        lines = wrap(s, size, max_w, weight)
        for i, line in enumerate(lines):
            self.text(x, y + i * gap, line, size, weight, anchor, fill)
        return y + len(lines) * gap

    def rich(self, x, y, segs, size=13, anchor="start", chip_pad=3):
        """One line of mixed text. segs: [(text, style[, fill])], style in
        r (regular), m (medium), b (bold), c (code, monospace on a chip)."""
        widths = []
        for seg in segs:
            t, st = seg[0], seg[1]
            if st == "c":
                widths.append(text_width(t, size * 0.93, mono=True) + 2 * chip_pad)
            else:
                widths.append(text_width(t, size, {"r": 400, "m": 500, "b": 700}[st]))
        total = sum(widths)
        cx = x - total / 2 if anchor == "middle" else (x - total if anchor == "end" else x)
        for seg, w in zip(segs, widths):
            t, st = seg[0], seg[1]
            fill = seg[2] if len(seg) > 2 else INK
            if st == "c":
                self.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="3" fill="%s"/>'
                                  % (cx, y - size * 0.98, w, size * 1.36, KINDS["chip"][0]))
                self.text(cx + chip_pad, y, t, size * 0.93, mono=True, fill=fill)
            else:
                self.text(cx, y, t, size, {"r": 400, "m": 500, "b": 700}[st], fill=fill,
                          extra='xml:space="preserve"' if t != t.strip() else "")
            cx += w
        return total

    def code(self, x, y, s, size=12.5, anchor="start", pad=6, fill=INK, bg=None, border=None):
        """A command on its own chip; (x, y) is the text baseline."""
        w = text_width(s, size, mono=True) + 2 * pad
        h = size * 1.75
        left = x - w / 2 if anchor == "middle" else x
        self.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="4" fill="%s" stroke="%s"/>'
                          % (left, y - size * 1.2, w, h, bg or KINDS["chip"][0], border or KINDS["chip"][1]))
        self.text(left + pad, y, s, size, mono=True, fill=fill)
        return w

    # -- shapes ---------------------------------------------------------------
    def rect(self, x, y, w, h, kind="plain", rx=10, dashed=False, sw=1.4, fill=None, stroke=None,
             dash="5 4", extra=""):
        f, s, _ = KINDS[kind]
        ex = (' stroke-dasharray="%s"' % dash if dashed else "") + (" " + extra if extra else "")
        self.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>'
                          % (x, y, w, h, rx, fill or f, stroke or s, sw, ex))

    def title_color(self, kind):
        return KINDS[kind][2]

    def line(self, x1, y1, x2, y2, color=LINE, sw=1.4, dash=None):
        d = ' stroke-dasharray="%s"' % dash if dash else ""
        self.parts.append('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"%s/>'
                          % (x1, y1, x2, y2, color, sw, d))

    def _marker(self, color):
        mid = "ah-" + color.lstrip("#")
        if mid not in self.markers:
            self.markers[mid] = ('<marker id="%s" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="8" '
                                 'markerHeight="8" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
                                 '<path d="M0 0.6L10 5L0 9.4z" fill="%s"/></marker>' % (mid, color))
        return mid

    def path(self, d, color=LINE, sw=1.6, end=True, start=False, dash=None, fill="none", cap="round"):
        mid = self._marker(color)
        a = (' marker-end="url(#%s)"' % mid if end else "") + (' marker-start="url(#%s)"' % mid if start else "")
        da = ' stroke-dasharray="%s"' % dash if dash else ""
        self.parts.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%g" stroke-linecap="%s" '
                          'stroke-linejoin="round"%s%s/>' % (d, fill, color, sw, cap, da, a))

    def arrow(self, x1, y1, x2, y2, **kw):
        self.path("M%g %gL%g %g" % (x1, y1, x2, y2), **kw)

    def badge(self, x, y, n, color=INDIGO, r=10):
        self.parts.append('<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (x, y, r, color))
        self.text(x, y + 4.3, str(n), 12, 700, "middle", "#FFFFFF")

    def bg(self, x, y, w, h, rx=4, fill="#FFFFFF"):
        self.parts.append('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"/>' % (x, y, w, h, rx, fill))

    def define(self, s):
        self.defs.append(s)

    # -- icons (24 x 24 grid, stroked) -----------------------------------------
    def icon(self, name, x, y, size=18, color=LINE, sw=1.7, fill="none"):
        s = size / 24.0
        self.parts.append('<g transform="translate(%g %g) scale(%g)" fill="%s" stroke="%s" stroke-width="%g" '
                          'stroke-linecap="round" stroke-linejoin="round">%s</g>'
                          % (x, y, s, fill, color, sw / s, ICONS[name]))

    # -- output -----------------------------------------------------------------
    def svg(self):
        faces = []
        for weight in (400, 500, 700):
            if self.used[weight]:
                faces.append("@font-face{font-family:%s;font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"
                             % (FAMILY, weight, _woff2(weight, self.used[weight] | set(" "))))
        out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
               'role="img" aria-labelledby="t d" font-family="%s" fill="%s">'
               % (self.w, self.h, self.w, self.h, SANS.replace('"', "'"), INK),
               "<title id=\"t\">%s</title>" % escape(self.title),
               "<desc id=\"d\">%s</desc>" % escape(self.desc),
               "<!-- Generated by mkdocs_src/diagrams/build.py: change labels there and rebuild;\n"
               "     edits made here are overwritten. The style block embeds a subset of\n"
               "     Roboto (Copyright Google LLC, Apache License 2.0) holding only the characters used here;\n"
               "     a character it lacks is drawn with the next font in the font-family list. -->",
               "<style>%s</style>" % "".join(faces),
               "<defs>"]
        out += sorted(self.markers.values())
        out += self.defs
        out.append("</defs>")
        out.append('<rect x="0.5" y="0.5" width="%g" height="%g" rx="12" fill="#FFFFFF" stroke="%s"/>'
                   % (self.w - 1, self.h - 1, FRAME))
        out += self.parts
        out.append("</svg>")
        return "\n".join(out) + "\n"

    def save(self, path):
        data = self.svg()
        with open(path, "w") as fh:
            fh.write(data)
        return len(data)


ICONS = {
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="M3.5 7l8.5 6 8.5-6"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c0-4 3.4-6.5 7.5-6.5s7.5 2.5 7.5 6.5"/>',
    "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 6V3M12 6V3M15 6V3M9 21v-3M12 21v-3M15 21v-3M6 9H3M6 12H3M6 15H3M21 9h-3M21 12h-3M21 15h-3"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    "cloud": '<path d="M7 18.5h10.5a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.6 9.2 4.7 4.7 0 0 0 7 18.5z"/>',
    "loop": '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v4.5h-4.5"/>',
    "box": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "cross": '<path d="M6 6l12 12M18 6L6 18"/>',
    "terminal": '<rect x="3" y="4.5" width="18" height="15" rx="2"/><path d="M7 9.5l3 2.5-3 2.5M12.5 15H17"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
    "trash": '<path d="M4 7h16M9 7V4.5h6V7M6.5 7l1 13h9l1-13"/>',
    "key": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M21 12v2"/>',
    "page": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
    "github": '<path d="M9 19c-4.3 1.4-4.3-2.5-6-3m12 5v-3.5c0-1 .1-1.4-.5-2 2.8-.3 5.5-1.4 5.5-6a4.6 4.6 0 0 0-1.3-3.2 4.2 4.2 0 0 0-.1-3.2s-1.1-.3-3.5 1.3a12.3 12.3 0 0 0-6.2 0C6.5 2.8 5.4 3.1 5.4 3.1a4.2 4.2 0 0 0-.1 3.2A4.6 4.6 0 0 0 4 9.5c0 4.6 2.7 5.7 5.5 6-.6.6-.6 1.2-.5 2V21"/>',
    "gitlab": '<path d="M12 21l-9-6.5 2.6-9.5L8.2 11h7.6L18.4 5 21 14.5z"/>',
    "flask": '<path d="M9 3h6M10 3v6L4.5 18.5A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.5-2.5L14 9V3"/><path d="M7 15h10"/>',
}


def new(width, height, title, desc):
    return Diagram(width, height, title, desc)
