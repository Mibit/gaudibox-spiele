"""Baut die Release-Dateien: ein ZIP pro Spiel und katalog.json.

    python tools/katalog.py --version 1.2.0 --out dist
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PFLICHT = {"id", "name", "version", "alter", "icon", "beschreibung"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")


def pruefe(ordner: Path) -> dict:
    meta = json.loads((ordner / "spiel.json").read_text(encoding="utf-8"))
    fehlt = PFLICHT - meta.keys()
    if fehlt:
        sys.exit(f"{ordner.name}: spiel.json fehlt {sorted(fehlt)}")
    if meta["id"] != ordner.name:
        sys.exit(f"{ordner.name}: id muss dem Ordnernamen entsprechen")
    if not SEMVER.match(meta["version"]):
        sys.exit(f"{ordner.name}: version muss x.y.z sein")
    if not (ordner / "index.html").exists():
        sys.exit(f"{ordner.name}: index.html fehlt")
    return meta


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True, help="Version des Spiele-Releases (ohne v)")
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    version = args.version.lstrip("v")
    if not SEMVER.match(version):
        sys.exit("--version muss x.y.z sein")

    args.out.mkdir(parents=True, exist_ok=True)
    spiele = []
    for ordner in sorted(p for p in (ROOT / "spiele").iterdir() if p.is_dir()):
        meta = pruefe(ordner)
        datei = f"{meta['id']}-{meta['version']}.zip"
        ziel = args.out / datei
        with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in sorted(ordner.rglob("*")):
                if f.is_file():
                    zf.write(f, f.relative_to(ordner).as_posix())
        meta.update(datei=datei, sha256=hashlib.sha256(ziel.read_bytes()).hexdigest(), groesse=ziel.stat().st_size)
        spiele.append(meta)
        print(f"  {meta['id']} {meta['version']} -> {datei}")

    katalog = {"format": 1, "version": version, "spiele": spiele}
    (args.out / "katalog.json").write_text(json.dumps(katalog, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"katalog.json mit {len(spiele)} Spiel(en), Version {version}")


if __name__ == "__main__":
    main()
