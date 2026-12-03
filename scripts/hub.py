"""Offline documentation build, validation and verified recovery. Standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', '__pycache__', '.venv', '.pytest_cache', 'work'}
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\(([^\n]+?)\)')
MANIFEST = 'MANIFESTO-SHA256.json'


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def reject_reparse_path(path: Path) -> None:
    metadata = path.lstat()
    if (stat.S_ISLNK(metadata.st_mode)
            or getattr(metadata, 'st_file_attributes', 0) & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0x400)):
        raise ValueError('Symbolic link or reparse point in repository: ' + str(path))


def inventory(root: Path) -> list[Path]:
    reject_reparse_path(root)
    boundary = root.resolve()
    files = []

    def walk_error(error):
        raise error

    for directory, subdirectories, filenames in os.walk(root, followlinks=False, onerror=walk_error):
        subdirectories[:] = sorted(name for name in subdirectories if name not in EXCLUDED)
        for name in subdirectories:
            reject_reparse_path(Path(directory) / name)
        for name in filenames:
            path = Path(directory) / name
            if name in EXCLUDED or path.suffix in {'.pyc', '.zip'}:
                continue
            reject_reparse_path(path)
            if not path.resolve().is_relative_to(boundary):
                raise ValueError('File escapes repository: ' + str(path))
            if path.is_file():
                files.append(path)
    return sorted(files, key=lambda path: path.relative_to(root).as_posix())


def safe_relative(name: str) -> PurePosixPath:
    if (not name or '\\' in name or ':' in name
            or any(ord(character) < 32 or character in '<>"|?*' for character in name)):
        raise ValueError(f'Invalid relative path: {name!r}')
    path = PurePosixPath(name)
    if path.is_absolute() or any(x in {'', '.', '..'} for x in name.split('/')):
        raise ValueError(f'Unsafe relative path: {name!r}')
    # Windows aliases can collide even when a ZIP entry looks harmless.
    reserved = {'CON', 'PRN', 'AUX', 'NUL'} | {f'{p}{i}' for p in ('COM', 'LPT') for i in range(1, 10)}
    if any(part.endswith((' ', '.')) or part.split('.')[0].upper() in reserved for part in path.parts):
        raise ValueError(f'Nonportable relative path: {name!r}')
    return path


def validate_file_paths(names: list[str]) -> None:
    paths = [safe_relative(name) for name in names]
    folded = {path.as_posix().casefold() for path in paths}
    if len(paths) != len(folded):
        raise ValueError('Duplicate or case-colliding file paths')
    for path in paths:
        for parent in path.parents:
            if parent != PurePosixPath('.') and parent.as_posix().casefold() in folded:
                raise ValueError('File/directory collision: ' + path.as_posix())


def inside(root: Path, relative: str) -> Path:
    path = root.joinpath(*safe_relative(relative).parts).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f'Path escapes root: {relative}')
    return path


def unfenced_lines(text: str):
    marker = None
    for line in text.splitlines():
        match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if match:
            token = match.group(1)[0]
            marker = None if marker == token else token if marker is None else marker
            yield line, False
        else:
            yield line, marker is None


def target_only(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith('<') and '>' in raw:
        return raw[1:raw.index('>')]
    return re.split(r'\s+["\']', raw, maxsplit=1)[0]


def is_external(target: str) -> bool:
    return bool(urlsplit(target).scheme) or target.startswith('//')


def anchors(text: str) -> set[str]:
    result = set(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)', text))
    used: dict[str, int] = {}
    for line, active in unfenced_lines(text):
        match = re.match(r'^#{1,6}\s+(.+?)\s*#*$', line) if active else None
        if match:
            heading = re.sub(r'<[^>]*>', '', match.group(1))
            heading = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', heading)
            slug = re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')
            n = used.get(slug, 0)
            used[slug] = n + 1
            result.add(slug if not n else f'{slug}-{n}')
    return result


def rebase_text(text: str, source: Path, root: Path) -> str:
    def replace(match):
        target = target_only(match.group(1))
        if is_external(target):
            return match.group(0)
        url = urlsplit(target)
        path = source if not url.path else (source.parent / unquote(url.path)).resolve()
        if not path.is_relative_to(root.resolve()):
            raise ValueError(f'Link escapes repository: {source.name}: {target}')
        new = path.relative_to(root).as_posix()
        if url.fragment:
            new += '#' + url.fragment
        return match.group(0).replace(match.group(1), '<' + new + '>')
    output = []
    for line, active in unfenced_lines(text):
        if active:
            line = LINK.sub(replace, line)
            if re.match(r'^#{1,5}\s', line):
                line = '#' + line
        output.append(line)
    return '\n'.join(output).strip()


def render_master(root: Path) -> str:
    order = json.loads((root / 'docs/master-order.json').read_text(encoding='utf-8'))
    chapters = order['chapters']
    seen = set()
    lines = ['# Mestre completo — ai-context-hub', '', 'ID: MASTER-001', '',
             f"Versão documental: {order['version']}. Edição gerada; edite os capítulos canônicos.", '',
             'Esta edição reúne o método completo. Para execução seletiva, use [navegação](docs/navigation.md) e [retomada](RETOMADA.md).', '',
             '## Sumário', '']
    for chapter in chapters:
        if chapter['id'] in seen:
            raise ValueError('Duplicate chapter ID: ' + chapter['id'])
        if not re.fullmatch(r'[a-z0-9-]+', chapter['id']):
            raise ValueError('Invalid chapter ID')
        seen.add(chapter['id'])
        lines.append(f"- [{chapter['title']}](#{chapter['id']})")
    for chapter in chapters:
        path = inside(root, chapter['path'])
        text = path.read_text(encoding='utf-8')
        lines += ['', '---', '', f'<a id="{chapter["id"]}"></a>', '',
                  f"Fonte editável: [{chapter['path']}]({chapter['path']}).", '',
                  rebase_text(text, path, root)]
    return '\n'.join(lines).rstrip() + '\n'


def validate_links(root: Path) -> tuple[list[str], int]:
    errors, count = [], 0
    anchor_cache = {}
    for path in inventory(root):
        if path.suffix != '.md':
            continue
        text = path.read_text(encoding='utf-8')
        for line, active in unfenced_lines(text):
            if not active:
                continue
            for match in LINK.finditer(line):
                target = target_only(match.group(1))
                if is_external(target):
                    continue
                count += 1
                url = urlsplit(target)
                destination = path if not url.path else (path.parent / unquote(url.path)).resolve()
                label = f'{path.relative_to(root)} -> {target}'
                if not destination.is_relative_to(root.resolve()):
                    errors.append('Link outside repository: ' + label)
                elif not destination.exists():
                    errors.append('Missing target: ' + label)
                elif url.fragment and destination.suffix == '.md':
                    if destination not in anchor_cache:
                        anchor_cache[destination] = anchors(destination.read_text(encoding='utf-8'))
                    if unquote(url.fragment) not in anchor_cache[destination]:
                        errors.append('Missing anchor: ' + label)
    return errors, count


def check(root: Path) -> dict:
    errors, links = validate_links(root)
    expected = render_master(root)
    master = root / 'PLANO-MESTRE.md'
    if not master.exists() or master.read_bytes() != expected.encode('utf-8'):
        errors.append('PLANO-MESTRE.md is out of date; run build')
    corpus = json.loads((root / 'fontes/corpus.json').read_text(encoding='utf-8'))
    sources = corpus['sources']
    if len(sources) != 12 or len({s['thread_id'] for s in sources}) != 12:
        errors.append('Expected 12 unique source chats')
    if {s['id'] for s in sources} != {f'F{number:02d}' for number in range(1, 13)}:
        errors.append('Expected unique source IDs F01 through F12')
    if len({s['path'] for s in sources}) != len(sources):
        errors.append('Source cards must have distinct paths')
    if sum(s['turns'] for s in sources) != 49 or sum(s['pages'] for s in sources) != 14:
        errors.append('Historical snapshot must have 49 turns and 14 pages')
    for source in sources:
        card = inside(root, source['path'])
        if not card.is_file():
            errors.append('Missing source card: ' + source['path'])
        elif document_id(card.read_text(encoding='utf-8')) != source['id']:
            errors.append('Source card ID mismatch: ' + source['path'])
    files = inventory(root)
    ids = {}
    for path in files:
        if path.suffix in {'.md', '.json', '.py'}:
            text = path.read_text(encoding='utf-8')
            if '\ufffd' in text:
                errors.append('Replacement character in ' + path.relative_to(root).as_posix())
            if re.search(r'(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})', text):
                errors.append('Possible credential in ' + path.relative_to(root).as_posix())
            if path.suffix == '.md' and path.relative_to(root).as_posix() != 'PLANO-MESTRE.md':
                identifier = document_id(text)
                if identifier is None:
                    errors.append('Missing document ID: ' + path.relative_to(root).as_posix())
                elif identifier in ids:
                    errors.append(f'Duplicate document ID {identifier}: {ids[identifier]} and {path.relative_to(root)}')
                else:
                    ids[identifier] = path.relative_to(root).as_posix()
    report = {'ok': not errors, 'files': len(files),
              'markdown_files': len([p for p in files if p.suffix == '.md']),
              'local_links_checked': links, 'source_chats': len(sources), 'errors': errors}
    return report


def document_id(text: str) -> str | None:
    # Only the document's first concrete metadata ID is its identity. Examples,
    # fenced blocks and template placeholders such as ID: [PRJ-...] are not IDs.
    pattern = re.compile(r'^\s*(?:\*\*)?ID:(?:\*\*)?\s*`?([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*)`?(?=\s|[·;]|$)')
    for line, active in unfenced_lines(text):
        table = re.fullmatch(r'\s*\|\s*ID\s*\|\s*([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*)\s*\|\s*', line) if active else None
        if table:
            return table.group(1)
        match = pattern.match(line) if active else None
        if match:
            return match.group(1)
    return None


def pack(root: Path, output: Path, revision: str) -> dict:
    if not re.fullmatch(r'[0-9a-f]{40}', revision):
        raise ValueError('A full verified Git commit SHA is required')
    if output.resolve().is_relative_to(root.resolve()):
        raise ValueError('Package must be outside repository')
    if output.exists():
        raise ValueError('Refusing to replace an existing milestone')
    payload = {p.relative_to(root).as_posix(): p.read_bytes() for p in inventory(root)}
    if MANIFEST in payload:
        raise ValueError('Manifest name reserved for the package')
    validate_file_paths([*payload, MANIFEST])
    manifest = {'schema': 1, 'repository': 'Gabrincando/ai-context-hub', 'revision': revision,
                'files': [{'path': name, 'bytes': len(data), 'sha256': sha256(data)}
                          for name, data in payload.items()]}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in [*payload.items(), (MANIFEST, (json.dumps(manifest, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))]:
            safe_relative(name)
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 3, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return {'package': str(output), 'sha256': sha256(output.read_bytes()),
            'files': len(payload), 'revision': revision}


def restore(package: Path, destination: Path) -> dict:
    destination = destination.resolve()
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        raise ValueError('Restore destination must be absent or empty')
    with zipfile.ZipFile(package) as archive:
        names = archive.namelist()
        validate_file_paths(names)
        for info in archive.infolist():
            safe_relative(info.filename)
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError('Symbolic link in archive')
        manifest = json.loads(archive.read(MANIFEST))
        expected = manifest['files']
        paths = [entry['path'] for entry in expected]
        if len(paths) != len(set(paths)) or set(names) != set(paths) | {MANIFEST}:
            raise ValueError('Archive inventory differs from manifest')
        verified = []
        for entry in expected:
            path = inside(destination, entry['path'])
            data = archive.read(entry['path'])
            if len(data) != entry['bytes'] or sha256(data) != entry['sha256']:
                raise ValueError('Integrity mismatch: ' + entry['path'])
            verified.append((path, data))
        # All bytes and paths are validated before writing the first file.
        destination.mkdir(parents=True, exist_ok=True)
        for path, data in verified:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as stream:
                stream.write(data)
        for path, data in verified:
            if sha256(path.read_bytes()) != sha256(data):
                raise ValueError('Post-restore mismatch: ' + str(path))
    return {'ok': True, 'files': len(verified), 'revision': manifest['revision'],
            'destination': str(destination)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('build')
    sub.add_parser('check')
    packaging = sub.add_parser('pack')
    packaging.add_argument('--output', type=Path, required=True)
    packaging.add_argument('--revision', required=True)
    restoring = sub.add_parser('restore')
    restoring.add_argument('--package', type=Path, required=True)
    restoring.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == 'build':
            data = render_master(ROOT).encode('utf-8')
            (ROOT / 'PLANO-MESTRE.md').write_bytes(data)
            result = {'ok': True, 'bytes': len(data), 'sha256': sha256(data)}
        elif args.command == 'check':
            result = check(ROOT)
        elif args.command == 'pack':
            report = check(ROOT)
            if not report['ok']:
                raise ValueError('Validation failed before pack: ' + '; '.join(report['errors']))
            result = pack(ROOT, args.output, args.revision)
        else:
            result = restore(args.package, args.destination)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result.get('ok', True) else 1
    except (ValueError, OSError, KeyError, zipfile.BadZipFile) as error:
        print(json.dumps({'ok': False, 'error': str(error)}, ensure_ascii=False))
        return 1


if __name__ == '__main__':
    sys.exit(main())
