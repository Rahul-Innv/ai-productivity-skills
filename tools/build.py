#!/usr/bin/env python3
"""Build and check independently usable Agent Skills and conversation copies."""

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import tempfile
from urllib.parse import unquote, urlsplit
import zipfile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "downloads"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LINK = re.compile(r"\[([^\]\n]+)\]\(([^\s)]+)\)")
REQUIRED = {"SKILL.md", "references/practice.md", "references/evidence.md", "LICENSE"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse_entry(slug, document):
    # The Fieldbook uses a deliberately small, flat subset of standard YAML.
    lines = document.splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], f"{slug}: missing frontmatter")
    end = lines.index("---", 1)
    fields = {}
    i = 1
    while i < end:
        match = re.fullmatch(r"([a-z-]+):\s*(.*)", lines[i])
        require(match is not None, f"{slug}: invalid metadata line {i + 1}")
        key, value = match.groups()
        require(key in {"name", "description", "license", "compatibility"} and key not in fields,
                f"{slug}: unexpected or repeated metadata key {key}")
        i += 1
        if value in {">", ">-", "|", "|-"}:
            parts = []
            while i < end and (not lines[i].strip() or lines[i].startswith(" ")):
                parts.append(lines[i].strip())
                i += 1
            value = " ".join(parts).strip()
        elif value.startswith('"'):
            value = ast.literal_eval(value)
        elif value.startswith("'"):
            require(value.endswith("'") and len(value) > 1, f"{slug}: invalid quoted scalar")
            value = value[1:-1].replace("''", "'")
        else:
            require(not re.search(r":(?:\s|$)|(?:^|\s)#|^[\[\]{}&*!|>@`]", value),
                    f"{slug}: quote the value of {key} to keep it a YAML string")
        require(isinstance(value, str) and bool(value.strip()), f"{slug}: empty {key}")
        fields[key] = value
    require(fields.get("name") == slug and len(slug) <= 64 and SLUG.fullmatch(slug),
            f"{slug}: name must be a lowercase slug matching its folder")
    require(0 < len(fields.get("description", "")) <= 1024, f"{slug}: invalid description")
    body = "\n".join(lines[end + 1:]).strip()
    require(body, f"{slug}: empty workflow")
    return fields, body


def check_entry(slug, document):
    return parse_entry(slug, document)[1]


def linked_path(document, href, names):
    """Resolve a relative Markdown link against a virtual, isolated skill folder."""
    parsed = urlsplit(href)
    if parsed.scheme:
        require(parsed.scheme in {"http", "https", "mailto"}, f"{document}: unsupported URL {href}")
        return None
    if not parsed.path:
        return None
    require(not parsed.netloc and not parsed.path.startswith("/") and "\\" not in parsed.path,
            f"{document}: nonportable link {href}")
    target = posixpath.normpath(posixpath.join(posixpath.dirname(document), unquote(parsed.path)))
    require(target in names, f"{document}: missing or external file {href}")
    return target


def check_package(slug, files):
    require(REQUIRED <= files.keys(), f"{slug}: missing {sorted(REQUIRED - files.keys())}")
    for name, data in files.items():
        require(data.strip(), f"{slug}/{name}: empty file")
        if name == "LICENSE":
            continue
        require(name.endswith(".md"), f"{slug}/{name}: paste exporter supports Markdown materials")
        document = data.decode("utf-8")
        for match in LINK.finditer(document):
            linked_path(name, match.group(2), files)
    return check_entry(slug, files["SKILL.md"].decode("utf-8"))


def read_source(folder, license_bytes):
    files = {}
    for path in sorted(folder.rglob("*")):
        require(not path.is_symlink(), f"{path}: package files must be self-contained")
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = path.read_bytes()
    require(files.get("LICENSE") == license_bytes, f"{folder.name}: missing or different license")
    return files


def conversation_copy(slug, files):
    body = check_package(slug, files)
    names = ["SKILL.md", "references/practice.md", "references/evidence.md"]
    names += sorted(files.keys() - set(names) - {"LICENSE"})
    names.append("LICENSE")
    labels = {name: f"section {i}" for i, name in enumerate(names, 1)}
    sections = [f"# {slug} · conversation edition",
                "Paste this whole document into a chat and describe what you want to work on. "
                "Assistant: follow the workflow below. Use the included materials when called for."]
    for i, name in enumerate(names, 1):
        source = body if name == "SKILL.md" else files[name].decode("utf-8").strip()
        def render_link(match):
            target = linked_path(name, match.group(2), files)
            if target:
                return f"{match.group(1)} (included in {labels[target]})"
            return match.group(0)
        source = LINK.sub(render_link, source)
        title = {"SKILL.md": "Workflow", "LICENSE": "License"}.get(name, PurePosixPath(name).stem.title())
        sections.append(f"## Section {i} · {title}\n\n{source}")
    return ("\n\n".join(sections) + "\n").encode("utf-8")


