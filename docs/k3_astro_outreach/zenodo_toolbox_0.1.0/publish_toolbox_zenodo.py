#!/usr/bin/env python3
"""publish_toolbox_zenodo.py -- deposit k3-period-toolbox 0.1.0 (a NEW Zenodo record, software) in explicit steps.

  python3 publish_toolbox_zenodo.py --draft               create a draft, upload the archive, set the metadata
  python3 publish_toolbox_zenodo.py --inspect DRAFT_ID    print the draft as Zenodo holds it, compare the file md5 with the local archive
  python3 publish_toolbox_zenodo.py --publish DRAFT_ID    publish (irreversible: a Zenodo DOI cannot be withdrawn)
  python3 publish_toolbox_zenodo.py --discard DRAFT_ID    delete an unpublished draft

The archive is `git archive --format=zip --prefix=k3-period-toolbox-0.1.0/` of commit COMMIT of
https://github.com/xaviercallens/k3-period-toolbox; --draft refuses to upload unless its SHA-256 is ARCHIVE_SHA256.
Token: ~/.zenodo_token (never printed). Modelled on K3-DarkMatter scripts/publish_kk2_to_zenodo.py (2026-11-30).

Generated-by: Claude (Sonnet 5.5), 2026-12-10 | Verified-by: --inspect against the local archive | Reviewed-by: N
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "k3-period-toolbox-0.1.0.zip"
META = HERE / "k3-period-toolbox-0.1.0.zenodo.json"
COMMIT = "478507a62c779c0df0a4112667586727bbefa5b9"
ARCHIVE_SHA256 = "b31a0fd5567352bf8c0aa2be09df604b949fc63c73ebb22751161a700af2309a"
BASE = "https://zenodo.org/api"


def token():
    t = Path(os.path.expanduser("~/.zenodo_token")).read_text().strip().splitlines()[0]
    if "=" in t:
        t = t.split("=", 1)[1]
    return t.strip().strip('"').strip("'")


def request(url, method="GET", data=None, raw_body=None, tok=None):
    h = {"Accept": "application/json", "User-Agent": "zenodo-deposit-script/1.0", "Authorization": f"Bearer {tok}"}
    body = None
    if data is not None:
        body, h["Content-Type"] = json.dumps(data).encode(), "application/json"
    elif raw_body is not None:
        body, h["Content-Type"] = raw_body, "application/octet-stream"
    req = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            raw = resp.read()
            return (json.loads(raw.decode()) if raw and "json" in resp.headers.get("Content-Type", "") else raw), resp.status
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} on {method} {url}: {e.read().decode(errors='replace')[:800]}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--draft", action="store_true")
    g.add_argument("--inspect", type=int, metavar="DRAFT_ID")
    g.add_argument("--publish", type=int, metavar="DRAFT_ID")
    g.add_argument("--discard", type=int, metavar="DRAFT_ID")
    a = ap.parse_args(argv)
    tok = token()
    data = ARCHIVE.read_bytes()
    md5 = hashlib.md5(data).hexdigest()

    if a.draft:
        if hashlib.sha256(data).hexdigest() != ARCHIVE_SHA256:
            raise SystemExit("archive SHA-256 differs from ARCHIVE_SHA256: refusing to upload")
        meta = json.loads(META.read_text())
        meta.pop("_status", None)
        d, _ = request(f"{BASE}/deposit/depositions", "POST", {}, tok=tok)
        dep_id, bucket = d["id"], d["links"]["bucket"]
        print("draft created", dep_id)
        f, _ = request(f"{bucket}/{ARCHIVE.name}", "PUT", raw_body=data, tok=tok)
        print("uploaded", ARCHIVE.name, "checksum", f.get("checksum"), "| local md5", md5)
        request(f"{BASE}/deposit/depositions/{dep_id}", "PUT", {"metadata": meta}, tok=tok)
        print("metadata set. Next: --inspect", dep_id)
        return 0
    if a.inspect is not None:
        d, _ = request(f"{BASE}/deposit/depositions/{a.inspect}", tok=tok)
        m = d.get("metadata", {})
        print("id", d["id"], "| state", d.get("state"), "| submitted", d.get("submitted"))
        print("title:", m.get("title"))
        print("creators:", m.get("creators"))
        print("version:", m.get("version"), "| license:", m.get("license"), "| access:", m.get("access_right"), "| type:", m.get("upload_type"))
        print("reserved DOI:", (m.get("prereserve_doi") or {}).get("doi"))
        print("keywords:", m.get("keywords"))
        print("related:", m.get("related_identifiers"))
        print("description:", m.get("description"))
        print("notes:", m.get("notes"))
        files = d.get("files", [])
        for f in files:
            ck = (f.get("checksum") or "").replace("md5:", "")
            print(f"  file {f['filename']} {f['filesize']} bytes md5 {ck} {'== local' if ck == md5 else '!= LOCAL ' + md5}")
        ok = len(files) == 1 and files[0]["filename"] == ARCHIVE.name and (files[0].get("checksum") or "").replace("md5:", "") == md5
        print("INSPECT_OK" if ok else "INSPECT_MISMATCH")
        return 0 if ok else 1
    if a.publish is not None:
        res, _ = request(f"{BASE}/deposit/depositions/{a.publish}/actions/publish", "POST", {}, tok=tok)
        print("PUBLISHED record", res.get("record_id"), "DOI", res.get("doi"), "concept DOI", res.get("conceptdoi"))
        print("URL", res.get("links", {}).get("record_html") or res.get("links", {}).get("html"))
        return 0
    if a.discard is not None:
        request(f"{BASE}/deposit/depositions/{a.discard}", "DELETE", tok=tok)
        print("discarded draft", a.discard)
        return 0


if __name__ == "__main__":
    sys.exit(main())
