#!/usr/bin/env python3
"""Writes cv.tex from the site's data, so the PDF says the same as the CV page.

Run it from this folder, then compile twice:
    python3 make_cv.py && xelatex cv.tex && xelatex cv.tex
and copy cv.pdf to ../navid-kheirdast-cv.pdf
"""
import pathlib, re, yaml

here = pathlib.Path(__file__).resolve().parent
root = here.parents[1]
load = lambda n: yaml.safe_load((root / n).read_text(encoding="utf8"))
site, cv, pubs = load("_config.yml"), load("_data/cv.yml"), load("_data/publications.yml")

def t(s):
    s = str(s)
    for a, b in [("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_")]:
        s = s.replace(a, b)
    return re.sub(r"\b(Dr|Prof)\. ", r"\1.~", s)

def entry(when, body):
    return "\\cventry{%s}{%s}\n" % (t(when), body)

def section(s):
    out = "\\section{%s}\n" % t(s["section"])
    for e in s.get("entries", []):
        plain = s["section"].startswith("Skills")      # no bold in the skills list
        lines = [t(e["what"]) if plain else r"\what{%s}" % t(e["what"])]
        short = len(e["what"]) + len(e.get("where", "")) < 92 and not e.get("detail")
        if e.get("where") and short: lines[0] += ", " + t(e["where"])   # fits on one line
        elif e.get("where"): lines.append(t(e["where"]))
        if e.get("detail"): lines.append(r"\detail{%s}" % t(e["detail"]))
        if e.get("link"): lines.append(r"\href{%s}{%s}" % (site["url"] + e["link"]["url"], t(e["link"]["name"])))
        out += entry(e["when"], r"\\ ".join(lines))
    if s.get("table"):
        T = s["table"]
        out += "\\begin{cvtable}{%d}\n" % len(T["head"])
        out += " & ".join(r"\what{%s}" % t(h) for h in T["head"]) + r" \\ \midrule" + "\n"
        out += "".join(" & ".join(t(c) for c in r) + " \\\\\n" for r in T["rows"]) + "\\end{cvtable}\n"
    return out

def publications():
    out = "\\section{Peer-reviewed publications}\n"
    for p in pubs:
        a = t(p["authors"]).replace("Kheirdast, N.", r"\textbf{Kheirdast, N.}")
        where = r"\textit{%s}, %s" % (t(p["journal"]), p["volume"])
        if p.get("number"): where += "(%s)" % p["number"]
        if p.get("pages"): where += ", " + t(p["pages"])
        lines = [r"\what{%s}" % t(p["title"]), a, where + r". \href{https://doi.org/%s}{doi:%s}" % (p["doi"], t(p["doi"]))]
        if p.get("note"): lines.append(r"\detail{%s}" % t(p["note"]))
        out += entry(p["year"], r"\\ ".join(lines))
    return out

parts = []
for s in cv:
    parts.append(section(s))
    if s["section"] == "Education": parts.append(publications())

links = {l["name"]: l["url"] for l in site["links"]}
orcid = links["ORCID"].rsplit("/", 1)[1]
head = r"""\cvhead{%s}{%s}{%s}{%s}
""" % (t(site["title"]), t(site["role"]), t(site["affiliation"]) + ", France",
       r"\href{mailto:%s}{%s}\sep\href{%s}{%s}\sep\href{%s}{ORCID %s}\sep\href{%s}{Google Scholar}\sep\href{%s}{GitHub}" % (
           site["email"], site["email"], site["url"], site["url"].split("//")[1], links["ORCID"], orcid,
           t(links["Google Scholar"]), links["GitHub"]))
(here / "cv.tex").write_text("\\input{cvstyle}\n\\begin{document}\n" + head + "\n".join(parts) + "\\end{document}\n", encoding="utf8")