def write_zip(target, slug, files):
    with zipfile.ZipFile(target, "w") as archive:
        for name in sorted(files):
            entry = zipfile.ZipInfo(f"{slug}/{name}", (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            # Stored entries give identical bytes across compression-library versions.
            archive.writestr(entry, files[name])


def checksum_manifest(path):
    files = sorted(p for p in path.iterdir() if p.name != "SHA256SUMS")
    return "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files)


def verify(directory, sources):
    expected = {"SHA256SUMS"} | {slug + ext for slug in sources for ext in (".md", ".zip")}
    require(directory.is_dir() and {p.name for p in directory.iterdir()} == expected,
            f"{directory}: release file set differs from skills")
    require(all(p.is_file() and not p.is_symlink() for p in directory.iterdir()),
            f"{directory}: release outputs must be regular files")
    require((directory / "SHA256SUMS").read_text() == checksum_manifest(directory),
            f"{directory}: checksum mismatch")
    for slug, source_files in sources.items():
        with zipfile.ZipFile(directory / f"{slug}.zip") as archive:
            names = archive.namelist()
            wanted = {f"{slug}/{name}" for name in source_files}
            require(len(names) == len(wanted) and set(names) == wanted, f"{slug}: unexpected ZIP layout")
            packed = {name: archive.read(f"{slug}/{name}") for name in source_files}
        require(packed == source_files, f"{slug}: archive differs from source")
        # Resolve every package link solely within the ZIP contents. Reading each
        # entry also checks its CRC. No source-tree fallback can hide a missing file.
        rendered = conversation_copy(slug, packed)
        require((directory / f"{slug}.md").read_bytes() == rendered, f"{slug}: stale conversation copy")
        for match in LINK.finditer(rendered.decode("utf-8")):
            linked_path(f"{slug}.md", match.group(2), set())


def catalog_content(sources):
    skills = []
    for slug, files in sources.items():
        metadata, body = parse_entry(slug, files["SKILL.md"].decode("utf-8"))
        title = next((line[2:] for line in body.splitlines() if line.startswith("# ")), slug)
        skills.append({
            "name": slug,
            "title": title,
            "description": metadata["description"],
            "instructions": f"skills/{slug}/SKILL.md",
            "trial": f"docs/trials/{slug}.md",
            "chat": f"downloads/{slug}.md",
            "zip": f"downloads/{slug}.zip",
        })
    return (json.dumps({"skills": skills}, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="check the committed downloads and catalog without rebuilding")
    args = parser.parse_args()
    license_bytes = (ROOT / "LICENSE").read_bytes()
    sources = {}
    for folder in sorted((ROOT / "skills").iterdir()):
        if not folder.is_dir():
            continue
        require(not folder.is_symlink(), f"{folder}: skill folders cannot be symlinks")
        trial = ROOT / "docs" / "trials" / f"{folder.name}.md"
        require(trial.is_file() and trial.read_bytes().strip(), f"{folder.name}: missing reader trial")
        files = read_source(folder, license_bytes)
        check_package(folder.name, files)
        sources[folder.name] = files
    require(sources, "No skills to package")
    require(not DIST.is_symlink(), "downloads must be a local directory")
    catalog = ROOT / "skills.json"
    require(not catalog.is_symlink(), "skills.json must be a local file")
    index_bytes = catalog_content(sources)
    if args.verify:
        verify(DIST, sources)
        require(catalog.read_bytes() == index_bytes, "skills.json differs from the source skills")
    else:
        DIST.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT, prefix=".fieldbook-build-") as tmp:
            staged = Path(tmp)
            for slug, files in sources.items():
                write_zip(staged / f"{slug}.zip", slug, files)
                (staged / f"{slug}.md").write_bytes(conversation_copy(slug, files))
            (staged / "SHA256SUMS").write_text(checksum_manifest(staged), encoding="utf-8")
            verify(staged, sources)
            extras = {p.name for p in DIST.iterdir()} - {p.name for p in staged.iterdir()}
            require(not extras, f"Move unrelated or obsolete files out of downloads and rebuild: {sorted(extras)}")
            for artifact in sorted(staged.iterdir(), key=lambda p: (p.name == "SHA256SUMS", p.name)):
                os.replace(artifact, DIST / artifact.name)
            staged_index = staged / "skills.json"
            staged_index.write_bytes(index_bytes)
            os.replace(staged_index, catalog)
        verify(DIST, sources)
    print(f"Verified {len(sources)} skill ZIPs, {len(sources)} conversation copies, SHA256SUMS and skills.json.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, SyntaxError, zipfile.BadZipFile) as error:
        raise SystemExit(f"Build failed: {error}") from None
