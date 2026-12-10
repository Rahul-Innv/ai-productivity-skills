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
from urllib.parse import unquote, urlencode, urlsplit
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


def catalog_entries(sources):
    examples = json.loads((ROOT / "gallery/examples.json").read_text(encoding="utf-8"))
    require(not (examples.keys() - sources.keys()), "Visual example has no matching public skill")
    gallery = (ROOT / "gallery/index.html").read_text(encoding="utf-8")
    skills = []
    for slug, files in sources.items():
        metadata, body = parse_entry(slug, files["SKILL.md"].decode("utf-8"))
        title = next((line[2:] for line in body.splitlines() if line.startswith("# ")), slug)
        skills.append({
            "name": slug,
            "title": title,
            "description": metadata["description"],
            "page": f"docs/skills/{slug}.md",
            "instructions": f"skills/{slug}/SKILL.md",
            "trial": f"docs/trials/{slug}.md",
            "chat": f"downloads/{slug}.md",
            "zip": f"downloads/{slug}.zip",
        })
        if slug in examples:
            example = examples[slug]
            require(all(isinstance(example.get(k), str) and example[k].strip() for k in ("alt", "text")),
                    f"{slug}: visual needs alt text and a standalone explanation")
            image = f"docs/images/skills/{slug}.png"
            require((ROOT / image).is_file() and (ROOT / image).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"),
                    f"{slug}: missing or invalid PNG")
            require(f'data-slug="{slug}"' in gallery, f"{slug}: gallery case missing")
            skills[-1]["visual"] = {"image": image, **example}
    return skills


def reader_pages(skills):
    index = ["# Fieldbook skill library", "",
             "Choose a skill for your task. Each page includes an example to try, "
             "a complete edition to paste into chat, and a ZIP for a compatible assistant.", "",
             "| Skill | Example to try |", "| --- | --- |"]
    pages = {}
    for skill in skills:
        slug, title = skill["name"], skill["title"]
        filename = f"{slug}.md"
        require(filename.casefold() != "readme.md", f"{slug}: this name is reserved for the library index")
        trial = (ROOT / skill["trial"]).read_text(encoding="utf-8")
        heading = re.search(r"^# (.+)$", trial, re.MULTILINE)
        method = re.search(r"^## How it works[ \t]*\n(.*?)(?=^#{1,2}[ \t]+|\Z)",
                           trial, re.MULTILINE | re.DOTALL)
        require(method and method.group(1).strip(),
                f"{skill['trial']}: add a nonempty '## How it works' section describing the procedure")
        prompt_text = trial[:method.start()] + trial[method.end():]
        prompt = re.search(r"^>[^\n]*(?:\n>[^\n]*)*", prompt_text, re.MULTILINE)
        require(heading and prompt and prompt.group().strip("> \t\n"),
                f"{skill['trial']}: include a title and a blockquoted opening prompt")
        example = heading.group(1).strip()
        index.append(f"| [{title.replace('|', '&#124;')}]({filename}) | {example.replace('|', '&#124;')} |")
        source = f"../../skills/{slug}"
        visual = skill.get("visual")
        preview = []
        if visual:
            preview = [
                f"![{visual['alt']}](../../{visual['image']})", visual["text"],
                f"[Download the example image](../../{visual['image']}?raw=true) · "
                "[Download the interactive gallery](../../gallery/index.html?raw=true). "
                f"Open the HTML file and select **{title}**.",
            ]
        feedback = "https://github.com/Rahul-Innv/ai-productivity-skills/issues/new?" + urlencode({
            "title": f"Reader trial: {title}",
            "body": "Edition and assistant used: \nVerdict (Ready / Revise / Hold): \n"
                    "What I tried and what I could use or needed to correct: ",
        })
        page = [
            f"# {title}", skill["description"],
            f"Copy the [chat edition](../../{skill['chat']}) into a fresh conversation, "
            f"or [download the skill ZIP](../../{skill['zip']}?raw=true) and "
            "[install it in your assistant](../usage.md).",
            "## How it works", method.group(1).strip(), *preview,
            f"## Try it · {example}",
            "Send this prompt with the skill loaded, or describe your own situation.",
            prompt.group(),
            f"[Continue the five-minute trial](../../{skill['trial']}) to change a detail and check the response.",
            "## Explore the skill",
            f"- [Skill instructions](../../{skill['instructions']})\n"
            f"- [Worked examples and practice cases]({source}/references/practice.md)\n"
            f"- [Sources and limits]({source}/references/evidence.md)",
            "## After you try it",
            "Would you use the result as it stands (**Ready**), use it after a correction (**Revise**), "
            "or set it aside (**Hold**)? Note which assistant you used and what led to your verdict. "
            f"You can keep it private or [share a redacted trial on GitHub]({feedback}).",
            "[Browse all Fieldbook skills](README.md)",
        ]
        pages[filename] = ("\n\n".join(page) + "\n").encode("utf-8")
    index.extend(["", "[Back to the Fieldbook](../../README.md)", ""])
    pages["README.md"] = "\n".join(index).encode("utf-8")
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="check downloads, catalog and reader pages without rebuilding")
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
    entries = catalog_entries(sources)
    index_bytes = (json.dumps({"skills": entries}, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    pages = reader_pages(entries)
    page_dir = ROOT / "docs" / "skills"
    require(not page_dir.is_symlink(), f"{page_dir}: expected a local directory")
    existing = set()
    if page_dir.exists():
        for page in page_dir.iterdir():
            require(page.is_file() and not page.is_symlink(), f"{page}: expected a regular file")
            existing.add(page.name)
    require(not (existing - pages.keys()), f"{page_dir}: unexpected files {sorted(existing - pages.keys())}")
    if args.verify:
        verify(DIST, sources)
        require(catalog.read_bytes() == index_bytes, "skills.json differs from the source skills")
        for name, content in pages.items():
            require(name in existing and (page_dir / name).read_bytes() == content, f"{name}: missing or stale reader page")
    else:
        DIST.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=ROOT, prefix=".fieldbook-build-") as tmp:
            staged = Path(tmp)
            for slug, files in sources.items():
                write_zip(staged / f"{slug}.zip", slug, files)
                (staged / f"{slug}.md").write_bytes(conversation_copy(slug, files))
            (staged / "SHA256SUMS").write_bytes(checksum_manifest(staged).encode("utf-8"))
            verify(staged, sources)
            extras = {p.name for p in DIST.iterdir()} - {p.name for p in staged.iterdir()}
            require(not extras, f"Move unrelated or obsolete files out of downloads and rebuild: {sorted(extras)}")
            for artifact in sorted(staged.iterdir(), key=lambda p: (p.name == "SHA256SUMS", p.name)):
                os.replace(artifact, DIST / artifact.name)
            staged_index = staged / "skills.json"
            staged_index.write_bytes(index_bytes)
            os.replace(staged_index, catalog)
            page_dir.mkdir(exist_ok=True)
            for name, content in pages.items():
                (staged / name).write_bytes(content)
                os.replace(staged / name, page_dir / name)
        verify(DIST, sources)
    print(f"Verified {len(sources)} skill ZIPs and conversation copies, SHA256SUMS and skills.json. "
          f"{'Verified' if args.verify else 'Built'} {len(sources)} reader pages and the library index.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, SyntaxError, zipfile.BadZipFile) as error:
        raise SystemExit(f"Build failed: {error}") from None
