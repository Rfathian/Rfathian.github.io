"""Build index.html from tools/research.py.   python tools/build_index.py"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from research import APPROACH, DATA, ENTRIES, IF_LABEL, ME, THEMES, impact_factor, lookup  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
E = html.escape
KIND = {"journal": "Journal", "conference": "Conference", "thesis": "Thesis", "project": "Project"}


def ordered() -> list[dict]:
    """All entries, newest first; journal before others within a year."""
    return sorted(ENTRIES, key=lambda e: (-e["year"], e["kind"] != "journal", e["title"]))


def table_html() -> str:
    rows = []
    for e in ordered():
        links = [(lbl, u) for lbl, u in e.get("links", [])]
        d = lookup(DATA, e["title"])
        if d:
            links.append(d)
        link_html = " · ".join(f'<a href="{E(u)}">{E(lbl)}</a>' for lbl, u in links) or "—"
        n = len(e.get("earlier", []))
        venue = re.sub(r"\s+\d.*$", "", e["venue"]) if e["kind"] == "journal" else e["venue"]
        rows.append(
            f'<tr data-tags="{" ".join(sorted(tags(e)))}"><td>{e["year"]}</td>'
            f'<td class="tt">{E(e["title"])}</td><td>{E(venue)}</td><td class="num">{impact_factor(e)}</td><td>{KIND[e["kind"]]}</td>'
            f'<td>{E(lookup(APPROACH, e["title"]) or "")}</td>'
            f'<td class="num">{n if n else "—"}</td><td class="lk">{link_html}</td></tr>')
    return ('<div class="tablewrap"><table class="overview"><thead><tr><th>Year</th><th>Paper</th>'
            f'<th>Venue</th><th title="{E(IF_LABEL)}">Impact factor*</th><th>Type</th><th>Approach</th><th>Earlier versions</th><th>Links</th>'
            '</tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>"
            f'<p class="note">* {E(IF_LABEL)}. Conference papers and projects have no impact factor.</p>')


def authors_html(a: str) -> str:
    return E(a).replace(E(ME), f"<b>{E(ME)}</b>")


def tags(e: dict) -> set[str]:
    t = {e["kind"]}
    for x in e.get("earlier", []):
        t.add(x.get("kind", "conference"))
    if any(lbl == "Project page" for lbl, _ in e.get("links", [])):
        t.add("page")
    return t


def entry_html(e: dict) -> str:
    links = " · ".join(f'<a href="{E(u)}">{E(lbl)}</a>' for lbl, u in e.get("links", []))
    meta = " · ".join(x for x in [authors_html(e["authors"]) if e.get("authors") else "",
                                  f"<i>{E(e['venue'])}</i>", str(e["year"])] if x)
    earlier = ""
    if e.get("earlier"):
        items = []
        for x in e["earlier"]:
            lk = f' <a href="{E(x["link"][1])}">{E(x["link"][0])}</a>' if x.get("link") else ""
            items.append(f'<li>{authors_html(x["authors"])}. {E(x["title"])}. '
                         f'<i>{E(x["venue"])}</i>, {x["year"]}.{lk}</li>')
        label = "Earlier versions" if len(items) > 1 else "Earlier version"
        earlier = (f'<details class="earlier"><summary>{label} ({len(items)})</summary>'
                   f'<ul>{"".join(items)}</ul></details>')
    summary = f'<p class="sum">{E(e["summary"])}</p>' if e.get("summary") else ""
    kind = {"journal": "Journal article", "conference": "Conference paper",
            "thesis": "Thesis", "project": "Project"}[e["kind"]]
    body = (f'<div class="txt"><div class="kind">{kind}</div>'
            f'<h4>{E(e["title"])}</h4><div class="meta">{meta}</div>{summary}'
            f'{f"<div class=links>{links}</div>" if links else ""}{earlier}</div>')
    tag_attr = " ".join(sorted(tags(e)))
    if e.get("image"):
        cls = "thumb cover" if e.get("cover") else "thumb"
        img = f'<img class="{cls}" src="{E(e["image"])}" alt="{E(e["image_alt"])}" loading="lazy">'
        return f'<article class="item big" data-tags="{tag_attr}">{img}{body}</article>'
    return f'<article class="item row" data-tags="{tag_attr}">{body}</article>'


def counts() -> tuple[int, int]:
    j = sum(e["kind"] == "journal" for e in ENTRIES)
    c = sum(e["kind"] == "conference" for e in ENTRIES)
    c += sum(x.get("kind", "conference") == "conference" for e in ENTRIES for x in e.get("earlier", []))
    return j, c


def build() -> str:
    j, c = counts()
    sections = []
    for key, name in THEMES:
        items = sorted((e for e in ENTRIES if e["theme"] == key),
                       key=lambda e: (-e["year"], e["kind"] != "journal"))
        sections.append(f'<section class="theme"><h3>{E(name)}</h3>'
                        + "".join(entry_html(e) for e in items) + "</section>")
    tpl = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
    out = tpl.replace("{{SECTIONS}}", "\n".join(sections)).replace("{{TABLE}}", table_html())
    out = out.replace("{{N_JOURNAL}}", str(j)).replace("{{N_CONF}}", str(c))
    return out


if __name__ == "__main__":
    html_out = build()
    (ROOT / "index.html").write_text(html_out, encoding="utf-8", newline="\n")
    print("wrote index.html", len(html_out), "bytes;", "journal/conference =", counts())
    assert not re.search(r"first author|co-author", html_out, re.I), "role label leaked"
