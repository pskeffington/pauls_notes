"""Capture public GitHub Markdown math pages through ChromeDriver in CI."""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def request_json(url, payload=None, method=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    request = Request(url, data=data, method=method, headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=60) as response:
            body = response.read()
    except (HTTPError, URLError) as exc:
        raise RuntimeError(f"WebDriver request failed: {method or 'GET'} {url}: {exc}") from exc
    return json.loads(body) if body else {}


def value(response):
    result = response.get("value")
    if isinstance(result, dict) and "error" in result:
        raise RuntimeError(f"WebDriver {result['error']}: {result.get('message', '')}")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--ref", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "docs/math-render-acceptance.json").read_text())
    args.output.mkdir(parents=True, exist_ok=True)
    driver = os.environ.get("CHROMEDRIVER_URL", "http://127.0.0.1:9515").rstrip("/")
    session = value(request_json(driver + "/session", {
        "capabilities": {"alwaysMatch": {
            "browserName": "chrome",
            "goog:chromeOptions": {"args": ["--headless=new", "--window-size=1440,1200", "--force-device-scale-factor=1"]},
        }}
    }))
    session_id = session["sessionId"]
    base = f"{driver}/session/{session_id}"
    report = {"repo": args.repo, "ref": args.ref, "pages": []}
    try:
        for record in manifest["math_documents"]:
            source = (root / record["path"]).resolve()
            if not source.is_relative_to(root) or hashlib.sha256(source.read_bytes()).hexdigest() != record["source_sha256"]:
                raise RuntimeError(f"Source hash mismatch for {record['path']}")
            url = f"https://github.com/{args.repo}/blob/{args.ref}/{record['path']}"
            value(request_json(base + "/url", {"url": url}, "POST"))

            deadline = time.monotonic() + 60
            state = None
            while time.monotonic() < deadline:
                state = value(request_json(base + "/execute/sync", {
                    "script": "return {ready: document.readyState, count: document.querySelectorAll('.markdown-body math-renderer').length};",
                    "args": [],
                }))
                if state and state["ready"] == "complete" and state["count"] == record["mathml_nodes"]:
                    break
                time.sleep(1)
            if not state or state["ready"] != "complete" or state["count"] != record["mathml_nodes"]:
                raise RuntimeError(f"GitHub math-renderer mismatch for {record['path']}: expected {record['mathml_nodes']} expressions, got {state}")

            visible = value(request_json(base + "/execute/sync", {
                "script": "return [...document.querySelectorAll('.markdown-body math-renderer')].filter(e => e.getClientRects().length).length;",
                "args": [],
            }))
            if visible != record["mathml_nodes"]:
                raise RuntimeError(f"Hidden GitHub math-renderer elements in {record['path']}: {visible}/{record['mathml_nodes']} visible")

            metrics = value(request_json(base + "/execute/sync", {
                "script": "return {height: document.documentElement.scrollHeight, viewport: window.innerHeight};",
                "args": [],
            }))
            step = max(400, metrics["viewport"] - 180)
            y = 0
            segment = 0
            while True:
                value(request_json(base + "/execute/sync", {"script": "window.scrollTo(0, arguments[0]); return window.scrollY;", "args": [y]}))
                time.sleep(0.4)
                shot = value(request_json(base + "/screenshot"))
                file_name = f"{Path(record['path']).stem}-{segment:03d}.png"
                (args.output / file_name).write_bytes(base64.b64decode(shot))
                segment += 1
                if y + metrics["viewport"] >= metrics["height"]:
                    break
                y += step
            report["pages"].append({"path": record["path"], "url": url,
                                    "expected_expressions": record["mathml_nodes"],
                                    "observed_github_math_renderers": state["count"], "visible_renderers": visible,
                                    "segments": segment})
            print(f"Captured {record['path']}: {visible} GitHub math-renderer elements, {segment} segments")
    finally:
        request_json(base, method="DELETE")

    report["status"] = "captured_pending_human_visual_inspection"
    (args.output / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"Captured {len(report['pages'])} pages")


if __name__ == "__main__":
    main()
