"""Draws the final BCNF schema for the CS 2203 Unit 3 assignment with Graphviz."""
import subprocess
from pathlib import Path
here = Path(__file__).parent
def tbl(name, rows):
    cells = "".join(f'<TR><TD ALIGN="LEFT" PORT="{p}">{t}</TD></TR>' for p, t in rows)
    return f'{name} [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="5"><TR><TD BGCOLOR="#dbe4f0"><B>{name}</B></TD></TR>{cells}</TABLE>>];'
dot = f"""digraph G {{ rankdir=LR; node [shape=plain fontname="Times New Roman" fontsize=12]; edge [arrowhead=crow arrowtail=tee dir=both];
{tbl("Copy", [("pk","<U>Book_ID</U> (PK)"),("isbn","ISBN (FK)")])}
{tbl("Edition", [("pk","<U>ISBN</U> (PK)"),("t","Title"),("p","Publisher"),("y","Publication_Year"),("pr","Price")])}
{tbl("Edition_Author", [("isbn","<U>ISBN</U> (PK, FK)"),("aid","<U>Author_ID</U> (PK, FK)")])}
{tbl("Author", [("pk","<U>Author_ID</U> (PK)"),("n","Author_Name")])}
{tbl("Edition_Genre", [("isbn","<U>ISBN</U> (PK, FK)"),("g","<U>Genre</U> (PK)")])}
Edition:pk -> Copy:isbn; Edition:pk -> Edition_Author:isbn; Author:pk -> Edition_Author:aid; Edition:pk -> Edition_Genre:isbn;
}}"""
(here / "figures").mkdir(exist_ok=True)
subprocess.run(["dot", "-Tpng", "-Gdpi=200", "-o", str(here / "figures/fig1_bcnf_schema.png")], input=dot.encode(), check=True)
