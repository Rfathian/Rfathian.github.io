"""Build the GitHub profile README (repo Rfathian/Rfathian) from tools/research.py.

    python tools/build_profile.py ../profile/README.md
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from research import ENTRIES, ME, THEMES  # noqa: E402

HEAD = """### Ramin Fathian

Wearable sensors and machine learning for human movement, rehabilitation, sport and healthcare.
PhD candidate at the University of Alberta (Neuromuscular Control & Biomechanics Lab).

**Research, with images and filters: [rfathian.github.io](https://rfathian.github.io/)** · [Website](https://www.raminfathian.com) · [Google Scholar](https://scholar.google.com/citations?user=jAjtxlgAAAAJ) · [ORCID](https://orcid.org/0000-0003-3157-7315) · [LinkedIn](https://www.linkedin.com/in/rfathian/)
"""


def bold_me(a: str) -> str:
    return a.replace(ME, f"**{ME}**")


def main() -> None:
    out = [HEAD]
    for key, name in THEMES:
        items = sorted((e for e in ENTRIES if e["theme"] == key),
                       key=lambda e: (-e["year"], e["kind"] != "journal"))
        out.append(f"\n#### {name}\n")
        for e in items:
            links = " · ".join(f"[{lbl}]({u})" for lbl, u in e.get("links", []))
            who = f"{bold_me(e['authors'])}. " if e.get("authors") else ""
            line = f"- **{e['title']}**  \n  {who}*{e['venue']}*, {e['year']}."
            if links:
                line += f" {links}"
            out.append(line)
            if e.get("earlier"):
                n = len(e["earlier"])
                out.append(f"  <details><summary>Earlier version{'s' if n > 1 else ''} ({n})</summary>\n")
                for x in e["earlier"]:
                    lk = f" [{x['link'][0]}]({x['link'][1]})" if x.get("link") else ""
                    out.append(f"  - {bold_me(x['authors'])}. {x['title']}. *{x['venue']}*, {x['year']}.{lk}")
                out.append("\n  </details>")
    text = "\n".join(out) + "\n"
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(text, encoding="utf-8", newline="\n")
    else:
        sys.stdout.buffer.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()
