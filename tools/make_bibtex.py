#!/usr/bin/env python3
"""Regenerate robotics-briefing.bib from data/*.json + arXiv metadata.

Citation keys match briefing card ids. Real titles/authors come from the
arXiv API; Korean card title, cluster and tags stay in note/keywords.
Fails (non-zero, no file written) if any paper's metadata is missing.
"""
import glob
import json
import os
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def load_papers():
    papers = []
    for path in sorted(glob.glob(os.path.join(ROOT, "data", "2*.json")), reverse=True):
        with open(path, encoding="utf-8") as f:
            papers.extend(json.load(f)["papers"])
    return papers


def fetch_arxiv(ids):
    meta = {}
    for i in range(0, len(ids), 50):
        chunk = ids[i : i + 50]
        url = "https://export.arxiv.org/api/query?id_list=" + ",".join(chunk) + "&max_results=50"
        req = urllib.request.Request(url, headers={"User-Agent": "robotics-paper-briefing bibtex"})
        with urllib.request.urlopen(req, timeout=60) as r:
            root = ET.fromstring(r.read())
        for entry in root.findall("a:entry", NS):
            arxiv_id = entry.findtext("a:id", "", NS).rsplit("/", 1)[-1]
            arxiv_id = re.sub(r"v\d+$", "", arxiv_id)
            title = " ".join(entry.findtext("a:title", "", NS).split())
            authors = [a.findtext("a:name", "", NS) for a in entry.findall("a:author", NS)]
            cat = entry.find("arxiv:primary_category", NS)
            meta[arxiv_id] = {
                "title": title,
                "authors": authors,
                "primaryClass": cat.get("term") if cat is not None else "cs.RO",
            }
        if i + 50 < len(ids):
            time.sleep(3)  # arXiv API courtesy delay
    return meta


def esc(s):
    return s.replace("{", "").replace("}", "")


def main():
    papers = load_papers()
    meta = fetch_arxiv([p["arxiv"] for p in papers])
    missing = [p["arxiv"] for p in papers if p["arxiv"] not in meta]
    if missing:
        print(f"missing arXiv metadata: {missing}", file=sys.stderr)
        return 1
    lines = [
        f"% Robotics paper briefing archive — {len(papers)} papers, generated {date.today().isoformat()}",
        "% Citation keys match the briefing card ids. Titles/authors from arXiv metadata.",
        "% Korean card title, cluster and tags are kept in the note/keywords fields.",
        "",
    ]
    for p in papers:
        m = meta[p["arxiv"]]
        lines.append(f"@misc{{{p['id']},")
        lines.append(f"  title = {{{esc(m['title'])}}},")
        lines.append(f"  author = {{{' and '.join(esc(a) for a in m['authors'])}}},")
        lines.append(f"  year = {{{p['date'][:4]}}},")
        lines.append(f"  eprint = {{{p['arxiv']}}},")
        lines.append("  archivePrefix = {arXiv},")
        lines.append(f"  primaryClass = {{{m['primaryClass']}}},")
        lines.append(f"  url = {{https://arxiv.org/abs/{p['arxiv']}}},")
        if p.get("project"):
            lines.append(f"  howpublished = {{\\url{{{p['project']}}}}},")
        lines.append(f"  keywords = {{{', '.join([p['cluster']] + p.get('tags', []))}}},")
        lines.append(
            f"  note = {{Briefing card: {esc(p['title'])} | cluster: {p['cluster']} "
            f"| arXiv submitted {p['date']}}},"
        )
        lines.append("}")
        lines.append("")
    out = os.path.join(ROOT, "robotics-briefing.bib")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"wrote {out}: {len(papers)} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
