"""Runs library_system.sql step by step in MariaDB (Docker container cs2203db)
and renders each console session as a terminal-style PNG for the assignment."""
import re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
BOLD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 15)

def statements(sql):
    sql = "\n".join(l for l in sql.splitlines() if not l.strip().startswith("--"))
    return [s.strip() for s in re.split(r";\s*\n", sql + "\n") if s.strip()]

def run(stmt):
    p = subprocess.run(["docker", "exec", "-i", "cs2203db", "mariadb", "-uroot", "-ppw",
                        "-t", "-vvv", "library_db"], input=stmt + ";\n", capture_output=True, text=True)
    out = p.stdout.split("--------------\n")[-1].strip("\n")
    err = p.stderr.strip()
    return out + ("\n" + err if err else "")

def session(stmts):
    lines = []
    for s in stmts:
        body = s.splitlines()
        lines.append(("prompt", "MariaDB [library_db]> " + body[0].strip() + (";" if len(body) == 1 else "")))
        for i, b in enumerate(body[1:], 1):
            lines.append(("prompt", "    -> " + b.rstrip() + (";" if i == len(body) - 1 else "")))
        res = run(s)
        res = "\n".join(x for x in res.splitlines() if x.strip() != "Bye").strip("\n")
        for r in res.splitlines():
            kind = "err" if r.startswith("ERROR") else "out"
            while kind == "err" and len(r) > 110:
                lines.append((kind, r[:110])); r = "    " + r[110:]
            lines.append((kind, r))
        lines.append(("out", ""))
    return lines

def render(lines, name, title):
    w = max(len(t) for _, t in lines) * 9 + 40
    h = len(lines) * 20 + 60
    img = Image.new("RGB", (max(w, 700), h), "#1e1e1e")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, img.width, 30], fill="#3c3c3c")
    for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        d.ellipse([12 + i * 20, 9, 24 + i * 20, 21], fill=c)
    d.text((90, 7), title, font=FONT, fill="#d0d0d0")
    y = 42
    for kind, t in lines:
        colour = {"prompt": "#9cdcfe", "out": "#e6e6e6", "err": "#ff6b6b"}[kind]
        d.text((20, y), t, font=BOLD if kind == "prompt" else FONT, fill=colour)
        y += 20
    img.save(HERE / "figures" / name)

lines = (HERE / "library_system.sql").read_text().splitlines()
def section(start, end=None):
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    j = next(k for k, l in enumerate(lines) if l.startswith(end)) if end else len(lines)
    return "\n".join(lines[i:j])
subprocess.run(["docker", "exec", "-i", "cs2203db", "mariadb", "-uroot", "-ppw"],
               input="\n".join(lines[:next(k for k, l in enumerate(lines) if l.startswith("-- 2. DML"))]), text=True, check=True)
parts = {
    "dml": section("-- 2. DML", "-- 3. Retrieve"),
    "q3": section("-- 3. Retrieve", "-- 4. Update"),
    "q4": section("-- 4. Update", "-- 5. Delete"),
    "q5": section("-- 5. Delete"),
}
title = "nicanor@kali: mariadb library_db (MariaDB 10.11)"
render(session(["SHOW TABLES", "DESCRIBE Books", "DESCRIBE Members", "DESCRIBE Loans"]), "fig1_schema.png", title)
render(session(statements(parts["dml"])), "fig2_insert_select.png", title)
render(session(statements(parts["q3"])), "fig3_member_loans.png", title)
render(session(statements(parts["q4"])), "fig4_update.png", title)
render(session(statements(parts["q5"])), "fig5_delete.png", title)
print("done")
