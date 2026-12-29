#!/usr/bin/env python3
"""Usage: python3 make_link_doc.py <Google Drive share URL>
Writes 'Video presentation link_Nicanor_Maswili.docx' with a clickable link."""
import sys
from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

url = sys.argv[1]
assert url.startswith("https://drive.google.com/"), "expected a Google Drive share link"
d = Document(); st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
for t, bold in [("Video presentation link_Nicanor_Maswili", True), ("Falsifying Information at Work: A Kantian Analysis (Revised)", False),
                ("Nicanor Maswili, PHIL 1404 Global Ethics, Unit 7", False)]:
    d.add_paragraph().add_run(t).bold = bold
p = d.add_paragraph(); p.add_run("Video presentation link: ")
rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
h = OxmlElement("w:hyperlink"); h.set(qn("r:id"), rid)
r = OxmlElement("w:r"); rpr = OxmlElement("w:rPr")
c = OxmlElement("w:color"); c.set(qn("w:val"), "0563C1"); u = OxmlElement("w:u"); u.set(qn("w:val"), "single")
rpr.append(c); rpr.append(u); r.append(rpr); tx = OxmlElement("w:t"); tx.text = url; r.append(tx); h.append(r); p._p.append(h)
d.save("Video presentation link_Nicanor_Maswili.docx"); print("wrote link document for", url)
