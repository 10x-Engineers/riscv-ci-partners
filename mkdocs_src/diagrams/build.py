"""Build the Cloud-V docs diagrams into ../docs/doc_images/.

  python3 build.py [--png] [name ...]

With --png, also writes PNG previews (2x, through headless Chrome) to preview/.
See README.md."""
import os
import shutil
import subprocess
import sys

import svgkit as K
from svgkit import INK, MUTED, SOFT, LINE, INDIGO

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "docs", "doc_images"))
PREVIEW = os.path.join(HERE, "preview")

HATCH = ('<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         '<rect width="7" height="7" fill="#EEF1F3"/><rect width="2.4" height="7" fill="#CFD8DC"/></pattern>')
HALO = 'paint-order="stroke" stroke="#EEF1F3" stroke-width="3" stroke-linejoin="round"'


# ---------------------------------------------------------------------------
# GitHub Actions: what happens after you push
# ---------------------------------------------------------------------------
def github():
    W = 720
    notes = [
        "The first job for a board type waits a few minutes while a runner is prepared, longer when Cloud-V "
        "is busy.",
        "Your repository has one runner per board type, so Job 2 waits in GitHub's queue.",
        "After every job its runner is removed and a fresh one is prepared, so the next job waits for it too.",
        "Another board type gets its own runner, prepared right after the first one. Its jobs run at the same time.",
        "After your last job a fresh runner stays ready, so a later push starts at once. After a long pause, "
        "one is prepared again.",
    ]
    NOTE_X, NOTE_W, NOTE_GAP = 46, 720 - 46 - 18, 17.25
    n_lines = [len(K.wrap(s, 12.5, NOTE_W)) for s in notes]
    NOTE_Y0 = 312
    H = int(NOTE_Y0 + sum(n * NOTE_GAP + 3.5 for n in n_lines) - NOTE_GAP - 3.5 + 18)
    d = K.new(W, H, "GitHub Actions runners on Cloud-V: what happens after you push",
              "A timeline. One push queues Jobs 1 and 2 for visionfive2 and Job A for banana-pi-f3. The first "
              "job for each board type waits while a runner is prepared on a board; runners are prepared one "
              "after another, usually in a few minutes, longer when Cloud-V is busy. Job 2 waits in "
              "GitHub's queue while Job 1 runs. After every job its runner is removed and a fresh one is "
              "prepared, so Job 2 waits for that too. Job A runs at the same time, on its own runner. After the "
              "last job a fresh runner stays ready, so Job 3 from a later push starts at once; after a long "
              "pause, a runner is prepared again.")
    d.define(HATCH)
    VF, VF_TEXT = "#5C6BC0", "#283593"

    # header and legend
    d.text(20, 32, "What happens after you push", 15, 500)
    d.text(20, 52, "Example: one push queues Jobs 1 and 2 for visionfive2 and Job A for banana-pi-f3.",
           12.5, fill=MUTED)
    legend_w = sum(28 + K.text_width(t, 12) for t in ("preparing a runner", "job runs", "ready")) + 2 * 16
    lx = 700 - legend_w
    d.rect(lx, 22, 22, 13, rx=3, fill="url(#hatch)", stroke="#90A4AE", sw=1)
    d.text(lx + 28, 33, "preparing a runner", 12, fill=MUTED)
    lx += 28 + K.text_width("preparing a runner", 12) + 16
    d.rect(lx, 22, 22, 13, rx=3, fill=VF, stroke=VF)
    d.text(lx + 28, 33, "job runs", 12, fill=MUTED)
    lx += 28 + K.text_width("job runs", 12) + 16
    d.rect(lx, 22, 22, 13, rx=3, fill="#FFFFFF", stroke=VF, dashed=True, dash="3 2.5")
    d.text(lx + 28, 33, "ready", 12, fill=MUTED)

    # time markers (behind the lanes)
    for x, label in ((168, "You push"), (645, "Later push")):
        d.line(x, 84, x, 262, color="#94A3B8", sw=1.3, dash="4 3")
        d.text(x, 78, label, 12.5, 500, "middle", fill="#334155")

    # lane labels
    d.code(20, 134, "visionfive2", 12.5)
    d.text(20, 155, "Jobs 1, 2 and 3", 12, fill=SOFT)
    d.code(20, 216, "banana-pi-f3", 12.5)
    d.text(20, 237, "Job A", 12, fill=SOFT)

    P = 66   # every preparation takes about as long; they run one after another, never two at once

    def prep(x, y, h=38):
        d.rect(x, y, P, h, rx=6, fill="url(#hatch)", stroke="#90A4AE", sw=1)
        d.text(x + P / 2, y + 23.5, "Preparing", 12, 400, "middle", extra=HALO, max_w=P - 6)

    def job(x, y, w, name, h=38):
        d.rect(x, y, w, h, rx=6, fill=VF, stroke=VF)
        d.text(x + w / 2, y + 24, name, 13, 500, "middle", "#FFFFFF")

    def ready(x, y, w, label, h=38):
        d.rect(x, y, w, h, rx=6, fill="#FFFFFF", stroke=VF, sw=1.4, dashed=True, dash="4 3")
        d.text(x + w / 2, y + 23.5, label, 12, 400, "middle", VF_TEXT, max_w=w - 8)

    # lane 1: visionfive2
    y1 = 118
    J2 = 400
    q = "Job 2 waits in GitHub's queue"
    d.rect(172, 92, J2 - 8 - 172, 20, rx=5, fill="#FFFFFF", stroke="#94A3B8", sw=1.1, dashed=True, dash="3 3")
    d.text(182, 106, q, 12, fill=MUTED, max_w=J2 - 8 - 172 - 16)
    d.path("M%g 102H%gQ%g 102 %g 109V116" % (J2 - 8, J2 + 6, J2 + 13, J2 + 13), color="#94A3B8", sw=1.3)
    prep(172, y1)
    job(240, y1, 90, "Job 1")
    prep(332, y1)
    job(J2, y1, 80, "Job 2")
    prep(482, y1)
    ready(550, y1, 90, "Ready")
    job(650, y1, 50, "Job 3")

    # lane 2: banana-pi-f3, prepared right after lane 1's first runner
    y2 = 200
    prep(240, y2)
    job(308, y2, 100, "Job A")
    prep(410, y2)
    ready(478, y2, 222, "Ready for your next job")

    # numbered badges
    for x, y, n in ((172, 118, 1), (172, 92, 2), (365, 167, 3), (240, 200, 4), (675, 167, 5)):
        d.badge(x, y, n, r=9)

    # time axis
    d.arrow(160, 270, 704, 270, color="#94A3B8", sw=1.4)
    d.text(700, 288, "time", 12, fill=SOFT, anchor="end")

    y = NOTE_Y0
    for i, s in enumerate(notes, 1):
        d.badge(29, y - 4.5, i, r=9)
        y = d.para(NOTE_X, y, s, 12.5, max_w=NOTE_W, gap=NOTE_GAP) + 3.5
    return d


# ---------------------------------------------------------------------------
# GitLab CI: setting up and running a Cloud-V runner
# ---------------------------------------------------------------------------
def gitlab():
    W = 720
    NOTE_LOCK = ["Every connection between the board and your GitLab starts at the board; your GitLab never "
                 "connects to us.",
                 "A self-hosted GitLab needs HTTPS from the internet, at the root of its host name, and a "
                 "publicly trusted certificate."]
    NOTE_DAYS = ("After 30 days the runner is removed from the board. To carry on, create a new runner and "
                 "register it again.")
    n_lock = sum(len(K.wrap(t, 12.5, 650)) for t in NOTE_LOCK)
    n_days = len(K.wrap(NOTE_DAYS, 12.5, 650))
    H = int(440 + n_lock * 17.25 + 10 + (n_days - 1) * 17.25 + 18)
    d = K.new(W, H, "How a Cloud-V GitLab runner is set up and how it works",
              "1: In your GitLab project you create a project runner and copy its token. 2: On Cloud-V's page "
              "cloud-v.co/gitlab-riscv-runner you enter the project URL, the token and a board type; after you "
              "submit, the page shows progress. 3: Cloud-V sets up the runner on a RISC-V board of that type. "
              "4: The runner registers with your GitLab. 5: It keeps asking your GitLab for jobs and sends back "
              "logs and results; every job runs in a fresh Docker container. Every connection between the board "
              "and your GitLab starts at the board, over HTTPS, and your GitLab never connects to Cloud-V. A "
              "self-hosted GitLab must accept HTTPS from the internet, at the root of its host name, with a "
              "publicly trusted certificate. After 30 days the runner is removed from the board; to carry on, "
              "create a new runner and register it again.")
    G = K.KINDS
    d.text(20, 32, "How a Cloud-V GitLab runner works", 15, 500)
    d.text(20, 52, "You create the runner in your own GitLab. Cloud-V runs it on a RISC-V board.", 12.5, fill=MUTED)

    LX, LW = 20, 220          # left column
    RX, RW = 450, 250         # right column
    BADGE = 9

    # Your GitLab (top left)
    d.rect(LX, 76, LW, 140, "platform")
    d.text(LX + 16, 101, "Your GitLab", 14.5, 500, fill=d.title_color("platform"))
    d.text(LX + 16, 121, "gitlab.com or your own server", 12.5, fill=MUTED)
    d.text(LX + 16, 147, "Settings > CI/CD > Runners", 12, fill=SOFT)
    d.rect(LX + 16, 157, LW - 32, 40, fill="#FFFFFF", stroke="#CBD5E1", rx=7, sw=1.1)
    d.raw('<circle cx="%g" cy="177" r="5" fill="#2E7D32"/>' % (LX + 32))
    d.text(LX + 44, 181.5, "your runner", 13, 500)
    d.text(LX + LW - 28, 181.5, "online", 12, fill="#2E7D32", anchor="end")

    # The board (top right)
    d.rect(RX, 76, RW, 196, "board")
    d.icon("chip", RX + 14, 86, 20, color=d.title_color("board"), sw=1.6)
    d.text(RX + 40, 101, "RISC-V board at Cloud-V", 14.5, 500, fill=d.title_color("board"))
    d.text(RX + 16, 121, "of the board type you chose", 12.5, fill=MUTED)
    d.rect(RX + 16, 134, RW - 32, 48, fill="#FFFFFF", stroke=G["board"][1], rx=8, sw=1.3)
    d.text(RX + 30, 154, "Your runner", 13.5, 500)
    d.text(RX + 30, 172, "(GitLab Runner) asks for jobs", 12, fill=MUTED)
    for off in (8, 4):
        d.rect(RX + 16 + off, 210 - off, RW - 32 - 8, 48, fill="#FFFFFF", stroke="#A5C882", rx=7, sw=1.1)
    d.rect(RX + 16, 210, RW - 32 - 8, 48, fill="#FFFFFF", stroke=G["board"][1], rx=7, sw=1.3)
    d.arrow(RX + 70, 182, RX + 70, 200, sw=1.4)
    d.icon("box", RX + 28, 222, 22, color=d.title_color("board"), sw=1.5)
    d.text(RX + 60, 229, "A fresh Docker container", 13, 500)
    d.text(RX + 60, 247, "for every job", 12.5, fill=MUTED)

    # You (bottom left)
    d.rect(LX, 330, LW, 80, "you")
    d.icon("user", LX + 16, 348, 22, color=d.title_color("you"), sw=1.6)
    d.text(LX + 46, 365, "You", 14.5, 500, fill=d.title_color("you"))
    d.text(LX + 46, 384, "in a web browser", 12.5, fill=MUTED)

    # Cloud-V: the registration form, then the setup (bottom right)
    d.rect(RX, 330, RW, 80, "cloudv")
    d.text(RX + 16, 354, "Cloud-V", 14.5, 500, fill=d.title_color("cloudv"))
    d.code(RX + 16, 378, "cloud-v.co/gitlab-riscv-runner", 11.5)
    d.text(RX + 16, 400, "shows progress after you submit", 12, fill=MUTED, max_w=RW - 28)

    # 1: You -> Your GitLab
    d.arrow(LX + 48, 330, LX + 48, 218)
    d.badge(LX + 70, 262, 1, r=BADGE)
    d.para(LX + 84, 266.5, "Create a project runner and copy its token", 12.5, max_w=128)

    # 2: You -> registration page
    d.arrow(LX + LW, 378, RX - 2, 378)
    d.badge(262, 345, 2, r=BADGE)
    d.para(276, 349.5, "Project URL, token and board type", 12.5, max_w=160)

    # 3: Cloud-V -> board
    d.arrow(RX + 70, 330, RX + 70, 274)
    d.badge(RX + 94, 291, 3, r=BADGE)
    d.text(RX + 108, 295.5, "Sets up your runner", 12.5)
    d.text(RX + 108, 312.5, "on a board of that type", 12.5)

    # 4 and 5: board -> your GitLab, outgoing HTTPS only
    d.arrow(RX + 16, 146, LX + LW + 2, 146, color="#2E7D32", sw=1.8)
    d.badge(262, 130, 4, r=BADGE)
    d.text(276, 134.5, "Registers the runner", 12.5)
    d.arrow(RX + 16, 172, LX + LW + 2, 172, color="#2E7D32", sw=1.8)
    d.badge(262, 192, 5, r=BADGE)
    d.para(276, 196.5, "Asks for jobs, sends back logs and results", 12.5, max_w=160)
    d.icon("lock", 262, 225, 15, color="#2E7D32", sw=1.6)
    d.text(282, 237, "HTTPS, started by the board", 12, fill="#2E7D32")

    # notes
    y = 440
    d.icon("lock", 22, y - 14, 18, color=LINE, sw=1.6)
    for t in NOTE_LOCK:
        y = d.para(48, y, t, 12.5, max_w=650)
    d.icon("clock", 22, y - 4, 18, color=LINE, sw=1.6)
    d.para(48, y + 10, NOTE_DAYS, 12.5, max_w=650)
    return d


# ---------------------------------------------------------------------------
# SSH environments: from request to deletion
# ---------------------------------------------------------------------------
def ssh_lifecycle():
    W = 720
    EARLY = ("Rarely, an environment ends earlier, for example when its board is reinstalled; we email you "
             "then too, sometimes a day later.")
    H = int(446 + len(K.wrap(EARLY, 12, 688)) * 16.6 + 4)
    d = K.new(W, H, "The life of a Cloud-V SSH environment, from request to deletion",
              "Ask: you fill in the form with your SSH key, and an email with a link arrives. Confirm: you "
              "open the link and press Confirm within 48 hours, or the request is dropped. Approval: a person "
              "at Cloud-V reads the request, with no fixed time; a request that is not approved is closed, with "
              "an email. Wait in line: oldest request first, for each board type, until your turn. Preparation: "
              "usually a minute or two; if it keeps failing you get an email and the team follows up. Then an email "
              "says the environment is ready, with your private link, and your days start: 7, 14 or 30 days, "
              "extendable 7, 14 or 30 days at a time, up to 60 days in total, with a reminder about 24 hours "
              "before the end. At the end date, or when you release it, the environment is deleted with every "
              "file in it, and you get an email. Rarely, an environment ends earlier, for example when its "
              "board is reinstalled; we email you then too, sometimes a day later.")
    G = K.KINDS
    RED_T = G["blocked"][2]
    MAIL = INDIGO
    d.text(16, 32, "From request to deletion", 15, 500)
    d.text(16, 52, "What you do, how long each step takes, and the emails you get.", 12.5, fill=MUTED)
    # key
    items = [("you", "you do this"), ("cloudv", "Cloud-V does this"), (None, "email to you")]
    widths = [18 + 6 + K.text_width(t, 12) for _, t in items]
    lx = 704 - (sum(widths) + 14 * (len(items) - 1))
    for (kind, t), w in zip(items, widths):
        if kind:
            d.rect(lx, 22, 18, 13, kind, rx=3, sw=1.2)
        else:
            d.icon("mail", lx + 1, 20, 16, color=MAIL, sw=1.6)
        d.text(lx + 24, 33, t, 12, fill=MUTED)
        lx += w + 14

    BW, GAP, BY, BH = 124, 17, 132, 84
    xs = [16 + i * (BW + GAP) for i in range(5)]
    stages = [
        ("you", "Ask", ["Fill in the form", "with your SSH key"], None),
        ("you", "Confirm", ["Open the link and", "press Confirm"], "within 48 hours"),
        ("cloudv", "Approval", ["A person at Cloud-V", "reads your request"], "no fixed time"),
        ("cloudv", "Wait in line", ["Oldest request first,", "for each board type"], "until your turn"),
        ("cloudv", "Preparation", ["Your environment", "is set up on a board"], "usually 1\u20132 min"),
    ]
    inner = BW - 22
    for i, (x, (kind, title, rows, t)) in enumerate(zip(xs, stages), 1):
        d.rect(x, BY, BW, BH, kind, rx=9)
        tc = d.title_color(kind)
        d.text(x + 11, BY + 22.5, title, 13.5, 500, fill=tc, max_w=BW - 18)
        d.text(x + 11, BY + 43, rows[0], 11.5, max_w=inner)
        d.text(x + 11, BY + 58, rows[1], 11.5, max_w=inner)
        if t:
            d.icon("clock", x + 10, BY + 65, 13, color=SOFT, sw=1.5)
            d.text(x + 27, BY + 76, t, 11.5, fill=SOFT, max_w=BW - 33)
    for i in range(4):
        x1 = xs[i] + BW
        d.arrow(x1 + 1, BY + BH / 2, x1 + GAP - 1, BY + BH / 2, sw=1.5)
    # the confirmation email travels from step 1 to step 2
    d.icon("mail", xs[0] + BW + 1, BY + 15, 15, color=MAIL, sw=1.6)

    # ways out, above steps 2, 3 and 5
    exits = {1: ("Not confirmed in", "48 h: dropped", False),
             2: ("Not approved:", "closed", True),
             4: ("Keeps failing:", "we follow up", True)}
    for i, (a, b, mail) in exits.items():
        x = xs[i]
        d.rect(x, 68, BW, 42, "blocked", rx=8, sw=1.1)
        d.icon("cross", x + 8, 74, 11, color="#C62828", sw=2)
        d.text(x + 24, 83.5, a, 11.5, fill=RED_T, max_w=BW - 30)
        w = d.text(x + 24, 99, b, 11.5, fill=RED_T, max_w=BW - 50)
        if mail:
            d.icon("mail", x + 24 + w + 6, 88, 14, color=MAIL, sw=1.6)
        d.arrow(x + BW / 2, BY - 1, x + BW / 2, 112, color="#D9534F", sw=1.3, dash="3 3")

    # from preparation to "ready"
    x5 = xs[4] + BW / 2
    d.path("M%g %gV244Q%g 252 %g 252H54Q46 252 46 260V270" % (x5, BY + BH + 1, x5, x5 - 8), sw=1.6)
    msg = "Your environment is ready: an email with your private link"
    mw = K.text_width(msg, 12.5, 500) + 24
    mx = 360 - mw / 2
    d.bg(mx - 8, 242, mw + 16, 20, fill="#FFFFFF")
    d.icon("mail", mx, 244, 16, color=MAIL, sw=1.6)
    d.text(mx + 24, 256.5, msg, 12.5, 500, fill="#283593")

    # the running environment
    RX0, RW0, RY, RH = 16, 528, 272, 156
    d.rect(RX0, RY, RW0, RH, "board", rx=10)
    d.text(RX0 + 16, RY + 25, "Ready: your days start now", 14, 500, fill=d.title_color("board"))
    bx0, bx1, bsplit, by = RX0 + 24, RX0 + 456, RX0 + 196, RY + 66
    d.rect(bx0, by, bsplit - bx0, 26, rx=5, fill="#43A047", stroke="#43A047")
    d.text((bx0 + bsplit) / 2, by + 17.5, "7, 14 or 30 days", 12, 500, "middle", "#FFFFFF")
    d.rect(bsplit, by, bx1 - bsplit, 26, rx=5, fill="#E8F5E9", stroke="#66BB6A", dashed=True, dash="4 3")
    d.text((bsplit + bx1) / 2, by + 17.5, "Extend by 7, 14 or 30 days at a time", 12, 400, "middle", "#1B5E20")
    d.line(bx0, by - 6, bx0, by + 32, color="#33691E", sw=1.6)
    d.line(bx1, by - 6, bx1, by + 32, color="#33691E", sw=1.6)
    d.text(bx0, by + 47, "ready", 11.5, fill=SOFT, anchor="middle")
    d.text(bx1, by + 47, "60 days in total at most", 11.5, fill=SOFT, anchor="middle")
    d.line(bsplit, by - 8, bsplit, by, color="#283593", sw=1.2)
    d.icon("mail", bsplit - 8, by - 26, 16, color=MAIL, sw=1.6)
    d.text(bsplit + 13, by - 13, "reminder about 24 h before the end", 11.5, fill="#283593")
    cx = RX0 + 16
    d.text(cx, RY + RH - 17, "On your page:", 12, fill=MUTED)
    cx += K.text_width("On your page:", 12) + 8
    for label in ("Connect", "Extend", "Replace keys", "Release"):
        w = K.text_width(label, 12, 500) + 18
        d.rect(cx, RY + RH - 33, w, 23, rx=11.5, fill="#FFFFFF", stroke="#A5C882", sw=1.1)
        d.text(cx + w / 2, RY + RH - 17, label, 12, 500, "middle", "#33691E")
        cx += w + 6

    # deletion
    DX = RX0 + RW0 + 22
    DW = 704 - DX
    d.arrow(RX0 + RW0 + 1, RY + RH / 2, DX - 1, RY + RH / 2, sw=1.6)
    d.rect(DX, RY, DW, RH, "blocked", rx=10)
    d.icon("trash", DX + 12, RY + 11, 18, color="#A61B1B", sw=1.7)
    d.text(DX + 36, RY + 26, "Deleted", 14, 500, fill=RED_T)
    for j, t in enumerate(("at the end date, or", "when you release it,", "with every file in it")):
        d.text(DX + 12, RY + 52 + j * 16, t, 12, max_w=DW - 20)
    d.icon("mail", DX + 12, RY + 101, 15, color=MAIL, sw=1.6)
    d.text(DX + 32, RY + 113, "an email", 12, fill="#283593")
    d.text(DX + 12, RY + RH - 17, "Ask again any time.", 11.5, fill=SOFT, max_w=DW - 20)
    d.para(16, RY + RH + 22, EARLY, 12, max_w=688, fill=MUTED)
    return d


# ---------------------------------------------------------------------------
# SSH environments: how ssh reaches your environment
# ---------------------------------------------------------------------------
def ssh_connection():
    W = 720
    PY, PW, TXW, LG = 360, 336, 306, 17.25
    G1 = "Out: the internet, over IPv4, through the board: package mirrors, git and downloads."
    G2 = "In: only your own ssh, through cloudv-jump."
    G3 = [("Reach services you run there with ", "r"), ("ssh -L", "c")]
    R1 = "The board, other environments, private networks, and mail ports 25, 465 and 587."
    R2 = "Nothing else can connect in, and there is no IPv6."
    n_g = len(K.wrap(G1, 12.5, TXW)) + len(K.wrap(G2, 12.5, TXW)) + 1
    n_r = len(K.wrap(R1, 12.5, TXW)) + len(K.wrap(R2, 12.5, TXW))
    PH = int(50 + (max(n_g, n_r) - 1) * LG + 4 + 20)
    H = PY + PH + 18
    d = K.new(W, H, "How ssh reaches your Cloud-V SSH environment",
              "Hop 1: your ssh connects to the board's SSH port, shown on your page as host and port, as the "
              "account cloudv-jump. That account has no shell and lets only your registered keys through, and "
              "only to your own environment. Hop 2 runs inside hop 1: your ssh logs in to your environment's "
              "own SSH server as root, encrypted end to end. Your environment sits on a private network on the "
              "board, next to other people's environments; environments cannot reach each other. Allowed: out "
              "to the internet over IPv4, through the board; in, only your own ssh through cloudv-jump, and you "
              "reach services you run there with ssh -L. Blocked: the board, other environments, private "
              "networks and mail ports 25, 465 and 587; nothing else can connect in, and there is no IPv6.")
    G = K.KINDS
    d.text(20, 32, "How ssh reaches your environment", 15, 500)
    d.text(20, 52, "Two hops: into the board as cloudv-jump, then, inside that connection, into your "
           "environment as root.", 12.5, fill=MUTED)

    BAND_Y = 190
    # your computer
    d.rect(20, 84, 150, 150, "you")
    d.icon("laptop", 32, 96, 22, color=d.title_color("you"), sw=1.6)
    d.text(60, 113, "Your computer", 14, 500, fill=d.title_color("you"))
    d.code(32, 145, "ssh cv-3f9a2c1d", 12)
    for j, t in enumerate(("uses the entry your", "pasted block added", "to ~/.ssh/config")):
        d.text(32, 178 + j * 16, t, 12, fill=MUTED, max_w=126)

    # the board
    BX, BY, BW, BH = 330, 72, 370, 270
    d.rect(BX, BY, BW, BH, "board")
    d.icon("chip", BX + 12, BY + 10, 20, color=d.title_color("board"), sw=1.6)
    d.text(BX + 38, BY + 25, "RISC-V board", 14, 500, fill=d.title_color("board"))

    # cloudv-jump
    JX, JY, JW, JH = BX + 16, 106, 152, 192
    d.rect(JX, JY, JW, JH, fill="#FFFFFF", stroke=G["board"][1], rx=9, sw=1.3)
    d.code(JX + 12, JY + 30, "cloudv-jump", 12.5)
    d.text(JX + 12, JY + 52, "on the board's SSH port", 11.5, fill=SOFT, max_w=JW - 18)

    # private network with the environments
    NX = JX + JW + 14
    NY, NW, NH = 94, BX + BW - 12 - NX, 236
    d.rect(NX, NY, NW, NH, fill="#FBFDF8", stroke="#9CCC65", rx=9, sw=1.2, dashed=True, dash="5 4")
    d.text(NX + 10, NY + 17, "private network", 11.5, fill=SOFT)
    EX, EY, EW, EH = NX + 10, NY + 26, NW - 20, 120
    d.rect(EX, EY, EW, EH, "env", rx=8, sw=1.6)
    d.text(EX + 12, EY + 21, "Your environment", 13.5, 500, fill=d.title_color("env"))
    d.code(EX + 12, EY + 43, "cv-3f9a2c1d", 11.5)
    d.text(EX + 14, BAND_Y + 4.5, "its own SSH server", 12, 500, max_w=EW - 20)
    d.text(EX + 12, BAND_Y + 23, "you are root here", 12, fill=MUTED)
    d.rich(EX + 12, BAND_Y + 41, [("address ", "r", MUTED), ("10.201.0.x", "c", MUTED)], 12)
    for i in range(2):
        oy = EY + EH + 26 + i * 30
        d.rect(EX, oy, EW, 24, "other", rx=6, sw=1.1)
        d.text(EX + EW / 2, oy + 16.5, "someone else's environment", 11.5, fill=G["other"][2],
               anchor="middle", max_w=EW - 8)
    d.icon("cross", EX + EW - 22, EY + EH + 6, 12, color="#C62828", sw=2.2)
    d.text(EX + EW - 26, EY + EH + 17, "cannot reach each other", 11, fill="#A61B1B", anchor="end")

    # hop 1: the tunnel from your computer to cloudv-jump; hop 2: the ssh session inside it
    # hop 1 ends at cloudv-jump; only hop 2 goes on to your environment
    BAND_END = JX + JW / 2
    d.raw('<path d="M170 %gH%gA10 10 0 0 1 %g %gH170Z" fill="#C5CAE9"/>'
          % (BAND_Y - 10, BAND_END - 10, BAND_END - 10, BAND_Y + 10))
    d.rect(BX - 7, BAND_Y - 14, 14, 28, fill="#FFFFFF", stroke=G["board"][1], rx=3, sw=1.3)
    d.path("M171 %gH%g" % (BAND_Y, EX - 1), color="#283593", sw=2)
    for j, t in enumerate(("No shell. It lets only", "your registered keys", "through, and only to",
                           "your environment.")):
        d.text(JX + 12, BAND_Y + 36 + j * 16, t, 12, fill=MUTED, max_w=JW - 16)

    d.badge(190, 132, 1, r=9)
    d.rich(204, 136.5, [("To ", "r"), ("<host>:<port>", "c")], 12.5)
    d.text(204, 153, "as cloudv-jump", 12.5)
    d.badge(190, 226, 2, r=9)
    d.text(204, 230.5, "Inside it: to your", 12.5)
    d.text(204, 247, "environment, as root,", 12.5)
    d.text(204, 263, "encrypted end to end", 12, fill=SOFT)

    # network rules
    d.rect(20, PY, PW, PH, fill="#F1F8E9", stroke="#9CCC65", rx=10, sw=1.2)
    d.icon("check", 32, PY + 12, 18, color="#2E7D32", sw=2.2)
    d.text(58, PY + 26, "Allowed", 13.5, 500, fill="#1B5E20")
    y = d.para(32, PY + 50, G1, 12.5, max_w=TXW, gap=LG) + 4
    y = d.para(32, y, G2, 12.5, max_w=TXW, gap=LG)
    if d.rich(32, y, G3, 12.5) > TXW:
        raise ValueError("ssh -L line too wide")
    d.rect(364, PY, PW, PH, "blocked", rx=10, sw=1.2)
    d.icon("cross", 377, PY + 13, 16, color="#C62828", sw=2.2)
    d.text(402, PY + 26, "Blocked", 13.5, 500, fill="#A61B1B")
    y = d.para(376, PY + 50, R1, 12.5, max_w=TXW, gap=LG) + 4
    d.para(376, y, R2, 12.5, max_w=TXW, gap=LG)
    return d


# ---------------------------------------------------------------------------
# Home page: the ways to use Cloud-V
# ---------------------------------------------------------------------------
def overview():
    W = 720
    CW, GAPX, X0 = 338, 12, 16
    cards = [
        ("GitHub Actions", "loop", "#3949AB", "#EEF0FB", "CI for GitHub repositories",
         ["Install the Cloud-V GitHub App", [("Add a board label to ", "r"), ("runs-on:", "c")], "Push"],
         ["A fresh container on a real board for every job, with sudo and Docker",
          "The first job on a board type usually waits a few minutes"]),
        ("GitLab CI", "loop", "#C2410C", "#FFF1EA", "CI for gitlab.com or your own GitLab on the internet",
         ["Create a project runner in your GitLab",
          [[("Register its token at", "r")], [("cloud-v.co/gitlab-riscv-runner", "c")]]],
         ["Your runner on a real board, for 30 days", "A fresh Docker container for every job"]),
        ("SSH environment", "terminal", "#2E7D32", "#EDF7EE", "Working in a shell on a board, for days or weeks",
         [[("Ask at ", "r"), ("cloud-v.co/ssh-access", "c")], "Confirm your email; a person approves",
          "When it is ready, connect with ssh"],
         ["Your own Debian container on a shared board, with root",
          "7, 14 or 30 days, extendable up to 60"]),
        ("LAVA lab", "flask", "#7B1FA2", "#F6EDFA", "Booting and testing Linux kernels",
         ["Ask for an account through the contact form", "Submit LAVA jobs from the web or with lavacli"],
         ["Your Linux kernel build booted and tested on a lab board",
          "Logs and test results in the LAVA web interface",
          "Firmware (OpenSBI, U-Boot): ask us first"]),
    ]
    LH = 17.5
    CX = 84                 # content column inside a card
    TW = CW - CX - 14       # text width of the content column

    def card_height(c):
        _, _, _, _, _, start, get = c
        n = 0
        for st in start:
            if isinstance(st, str):
                n += len(K.wrap(st, 12.5, TW - 18))
            else:
                n += len(st) if isinstance(st[0], list) else 1
        n_get = sum(len(K.wrap(g, 12.5, TW - 12)) for g in get)
        return 46 + 26 + n * LH + 12 + n_get * LH + 18

    rows = [max(card_height(cards[0]), card_height(cards[1])), max(card_height(cards[2]), card_height(cards[3]))]
    Y0 = 66
    GUIDE_Y = Y0 + rows[0] + 12 + rows[1] + 16
    H = int(GUIDE_Y + 168)
    d = K.new(W, H, "Ways to use Cloud-V's RISC-V boards",
              "Four cards. GitHub Actions: CI for GitHub repositories; install the Cloud-V GitHub App, add a "
              "board label to runs-on and push; every job runs in a fresh container on a real board, with sudo "
              "and Docker, and the first job on a board type usually waits a few minutes. GitLab CI: CI for "
              "gitlab.com or your own GitLab on the internet; create a project runner in your GitLab and register "
              "its token at cloud-v.co/gitlab-riscv-runner; your runner runs on a real board for 30 days, with a "
              "fresh Docker container for every job. SSH environment: ask at cloud-v.co/ssh-access, confirm your "
              "email, a person approves, and when it is ready, connect with ssh; you get your own Debian "
              "container on a shared board, with root, for 7, 14 or 30 days, extendable up to 60. LAVA lab: ask "
              "for an account through the contact form and submit LAVA jobs; your Linux kernel build is booted "
              "and tested on a lab board, with logs and results in the LAVA web interface; for firmware "
              "(OpenSBI, U-Boot), ask first. Which one to pick: "
              "automatic tests for every push or merge request, GitHub Actions or GitLab CI; interactive work in "
              "a shell with root, an SSH environment; booting and testing your own kernel, the LAVA lab; a login "
              "on the board without root, more time or other boards, direct access through the contact form.")
    d.text(16, 32, "Ways to use Cloud-V's RISC-V boards", 15, 500)
    d.text(16, 52, "All of them are free and run on real RISC-V boards in Cloud-V's lab.", 12.5, fill=MUTED)

    for i, (title, icon, acc, tint, for_, start, get) in enumerate(cards):
        x = X0 + (i % 2) * (CW + GAPX)
        y = Y0 + (0 if i < 2 else rows[0] + 12)
        h = rows[i // 2]
        d.rect(x, y, CW, h, fill="#FFFFFF", stroke="#D5DCE4", rx=10, sw=1.2)
        d.raw('<path d="M%g %gh%gq10 0 10 10v28h%gv-28q0-10 10-10z" fill="%s"/>'
              % (x + 10, y + 0.6, CW - 20, -CW + 0.0, tint))
        d.raw('<path d="M%g %gh%g" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (x + 12, y + 1.6, CW - 24, acc))
        d.icon(icon, x + 14, y + 11, 20, color=acc, sw=1.8)
        d.text(x + 42, y + 27, title, 15, 500, fill=acc)
        yy = y + 46 + 18
        d.text(x + 16, yy, for_, 12.5, fill=MUTED, max_w=CW - 28)
        yy += 26
        d.text(x + 16, yy, "START", 10.5, 700, fill=SOFT, extra='letter-spacing="0.6"')
        for n, st in enumerate(start, 1):
            d.raw('<circle cx="%g" cy="%g" r="7" fill="none" stroke="%s" stroke-width="1.2"/>' % (x + CX + 6, yy - 4, acc))
            d.text(x + CX + 6, yy - 0.2, str(n), 10, 700, "middle", acc)
            if isinstance(st, str):
                yy = d.para(x + CX + 18, yy, st, 12.5, max_w=TW - 18, gap=LH)
            else:
                for line in (st if isinstance(st[0], list) else [st]):
                    w = d.rich(x + CX + 18, yy, line, 12.5)
                    if w > TW - 18 + 0.5:
                        raise ValueError("start line too wide: %r" % (line,))
                    yy += LH
        yy += 12
        d.text(x + 16, yy, "YOU GET", 10.5, 700, fill=SOFT, extra='letter-spacing="0.6"')
        for g in get:
            d.raw('<circle cx="%g" cy="%g" r="2.6" fill="%s"/>' % (x + CX + 4, yy - 4, acc))
            yy = d.para(x + CX + 12, yy, g, 12.5, max_w=TW - 12, gap=LH)

    # which one should I pick?
    y = GUIDE_Y
    d.rect(16, y, 688, 152, "platform", rx=10, sw=1.2)
    d.text(32, y + 25, "Which one should I pick?", 14, 500, fill="#334155")
    picks = [
        ("Automatic tests for every push or merge request", [("GitHub Actions", "#3949AB"), ("GitLab CI", "#C2410C")]),
        ("Interactive work in a shell, with root", [("SSH environment", "#2E7D32")]),
        ("Booting and testing your own kernel", [("LAVA lab", "#7B1FA2")]),
        ("A login on the board (no root), more time or other boards",
         [("Direct access: ask us through the contact form", "#475569")]),
    ]
    yy = y + 52
    for q, answers in picks:
        d.text(32, yy, q, 12.5, max_w=330)
        ax = 384
        d.raw('<path d="M%g %gH%g" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="2 3"/>'
              % (32 + K.text_width(q, 12.5) + 8, yy - 4, ax - 8))
        for label, col in answers:
            w = K.text_width(label, 12, 500) + 18
            d.rect(ax, yy - 15, w, 22, rx=11, fill="#FFFFFF", stroke=col, sw=1.2)
            d.text(ax + w / 2, yy, label, 12, 500, "middle", col)
            ax += w + 8
        yy += 27
    return d


def render(name):
    """PNG preview of one diagram in preview/, at 2x, through headless Chrome."""
    os.makedirs(PREVIEW, exist_ok=True)
    tmp = os.path.join(PREVIEW, name + ".svg")
    shutil.copyfile(os.path.join(OUT, name + ".svg"), tmp)
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "render.py"), tmp, "720"], check=True,
                   capture_output=True)
    os.remove(tmp)


BUILDERS = {"github-runners-timeline": github, "gitlab-runner-flow": gitlab,
            "ssh-environment-lifecycle": ssh_lifecycle, "ssh-environment-connection": ssh_connection,
            "cloudv-overview": overview}

if __name__ == "__main__":
    args = sys.argv[1:]
    png = "--png" in args
    names = [a for a in args if a != "--png"] or list(BUILDERS)
    for n in names:
        d = BUILDERS[n]()
        size = d.save(os.path.join(OUT, n + ".svg"))
        if png:
            render(n)
        print("%s: %.1f KB" % (n, size / 1024))
