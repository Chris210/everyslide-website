"""Notify IndexNow of published EverySlide HTML changes."""
import concurrent.futures
import json
import os
import pathlib
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

HOST = "everyslide.co.uk"
BASE = f"https://{HOST}"
KEY = "36bb2262cb875b2c993101e1f5d53eed"
KEY_FILE = f"{KEY}.txt"
KEY_URL = f"{BASE}/{KEY_FILE}"
ENDPOINT = "https://api.indexnow.org/indexnow"
ROOT = pathlib.Path(__file__).resolve().parents[2]

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def sitemap_urls(contents):
    tree = ET.fromstring(contents)
    urls = {el.text for el in tree.findall(".//{*}loc") if el.text}
    for url in urls:
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme != "https" or parsed.netloc != HOST or parsed.query or parsed.fragment:
            raise ValueError(f"Unexpected sitemap URL: {url}")
    return urls

def page_path(url):
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path).lstrip("/")
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path

def select_pages(before, submit_all):
    current = sitemap_urls((ROOT / "sitemap.xml").read_bytes())
    if submit_all:
        return {url: page_path(url) for url in sorted(current)}
    if not re.fullmatch(r"[0-9a-f]{40}", before or "") or before == "0" * 40:
        raise ValueError("Missing previous commit; explicitly request initial submission")
    # A newly added verification key is the initial submission.
    if subprocess.run(["git", "cat-file", "-e", f"{before}:{KEY_FILE}"], cwd=ROOT,
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        return {url: page_path(url) for url in sorted(current)}
    previous = sitemap_urls(git("show", f"{before}:sitemap.xml"))
    changed = set(git("diff", "--name-only", "--no-renames", "-z", before, "HEAD", "--").decode().split("\0"))
    selected = {url: page_path(url) for url in sorted(current) if url not in previous or page_path(url) in changed}
    for url in sorted(previous - current):
        # Include removed pages only when the underlying HTML was deleted.
        if not (ROOT / page_path(url)).is_file():
            selected[url] = None
    return selected

def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "EverySlide-IndexNow/1.0", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.status, response.read()

def published(item):
    url, path = item
    try:
        status, contents = fetch(url)
        return path is not None and status == 200 and contents == (ROOT / path).read_bytes()
    except urllib.error.HTTPError as exc:
        return path is None and exc.code in (404, 410)
    except (OSError, urllib.error.URLError):
        return False

def wait_for_pages(pages):
    # Branch-based GitHub Pages publishes in a separate workflow. Wait for the
    # actual live key and content instead of notifying engines prematurely.
    deadline = time.monotonic() + 480
    pending = list(pages.items())
    while time.monotonic() < deadline:
        try:
            status, body = fetch(KEY_URL)
            ready = status == 200 and body.decode("utf-8").strip() == KEY
        except (OSError, UnicodeError):
            ready = False
        if ready:
            with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
                pending = [item for item, ok in zip(pending, pool.map(published, pending)) if not ok]
            if not pending:
                return
        print(f"Waiting for live deployment; {len(pending)} pages pending", flush=True)
        time.sleep(15)
    raise RuntimeError("Live deployment did not match the commit; no URLs were submitted")

def submit(pages):
    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": list(pages)}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json; charset=utf-8",
                                          "User-Agent": "EverySlide-IndexNow/1.0"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as response:
        if response.status not in (200, 202):
            raise RuntimeError(f"Unexpected IndexNow response: {response.status}")
        state = "accepted" if response.status == 200 else "received; key validation pending"
        print(f"IndexNow HTTP {response.status}: {len(pages)} URLs {state}. This does not guarantee indexing.")

def main():
    if os.environ.get("EVENT_NAME") == "workflow_dispatch":
        if os.environ.get("SUBMIT_ALL") != "true":
            raise ValueError("Manual full submission must be explicitly enabled")
        pages = select_pages("", True)
    else:
        pages = select_pages(os.environ.get("BEFORE_SHA"), False)
    if not pages:
        print("No new, changed, or deleted canonical HTML pages; skipping IndexNow.")
        return
    wait_for_pages(pages)
    submit(pages)

if __name__ == "__main__":
    main()
