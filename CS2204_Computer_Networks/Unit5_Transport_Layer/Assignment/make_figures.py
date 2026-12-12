"""Renders the tcpdump output in captures.txt (produced by run_capture.sh) as
terminal-style PNG figures. Timestamps become offsets from the first packet and
the TCP timestamp option (TS val/ecr) is removed to keep lines readable."""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 30)
BOLD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 30)
WRAP = 84

text = (HERE / "captures.txt").read_text()
cap1 = text.split("--- capture 1 ---")[1].split("--- capture 2 ---")[0].strip().splitlines()
cap2 = text.split("--- capture 2 ---")[1].strip().splitlines()
rpc_line = next(l for l in text.splitlines() if l.startswith("RPC result"))
fail_line = next(l for l in text.splitlines() if l.startswith("connect() failed"))


def secs(stamp):
    h, m, s = stamp.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def tidy(lines):
    t0 = secs(lines[0].split()[0])
    out = []
    for l in lines:
        stamp, rest = l.split(" ", 1)
        rest = re.sub(r"TS val \d+ ecr \d+,?", "", rest).replace("nop,", "").replace(",nop", "")
        rest = rest.replace("options [], ", "").replace("options [,", "options [").replace("IP ", "", 1)
        rest = re.sub(r"\[,", "[", rest).replace(",]", "]").replace(" options []", "")
        out.append(f"+{secs(stamp) - t0:.3f}s {rest}")
    return out


def wrap(kind, line):
    rows = []
    while len(line) > WRAP:
        cut = line.rfind(", ", 0, WRAP)
        rows.append((kind, line[:cut + 1]))
        line = "           " + line[cut + 2:]
    rows.append((kind, line))
    return rows


def render(lines, name, title):
    w = max(len(t) for _, t in lines) * 18 + 80
    img = Image.new("RGB", (max(w, 1400), len(lines) * 40 + 120), "#1e1e1e")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width, 60], fill="#3c3c3c")
    for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        d.ellipse([24 + i * 40, 18, 48 + i * 40, 42], fill=c)
    d.text((180, 14), title, font=FONT, fill="#d0d0d0")
    y = 84
    for kind, t in lines:
        colour = {"note": "#6a9955", "out": "#e6e6e6", "cmd": "#9cdcfe", "err": "#ff6b6b"}[kind]
        d.text((40, y), t, font=BOLD if kind == "cmd" else FONT, fill=colour)
        y += 40
    img.save(HERE / "figures" / name)


notes1 = ["# 1. SYN: client offers MSS, SACK and window scale",
          "# 2. SYN-ACK: server acknowledges ISN+1 and offers its own",
          "# 3. ACK: connection ESTABLISHED (win 64 x 2^10 = 65,536 bytes)",
          "# 4. RPC request part 1 (HTTP POST headers, 141 bytes)",
          "# 5. ACK 142",
          "# 6. RPC request part 2 (XML call lookup_user, 160 bytes)",
          "# 7. ACK 302",
          "# 8. RPC reply (513 bytes)",
          "# 9. ACK 514",
          "# 10. FIN: server closes the connection"]
lines = [("cmd", "$ tcpdump -i lo -nn 'tcp port 8000'   &   python3 rpc_demo.py")]
for n, l in zip(notes1, tidy(cap1)):
    lines.append(("note", n))
    lines += wrap("out", l)
lines.append(("out", ""))
lines.append(("cmd", rpc_line))
render(lines, "fig1_handshake_rpc.png", "nicanor@kali: docker debian:bookworm-slim (loopback capture)")

lines = [("cmd", "$ tcpdump -i eth0 -nn 'tcp[tcpflags] & tcp-syn != 0 and host 10.99.99.99' &"),
         ("cmd", "$ python3 -c 'connect((\"10.99.99.99\", 443))'   # socket timeout 10 s")]
for l in tidy(cap2):
    lines += wrap("out", l)
lines.append(("out", ""))
lines.append(("err", fail_line))
render(lines, "fig2_syn_no_reply.png", "nicanor@kali: docker debian:bookworm-slim (eth0 capture)")
