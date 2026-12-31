#!/usr/bin/env python3
"""Validate all n8n workflow templates for schema, reliability, auth, security, and copy compliance."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / "workflows"
EXPECTED_COUNT = 7
ASYNC_VIDEO_FILES = {
    "01-seedance-2.5-async-video-pipeline.json",
    "02-kling-wan-ecommerce-i2v-batch.json",
    "05-minimax-h3-video-and-speech-2.8-voiceover.json",
}
FLAGSHIP_ASYNC_FILE = "07-product-photo-to-poster-video-cost-ledger.json"
PUBLIC_NO_AUTH_HTTP_URLS = {
    "https://api.getapi.pro/api/public/catalog",
    "={{ $json.video_url }}",
}
OFFICIAL_NODE_FILE = "06-official-node-banner-to-video-and-voiceover.json"
FORBIDDEN_TOKENS = (
    "\u6d77\u5916",  # banned regional phrasing
    "\u56fd\u5185",  # banned regional phrasing
    "\u74e6\u4f26\u897f\u4e9a",  # internal location token
    "\u2192",
    "\u2190",
    "\u2191",
    "\u2193",
    "\u2197",
)
ARROW_RE = re.compile(r"[\u2190-\u21FF\u2794-\u27BE]")
SECRET_RE = re.compile(r"sk-[A-Za-z0-9]{16,}")
ENV_RE = re.compile(r"\$env\b")
UTM_RE = re.compile(r"utm_", re.IGNORECASE)


def check_text_hygiene(label: str, text: str) -> None:
    for bad in FORBIDDEN_TOKENS:
        assert bad not in text, f"Forbidden token {bad!r} in {label}"
    assert not ARROW_RE.search(text), f"Unicode arrow found in {label}"
    assert not SECRET_RE.search(text), f"Potential leaked key in {label}"
    assert not UTM_RE.search(text), f"UTM parameter found in {label}"


def main() -> int:
    files = sorted(WORKFLOW_DIR.glob("*.json"))
    assert len(files) == EXPECTED_COUNT, f"Expected {EXPECTED_COUNT} workflows, found {len(files)}"

    for path in files:
        raw = path.read_text(encoding="utf-8")
        check_text_hygiene(path.name, raw)
        assert not ENV_RE.search(raw), f"Disallowed $env expression in {path.name}; use native credentials"

        wf = json.loads(raw)
        assert isinstance(wf.get("name"), str) and wf["name"].strip(), f"Missing workflow name in {path.name}"
        assert wf.get("settings", {}).get("executionOrder") == "v1", (
            f"settings.executionOrder must be 'v1' in {path.name}"
        )

        nodes = wf.get("nodes") or []
        conns = wf.get("connections") or {}
        ids = {n["id"] for n in nodes}
        names = {n["name"] for n in nodes}
        assert len(ids) == len(nodes), f"Duplicate node IDs in {path.name}"
        assert len(names) == len(nodes), f"Duplicate node names in {path.name}"
        assert len(nodes) >= 4, f"Too few nodes in {path.name}"

        positions = set()
        node_types = set()
        for node in nodes:
            ntype = node.get("type", "")
            node_types.add(ntype)
            if ntype != "n8n-nodes-base.stickyNote":
                pos = tuple(node.get("position", []))
                assert len(pos) == 2, f"Invalid position for {node['name']} in {path.name}"
                assert pos not in positions, f"Overlapping node position {pos} in {path.name}"
                positions.add(pos)

            if ntype == "n8n-nodes-base.httpRequest":
                params = node.get("parameters", {})
                url = str(params.get("url", ""))
                if url in PUBLIC_NO_AUTH_HTTP_URLS and params.get("authentication") == "none":
                    continue
                assert "https://api.getapi.pro/" in url, f"Unexpected HTTP URL in {path.name}: {url}"
                assert params.get("authentication") == "genericCredentialType", (
                    f"HTTP node {node['name']} in {path.name} must use genericCredentialType"
                )
                assert params.get("genericAuthType") == "httpHeaderAuth", (
                    f"HTTP node {node['name']} in {path.name} must use httpHeaderAuth"
                )
                assert "httpHeaderAuth" in (node.get("credentials") or {}), (
                    f"HTTP node {node['name']} in {path.name} missing httpHeaderAuth credential block"
                )

            if ntype == "n8n-nodes-getapi-pro.getApi":
                assert "getApi" in (node.get("credentials") or {}), (
                    f"GetAPI node {node['name']} in {path.name} missing getApi credential block"
                )

        assert "n8n-nodes-base.stickyNote" in node_types, f"Missing stickyNote setup guide in {path.name}"

        for src, outs in conns.items():
            assert src in names, f"Connection source missing node: {src} in {path.name}"
            for branch in outs.get("main", []):
                for edge in branch:
                    assert edge["node"] in names, f"Connection target missing node: {edge['node']} in {path.name}"

        if path.name in ASYNC_VIDEO_FILES:
            for req in ("n8n-nodes-base.wait", "n8n-nodes-base.switch", "n8n-nodes-base.stopAndError"):
                assert req in node_types, f"Async video workflow {path.name} missing {req}"
            assert "max_polls" in raw, f"Async video workflow {path.name} missing max_polls guard"

        if path.name == FLAGSHIP_ASYNC_FILE:
            for req in ("n8n-nodes-base.wait", "n8n-nodes-base.switch", "n8n-nodes-base.dataTable", "n8n-nodes-base.form"):
                assert req in node_types, f"Flagship workflow {path.name} missing {req}"
            assert "max_poll_attempts" in raw, f"Flagship workflow {path.name} missing max_poll_attempts guard"
            for billable in ("Render Hero Poster", "Submit Async Video Job"):
                bnode = next(n for n in nodes if n["name"] == billable)
                assert bnode.get("retryOnFail") is False, f"{billable} must disable retryOnFail"

        if path.name == OFFICIAL_NODE_FILE:
            assert "n8n-nodes-getapi-pro.getApi" in node_types, f"{path.name} must use official GetAPI node"
            assert "firstFrameBinaryProperty" in raw, f"{path.name} must demonstrate binary I2V chaining"

        print(f"[PASS] {path.name} ({len(nodes)} nodes)")

    for doc in list(ROOT.glob("README*.md")) + list(ROOT.glob("CHANGELOG.md")):
        txt = doc.read_text(encoding="utf-8")
        check_text_hygiene(doc.name, txt)
        assert not re.search(r"from\s+\$1|from\s+\$2|起充", txt), f"Stale top-up minimum phrasing in {doc.name}"

    print(f"\nValidated {len(files)} workflows and documentation cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
