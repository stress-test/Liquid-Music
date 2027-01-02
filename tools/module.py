"""Build the Mochy module or compare its source to the published archive."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "module"
MODULES = {
    "cadenza": (SOURCE, "nhatne_cadenza_drip", "Cadenza-Drip"),
    "luma": (ROOT / "luma", "nhatne_luma", "Luma"),
}
# Stable metadata, matching the first source release, Cadenza Drip 3.0.0.
ZIP_TIME = (2027, 1, 2, 12, 0, 0)
FORMATS = {"images": {".webp", ".png"}, "shaders": {".agsl"}, "fonts": {".ttf"}}


def unique(items, field):
    index = {}
    for item in items:
        key = item[field]
        if not key or key in index:
            raise ValueError(f"Empty or duplicate {field}: {key!r}")
        index[key] = item
    return index


def source_files(source):
    """Only package module resources. Never include symlinks or editor files."""
    files = {}
    if source.is_symlink():
        raise ValueError("The source directory must not be a symlink")
    for path in sorted(source.rglob("*")):
        name = path.relative_to(source).as_posix()
        if path.is_symlink():
            raise ValueError(f"Symlink: {name}")
        if path.is_dir() or path.name in {".DS_Store", "Thumbs.db"}:
            continue
        if name not in {"manifest.json", "fonts/OFL.txt", "images/LICENSE.txt"}:
            kind = path.relative_to(source).parts[0]
            if path.suffix not in FORMATS.get(kind, set()):
                raise ValueError(f"Unexpected file: {name}")
        files[name] = path.read_bytes()
        if not files[name]:
            raise ValueError(f"Empty file: {name}")
    for required in ("manifest.json", "fonts/OFL.txt"):
        if required not in files:
            raise ValueError(f"Missing {required}")
    # Keep the editable manifest readable, and ship compact UTF-8 as in Drip 3.0.0.
    manifest = json.loads(files["manifest.json"])
    files["manifest.json"] = json.dumps(
        manifest, ensure_ascii=False, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")
    return files


def validate(files, module="cadenza"):
    _, expected_id, prefix = MODULES[module]
    if len(files) > 200 or len(files["manifest.json"]) > 256 * 1024:
        raise ValueError("ZIP exceeds Mochy manifest or file limits")
    data = json.loads(files["manifest.json"])
    if data["id"] != expected_id:
        raise ValueError("Unexpected module ID")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", data["version"]):
        raise ValueError("Expected a numeric major.minor.patch version")
    pages = unique(data["pages"], "id")
    settings = unique(data["settings"], "key")
    options = {}
    for key, spec in settings.items():
        if spec["type"] == "select":
            options[key] = unique(spec["options"], "value")
            if spec["default"] not in options[key]:
                raise ValueError(f"Invalid default for {key}")

    def check(node):
        if isinstance(node, list):
            for item in node:
                check(item)
        elif isinstance(node, dict):
            if "page" in node and node["page"] not in pages:
                raise ValueError(f"Unknown page: {node['page']}")
            when = node.get("when", "").lstrip("!")
            if when and not when.startswith("@"):
                key, equal, value = when.replace("!=", "=", 1).partition("=")
                if key not in settings or (equal and value not in options.get(key, {})):
                    raise ValueError(f"Invalid condition: {when}")
            for value in node.values():
                check(value)
        elif isinstance(node, str):
            if node.startswith(("images/", "fonts/", "shaders/")) and node not in files:
                raise ValueError(f"Missing asset: {node}")
            if node.startswith("$") and node[1:].split("|")[0] not in settings:
                raise ValueError(f"Unknown setting: {node}")

    check(data)
    print(f"{data['name']} {data['version']} / {len(pages)} pages / "
          f"{len(settings)} settings / {len(files)} files")
    return f"{prefix}-{data['version']}-NhatNe.mochyymodule.zip"


def pack(files, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w") as archive:
        # The released 3.0.0 archive appended the sleeve shader last.
        order = sorted(files, key=lambda n: (n != "manifest.json", n == "shaders/jacket.agsl", n))
        for name in order:
            entry = ZipInfo(name, ZIP_TIME)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, files[name], compress_type=ZIP_DEFLATED, compresslevel=9)


def compare(files, target):
    # Compression output can vary between zlib versions. Compare every entry.
    with ZipFile(target) as archive:
        if sorted(archive.namelist()) != sorted(files):
            raise ValueError(f"Unexpected, duplicate or missing entries in {target.name}")
        for name, value in files.items():
            if archive.read(name) != value:
                raise ValueError(f"{target.name} differs from source: {name}")


def verify_releases(root):
    expected = {}
    for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in expected:
            raise ValueError(f"Duplicate checksum: {name}")
        expected[name] = digest
    actual = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
              for p in root.glob("*.mochyymodule.zip")}
    for name in sorted(expected.keys() | actual.keys()):
        if expected.get(name) != actual.get(name):
            raise ValueError(f"Missing file or SHA-256 mismatch: {name}")
    print(f"SHA-256 OK for {len(actual)} releases")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "build", "verify"])
    parser.add_argument("--module", choices=MODULES, default="cadenza")
    args = parser.parse_args()
    files = source_files(MODULES[args.module][0])
    name = validate(files, args.module)
    if args.command == "build":
        output = ROOT / "dist" / name
        pack(files, output)
        compare(files, output)
        print(f"{hashlib.sha256(output.read_bytes()).hexdigest()}  dist/{name}")
    elif args.command == "verify":
        verify_releases(ROOT)
        compare(files, ROOT / name)
        print(f"Source matches {name}")


if __name__ == "__main__":
    try:
        main()
    except (BadZipFile, OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"Error: {error}")
