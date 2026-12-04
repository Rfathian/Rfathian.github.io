"""Build index.html from tools/research.py.   python tools/build_index.py"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import research as R  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
E = html.escape
KIND = {"journal": "Journal", "conference": "Conference", "thesis": "Thesis", "project": "Project"}
MEDIA_ICON = {"video": "▶", "news": "📰", "talk": "🎤", "award": "🏆", "web": "🔗"}


def authors_html(a: str) -> str:
    return E(a).replace(E(R.ME), f"<b>{E(R.ME)}</b>")


def tags(e: dict) -> set[str]:
    t = {e["kind"]}
    for x in e.get("earlier", []):
        t.add(x.get("kind", "conference"))
    if any(lbl == "Project page" for lbl, _ in e.get("links", [])):
        t.add("page")
    if e.get("media"):
        t.add("media")
    return t


def short_venue(e: dict) -> str:
    return re.sub(r"\s+\d.*$", "", e["venue"]) if e["kind"] == "journal" else e["venue"]


def all_links(e: dict) -> list[tuple[str, str]]:
    links = list(e.get("links", []))
    d = R.lookup(R.DATA, e["title"])
    if d:
        links.append(d)
    return links


def pills(links) -> str:
    return "".join(f'<a class="pill" href="{E(u)}">{E(lbl)}</a>' for lbl, u in links)


def media_html(e: dict) -> str:
    m = e.get("media") or []
    if not m:
        return ""
    def one(x):
        lead = (f'<img class="ytthumb" src="https://i.ytimg.com/vi/{E(x["yt"])}/mqdefault.jpg" alt="" loading="lazy">'
                if x.get("yt") else f'<span class="mi">{MEDIA_ICON.get(x["type"], "🔗")}</span>')
        return (f'<a class="media" href="{E(x["url"])}">{lead}'
                f'<span>{E(x["title"])}<small>{E(x.get("source", ""))}</small></span></a>')
    items = "".join(one(x) for x in m)
    return f'<div class="medialist"><div class="ml-h">Videos, news &amp; awards</div>{items}</div>'


def earlier_html(e: dict) -> str:
    if not e.get("earlier"):
        return ""
    items = []
    for x in e["earlier"]:
        lk = f' <a href="{E(x["link"][1])}">{E(x["link"][0])}</a>' if x.get("link") else ""
        items.append(f'<li>{authors_html(x["authors"])}. {E(x["title"])}. '
                     f'<i>{E(x["venue"])}</i>, {x["year"]}.{lk}</li>')
    n = len(items)
    return (f'<details class="earlier"><summary>{n} earlier version{"s" if n > 1 else ""}</summary>'
            f'<ul>{"".join(items)}</ul></details>')


def ifbadge(e: dict) -> str:
    v = R.impact_factor(e)
    if v == "—":
        return '<span class="if none">—</span>'
    f = float(v)
    lvl = "hi" if f >= 5 else "mid" if f >= 3 else "lo"
    return f'<span class="if {lvl}" title="{E(R.IF_LABEL)}">IF {E(v)}</span>'


def card(e: dict) -> str:
    meta = " · ".join(x for x in [authors_html(e["authors"]) if e.get("authors") else ""] if x)
    approach = R.lookup(R.APPROACH, e["title"]) or ""
    chips = "".join(f'<span class="chip">{E(c.strip())}</span>' for c in approach.split("·") if c.strip())
    head = (f'<div class="c-top"><span class="kind k-{e["kind"]}">{KIND[e["kind"]]}</span>'
            f'<span class="yr">{e["year"]}</span>{ifbadge(e) if e["kind"] == "journal" else ""}</div>')
    summary = f'<p class="sum">{E(e["summary"])}</p>' if e.get("summary") else ""
    img = ""
    if e.get("image"):
        cls = "thumb cover" if e.get("cover") else "thumb"
        img = f'<div class="imgbox"><img class="{cls}" src="{E(e["image"])}" alt="{E(e["image_alt"])}" loading="lazy"></div>'
    body = (f'<div class="c-body">{head}<h4>{E(e["title"])}</h4>'
            f'<div class="venue">{E(short_venue(e))}</div>'
            f'{f"<div class=authors>{meta}</div>" if meta else ""}{summary}'
            f'<div class="chips">{chips}</div>'
            f'<div class="pills">{pills(all_links(e))}</div>{media_html(e)}{earlier_html(e)}</div>')
    size = "big" if e.get("image") else "small"
    return f'<article class="item {size}" data-tags="{" ".join(sorted(tags(e)))}">{img}{body}</article>'


def news_cell(e: dict) -> str:
    m = e.get("media") or []
    if not m:
        return "—"
    return " ".join(f'<a class="pill" href="{E(x["url"])}" title="{E(x["title"])}">{MEDIA_ICON.get(x["type"], "🔗")}</a>'
                    for x in m)


def table_html() -> str:
    rows = []
    for e in sorted(R.ENTRIES, key=lambda e: (-e["year"], e["kind"] != "journal", e["title"])):
        n = len(e.get("earlier", []))
        media_n = len(e.get("media") or [])
        search = " ".join([e["title"], e.get("authors", ""), e["venue"],
                           R.lookup(R.APPROACH, e["title"]) or ""]).lower()
        rows.append(
            f'<tr data-tags="{" ".join(sorted(tags(e)))}" data-q="{E(search)}">'
            f'<td class="y">{e["year"]}</td>'
            f'<td class="tt">{E(e["title"])}</td>'
            f'<td class="v">{E(short_venue(e))}</td>'
            f'<td>{ifbadge(e)}</td>'
            f'<td><span class="kind k-{e["kind"]}">{KIND[e["kind"]]}</span></td>'
            f'<td class="ap">{E(R.lookup(R.APPROACH, e["title"]) or "")}</td>'
            f'<td class="num">{n if n else "—"}</td>'
            f'<td class="num">{news_cell(e)}</td>'
            f'<td class="lk">{pills(all_links(e)) or "—"}</td></tr>')
    return ('<div class="tablewrap"><table class="overview"><thead><tr>'
            '<th>Year</th><th>Paper</th><th>Venue</th>'
            f'<th title="{E(R.IF_LABEL)}">IF*</th><th>Type</th><th>Approach</th>'
            '<th>Earlier</th><th>News</th><th>Links</th>'
            '</tr></thead><tbody>' + "".join(rows) + '</tbody></table></div>'
            f'<p class="note">* IF = {E(R.IF_LABEL)}. Conference papers and projects have no impact factor. Earlier = conference versions that led to the paper.</p>')


def counts() -> tuple[int, int]:
    j = sum(e["kind"] == "journal" for e in R.ENTRIES)
    c = sum(e["kind"] == "conference" for e in R.ENTRIES)
    c += sum(x.get("kind", "conference") == "conference" for e in R.ENTRIES for x in e.get("earlier", []))
    return j, c


def build() -> str:
    j, c = counts()
    pages = sum("page" in tags(e) for e in R.ENTRIES)
    media = sum(len(e.get("media") or []) for e in R.ENTRIES)
    sections = []
    for key, name in R.THEMES:
        items = sorted((e for e in R.ENTRIES if e["theme"] == key),
                       key=lambda e: (-e["year"], e["kind"] != "journal"))
        sections.append(f'<section class="theme" id="t-{key}"><h3>{E(name)}</h3><div class="grid">'
                        + "".join(card(e) for e in items) + "</div></section>")
    tpl = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
    out = (tpl.replace("{{SECTIONS}}", "\n".join(sections)).replace("{{TABLE}}", table_html())
              .replace("{{N_JOURNAL}}", str(j)).replace("{{N_CONF}}", str(c))
              .replace("{{N_PAGES}}", str(pages)).replace("{{N_MEDIA}}", str(media))
              .replace("{{TOPIC_NAV}}", "".join(f'<a class="tn" href="#t-{k}">{E(n.split(" ")[0])}</a>'
                                                for k, n in R.THEMES)))
    return out


if __name__ == "__main__":
    html_out = build()
    (ROOT / "index.html").write_text(html_out, encoding="utf-8", newline="\n")
    print("wrote index.html", len(html_out), "bytes;", "journal/conference =", counts())
    assert not re.search(r"first author|co-author", html_out, re.I), "role label leaked"
