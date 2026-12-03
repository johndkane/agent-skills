#!/usr/bin/env python3
"""Zero-dependency meme template lookup against Imgflip and Memegen.link.

Queries live public endpoints (no API key required), ranks templates against
a natural-language query, deduplicates by normalized name, and outputs JSON.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from typing import Any

IMGFLIP_URL = "https://api.imgflip.com/get_memes"
MEMEGEN_URL = "https://api.memegen.link/templates/"
USER_AGENT = "meme-finder-skill/1.0"
TIMEOUT_SECS = 12


def fetch_json(url: str) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT_SECS) as resp:
        return json.loads(resp.read().decode("utf-8"))


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 1]


def normalize_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", name.lower())


def score_candidate(query: str, q_tokens: list[str], name: str, keywords: list[str]) -> float:
    name_l = name.lower()
    query_l = query.lower().strip()
    haystack = " ".join([name_l, *[k.lower() for k in keywords]])
    h_tokens = set(tokenize(haystack))

    score = 0.0
    if query_l and query_l in name_l:
        score += 10.0
    if q_tokens:
        overlap = sum(1 for t in q_tokens if t in h_tokens)
        partial = sum(1 for t in q_tokens if any(t in ht for ht in h_tokens))
        score += overlap * 3.0 + (partial - overlap) * 1.2
        score += (overlap / len(q_tokens)) * 2.0
    return round(score, 2)


def load_imgflip() -> tuple[list[dict[str, Any]], str | None]:
    try:
        data = fetch_json(IMGFLIP_URL)
        memes = data.get("data", {}).get("memes", []) if data.get("success") else []
        results = []
        for m in memes:
            name = m.get("name", "").strip()
            url = m.get("url", "").strip()
            if not name or not url:
                continue
            slug = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-")
            meme_id = str(m.get("id", "")).strip()
            source_url = (
                f"https://imgflip.com/memetemplate/{meme_id}/{slug}"
                if meme_id
                else "https://imgflip.com/memetemplates"
            )
            results.append({
                "name": name,
                "image_url": url,
                "source_url": source_url,
                "provider": "imgflip",
                "keywords": [],
            })
        return results, None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return [], f"imgflip: {exc}"


def load_memegen() -> tuple[list[dict[str, Any]], str | None]:
    try:
        data = fetch_json(MEMEGEN_URL)
        results = []
        for m in data if isinstance(data, list) else []:
            name = m.get("name", "").strip()
            blank = m.get("blank", "").strip()
            if not name or not blank:
                continue
            source = (m.get("source") or "").strip() or "https://memegen.link/"
            results.append({
                "name": name,
                "image_url": blank,
                "source_url": source,
                "provider": "memegen",
                "keywords": m.get("keywords") or [],
            })
        return results, None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        return [], f"memegen: {exc}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Search live free meme template registries.")
    parser.add_argument("query", help="Keywords or meme template description")
    parser.add_argument("--limit", type=int, default=8, help="Max results to return (default: 8)")
    args = parser.parse_args()

    imgflip_items, imgflip_err = load_imgflip()
    memegen_items, memegen_err = load_memegen()

    errors = [e for e in (imgflip_err, memegen_err) if e]
    combined = imgflip_items + memegen_items
    if not combined:
        print(json.dumps({"query": args.query, "matches": [], "errors": errors}, indent=2))
        return 1

    q_tokens = tokenize(args.query)
    scored: list[dict[str, Any]] = []
    for item in combined:
        s = score_candidate(args.query, q_tokens, item["name"], item["keywords"])
        if s > 0:
            scored.append({**item, "score": s})

    scored.sort(key=lambda x: (-x["score"], x["provider"] != "imgflip", x["name"]))

    deduped: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in scored:
        key = normalize_name(item["name"])
        if key in seen:
            continue
        seen.add(key)
        deduped.append({
            "name": item["name"],
            "image_url": item["image_url"],
            "source_url": item["source_url"],
            "provider": item["provider"],
            "score": item["score"],
        })
        if len(deduped) >= max(1, args.limit):
            break

    output = {
        "query": args.query,
        "matches": deduped,
        "errors": errors,
    }
    print(json.dumps(output, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
