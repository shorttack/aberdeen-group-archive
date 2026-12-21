#!/usr/local/bin/python3
"""move_florida_captures_to_restricted_v1.py — move the FLORIDA press and mirror retention captures out of the public
repo's git-ignored FLORIDA/PDFs/{press,mirrors}/ into the private repo shorttack/kastner-restricted-sources
(florida/press-captures/, florida/mirror-captures/).

Dry-run by default. With --commit:
  1. copy each tree into the restricted clone (no overwrite of existing files);
  2. verify the SHA-256 of every copied file against the original;
  3. only if every file verifies, move the original folder to the Trash (timestamped name);
  4. leave a symlink at the old path so the capture scripts and manifests (capture_dir) still resolve.
Does not git-commit; that is a separate, explicit step in the restricted repo.
"""
import argparse, datetime as dt, hashlib, os, pathlib, shutil, sys
PUB = pathlib.Path.home() / "Desktop/Archive/aberdeen-group-archive/FLORIDA/PDFs"
RES = pathlib.Path.home() / "Desktop/Archive_legacy_2026_May/kastner-restricted-sources"
PAIRS = [("press", "florida/press-captures"), ("mirrors", "florida/mirror-captures")]
TRASH = pathlib.Path.home() / ".Trash"

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); a = ap.parse_args()
    assert (RES / ".git").exists(), f"restricted clone not found at {RES}"
    for src_name, dst_rel in PAIRS:
        src, dst = PUB / src_name, RES / dst_rel
        if src.is_symlink(): print(f"{src_name}: already moved (symlink -> {os.readlink(src)})"); continue
        files = [p for p in src.rglob("*") if p.is_file()]
        size = sum(p.stat().st_size for p in files)
        print(f"{src_name}: {len(files)} files, {size/1e6:.1f} MB -> {dst}")
        if not a.commit: continue
        clash = [p for p in files if (dst / p.relative_to(src)).exists()]
        assert not clash, f"refusing to overwrite {len(clash)} existing files, e.g. {clash[0]}"
        for p in files:
            q = dst / p.relative_to(src); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q)
        bad = [p for p in files if sha(p) != sha(dst / p.relative_to(src))]
        assert not bad, f"{len(bad)} files failed verification; originals left in place"
        print(f"  verified {len(files)} files")
        ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        shutil.move(str(src), str(TRASH / f"FLORIDA-PDFs-{src_name}-moved-to-restricted-{ts}"))
        src.symlink_to(dst, target_is_directory=True)
        print(f"  original moved to Trash; symlink {src} -> {dst}")
    if not a.commit: print("dry run; --commit to move")

if __name__ == "__main__": main()
