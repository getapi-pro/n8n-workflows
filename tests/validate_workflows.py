#!/usr/bin/env python3
"""Validate all n8n workflow templates for schema, connectivity, security & copy compliance."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / "workflows"
FORBIDDEN = ("\u6d77\u5916", "\u56fd\u5185", "\u2192", "\u2190", "\u2191", "\u2193", "\u2197")
SECRET_PAT = re.compile(r"sk-[A-Za-z0-9]{16,}")


def main() -> int:
    files = sorted(WORKFLOW_DIR.glob("*.json"))
    if len(files) != 5:
        raise AssertionError(f"Expected 5 workflows, found {len(files)}")

    for path in files:
        raw = path.read_text(encoding="utf-8")
        for bad in FORBIDDEN:
            if bad in raw:
                raise AssertionError(f"Forbidden token {bad!r} in {path.name}")
        if SECRET_PAT.search(raw):
            raise AssertionError(f"Potential leaked key in {path.name}")

        wf = json.loads(raw)
        assert isinstance(wf.get("name"), str) and wf["name"], f"Missing workflow name in {path.name}"
        nodes = wf.get("nodes") or []
        conns = wf.get("connections") or {}
        names = {n["name"] for n in nodes}
        assert len(names) == len(nodes) and len(nodes) >= 3, f"Invalid nodes in {path.name}"

        for n in nodes:
            if n.get("type") == "n8n-nodes-base.httpRequest":
                url = n.get("parameters", {}).get("url", "")
                assert "https://api.getapi.pro/" in url, f"Unexpected HTTP URL in {path.name}: {url}"

        for src, outs in conns.items():
            assert src in names, f"Connection source missing node: {src} in {path.name}"
            for branch in outs.get("main", []):
                for edge in branch:
                    assert edge["node"] in names, f"Connection target missing node: {edge['node']} in {path.name}"

        print(f"[PASS] {path.name} ({len(nodes)} nodes)")

    for doc in ROOT.glob("README*.md"):
        txt = doc.read_text(encoding="utf-8")
        for bad in FORBIDDEN:
            assert bad not in txt, f"Forbidden token {bad!r} in {doc.name}"

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
