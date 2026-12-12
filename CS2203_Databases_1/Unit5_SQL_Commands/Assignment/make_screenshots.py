"""Runs library_system_u5.sql step by step in MariaDB (Docker container cs2203db)
and renders each console session as a terminal-style PNG for the assignment."""
import re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 30)
BOLD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 30)
DB = ["docker", "exec", "-i", "cs2203db", "mariadb", "-uroot", "-ppw"]

def statements(sql):
    sql = "\n".join(l for l in sql.splitlines() if not l.strip().startswith("--"))
    return [s.strip() for s in re.split(r";\s*\n", sql + "\n") if s.strip()]

def run(stmt):
    p = subprocess.run(DB + ["-t", "-vvv", "library_db"], input=stmt + ";\n",
                       capture_output=True, text=True)
    out = p.stdout.split("--------------\n")[-1].strip("\n")
    out = re.sub(r" \(\d+\.\d+ sec\)", "", out)
    err = re.sub(r" at line \d+", "", p.stderr.strip())
    return out + ("\n" + err if err else "")

def session(stmts):
    lines = []
    for s in stmts:
        body = s.splitlines()
        if body[0].startswith("INSERT"):      # long value lists are shown in the script listing
            k = next(i for i, l in enumerate(body) if l.rstrip().endswith("VALUES"))
            n = len(body) - k - 1
            shown = body[:k + 1] + [f"... {n} rows of sample values ..."]
        else:
            shown = body
        lines.append(("prompt", "MariaDB [library_db]> " + shown[0].strip() + (";" if len(shown) == 1 else "")))
        for i, b in enumerate(shown[1:], 1):
            lines.append(("prompt", "    -> " + b.strip() + (";" if i == len(shown) - 1 else "")))
        res = run(s)
        res = "\n".join(x for x in res.splitlines() if x.strip() not in ("Bye", "")).strip("\n")
        for r in res.splitlines():
            kind = "err" if r.startswith("ERROR") else "out"
            while kind == "err" and len(r) > 78:
                cut = r.rfind(" ", 0, 78)
                lines.append((kind, r[:cut])); r = "    " + r[cut + 1:]
            lines.append((kind, r))
        lines.append(("out", ""))
    return lines[:-1]

def render(lines, name, title):
    w = max(len(t) for _, t in lines) * 18 + 80
    h = len(lines) * 40 + 120
    img = Image.new("RGB", (max(w, 1400), h), "#1e1e1e")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width, 60], fill="#3c3c3c")
    for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        d.ellipse([24 + i * 40, 18, 48 + i * 40, 42], fill=c)
    d.text((180, 14), title, font=FONT, fill="#d0d0d0")
    y = 84
    for kind, t in lines:
        colour = {"prompt": "#9cdcfe", "out": "#e6e6e6", "err": "#ff6b6b"}[kind]
        d.text((40, y), t, font=BOLD if kind == "prompt" else FONT, fill=colour)
        y += 40
    img.save(HERE / "figures" / name)

src = (HERE / "library_system_u5.sql").read_text().splitlines()
def section(start, end=None):
    i = next(k for k, l in enumerate(src) if l.startswith(start))
    j = next(k for k, l in enumerate(src) if l.startswith(end)) if end else len(src)
    return "\n".join(src[i:j])

# Build the Unit 4 base tables without screenshots.
base = "\n".join(src[:next(k for k, l in enumerate(src) if l.startswith("-- a."))])
subprocess.run(DB, input=base, text=True, check=True)

a = statements(section("-- a.", "-- b."))
b = statements(section("-- b.", "-- c1."))
title = "nicanor@kali: mariadb library_db (MariaDB 10.11)"
render(session(a + ["DESCRIBE Authors"]), "fig1_authors_schema.png", title)
render(session(b[:5]), "fig2_insert_counts.png", title)
render(session(b[5:7]), "fig3_authors_books.png", title)
render(session(b[7:]), "fig4_members.png", title)
render(session(statements(section("-- c1.", "-- c2."))), "fig5_books_by_author.png", title)
render(session(statements(section("-- c2.", "-- c3."))), "fig6_drop_authors.png", title)
render(session(statements(section("-- c3.", "-- c4."))), "fig7_members_borrowed.png", title)
render(session(statements(section("-- c4."))), "fig8_alter_members.png", title)
print("done")
