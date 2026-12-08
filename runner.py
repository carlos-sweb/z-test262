#!/usr/bin/env python3
"""Test262 runner for the z-* engine (z-run binary).

No dependencies: the YAML frontmatter is parsed with regexes for the
fields that matter (negative, flags, features, includes). One fresh
z-run process per test, under timeout. Harness includes are cached per
combination and passed via `--preload`, while the test file itself runs
directly from its real directory (`--module` or `--script`) so relative
module fixtures and raw line terminators (`\\r`/`\\r\\n`) are preserved.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from multiprocessing import Pool

FRONTMATTER = re.compile(r"/\*---(.*?)---\*/", re.S)


def parse_meta(src):
    m = FRONTMATTER.search(src)
    meta = {"flags": [], "features": [], "includes": [], "negative": None}
    if not m:
        return meta
    y = m.group(1).replace("\r\n", "\n").replace("\r", "\n")
    fm = re.search(r"^\s*flags:\s*\[(.*?)\]", y, re.M)
    if fm:
        meta["flags"] = [f.strip() for f in fm.group(1).split(",") if f.strip()]
    ft = re.search(r"^\s*features:\s*\[(.*?)\]", y, re.M)
    if ft:
        meta["features"] = [f.strip() for f in ft.group(1).split(",") if f.strip()]
    inc = re.search(r"^\s*includes:\s*\[(.*?)\]", y, re.M)
    if inc:
        meta["includes"] = [f.strip() for f in inc.group(1).split(",") if f.strip()]
    else:
        inc2 = re.search(r"^\s*includes:\s*\n((?:\s*-\s*\S+\n?)+)", y, re.M)
        if inc2:
            meta["includes"] = re.findall(r"-\s*(\S+)", inc2.group(1))
    neg = re.search(r"^\s*negative:", y, re.M)
    if neg:
        phase = re.search(r"phase:\s*(\S+)", y)
        typ = re.search(r"type:\s*(\S+)", y)
        meta["negative"] = {
            "phase": phase.group(1) if phase else "",
            "type": typ.group(1) if typ else "",
        }
    return meta


def ensure_harness(harness_dir, cache_dir, includes):
    key = "\n".join(includes)
    digest = hashlib.sha1(key.encode("utf-8")).hexdigest()[:16]
    dest = os.path.join(cache_dir, f"h_{digest}.js")
    if os.path.exists(dest):
        return dest, None
    parts = []
    for h in includes:
        try:
            with open(os.path.join(harness_dir, h), encoding="utf-8", newline="") as fh:
                parts.append(fh.read())
        except FileNotFoundError:
            return None, h
    fd, tmp = tempfile.mkstemp(prefix=".h_", suffix=".js", dir=cache_dir)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as tf:
            tf.write("\n".join(parts))
        os.replace(tmp, dest)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return dest, None


def run_one(job):
    path, suite, zrun, timeout_s, cache_dir = job
    rel = os.path.relpath(path, suite)
    try:
        with open(path, encoding="utf-8", newline="") as fh:
            src = fh.read()
    except Exception as e:
        return {"path": rel, "result": "ERROR", "reason": f"read: {e}", "features": []}
    meta = parse_meta(src)
    flags = meta["flags"]

    if "noStrict" in flags:
        # sloppy-only semantics: the engine is always-strict BY DESIGN
        return {"path": rel, "result": "SKIP", "reason": "noStrict (always-strict by design)", "features": meta["features"]}
    if "CanBlockIsFalse" in flags:
        return {"path": rel, "result": "SKIP", "reason": "agent flag", "features": meta["features"]}

    cmd = [zrun]
    if "raw" not in flags:
        harness_dir = os.path.join(suite, "harness")
        includes = ["sta.js", "assert.js"] + meta["includes"] + (["doneprintHandle.js"] if "async" in flags else [])
        harness_path, missing = ensure_harness(harness_dir, cache_dir, includes)
        if missing is not None:
            return {"path": rel, "result": "SKIP", "reason": f"missing harness include {missing}", "features": meta["features"]}
        cmd.extend(["--preload", harness_path])

    cmd.append("--module" if "module" in flags else "--script")
    cmd.append(path)

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s, errors="replace")
        exit_code = proc.returncode
        out, err = proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return {"path": rel, "result": "TIMEOUT", "reason": "", "features": meta["features"]}

    if exit_code < 0 or exit_code > 1:
        return {"path": rel, "result": "CRASH", "reason": f"exit {exit_code}: {err.strip()[:160]}", "features": meta["features"]}

    if meta["negative"]:
        if exit_code != 0:
            return {"path": rel, "result": "PASS", "reason": "negative", "features": meta["features"]}
        return {"path": rel, "result": "FAIL", "reason": f"expected {meta['negative']['type']} ({meta['negative']['phase']}), got success", "features": meta["features"]}

    if "async" in flags:
        if "Test262:AsyncTestComplete" in out:
            return {"path": rel, "result": "PASS", "reason": "", "features": meta["features"]}
        return {"path": rel, "result": "FAIL", "reason": f"async incomplete: {err.strip()[:160] or out.strip()[:160]}", "features": meta["features"]}

    if exit_code == 0:
        return {"path": rel, "result": "PASS", "reason": "", "features": meta["features"]}
    return {"path": rel, "result": "FAIL", "reason": err.strip()[:200], "features": meta["features"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", default="/home/sweb/test262")
    ap.add_argument("--zrun", default="/home/sweb/z-run/zig-out/bin/z-run")
    ap.add_argument("--out", default="results.jsonl")
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--timeout", type=float, default=5.0)
    ap.add_argument("dirs", nargs="+", help="test dirs relative to the suite, e.g. test/language")
    args = ap.parse_args()

    files = []
    for d in args.dirs:
        for root, _, names in os.walk(os.path.join(args.suite, d)):
            for n in sorted(names):
                if n.endswith(".js") and not n.endswith("_FIXTURE.js"):
                    files.append(os.path.join(root, n))
    print(f"{len(files)} tests", file=sys.stderr)

    cache_dir = tempfile.mkdtemp(prefix="ztest262_harness_")
    try:
        jobs = [(f, args.suite, args.zrun, args.timeout, cache_dir) for f in files]
        done = 0
        with open(args.out, "w", encoding="utf-8") as out, Pool(args.jobs) as pool:
            for res in pool.imap_unordered(run_one, jobs, chunksize=32):
                out.write(json.dumps(res) + "\n")
                done += 1
                if done % 2000 == 0:
                    print(f"{done}/{len(files)}", file=sys.stderr)
        print("done", file=sys.stderr)
    finally:
        shutil.rmtree(cache_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
