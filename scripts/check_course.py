#!/usr/bin/env python3
"""Validate canonical course inputs without reading ignored student work."""
from __future__ import annotations
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

def source_files() -> list[Path]:
    result = subprocess.run(['git', 'ls-files', '-co', '--exclude-standard', '-z'], cwd=ROOT,
                            check=True, capture_output=True)
    return sorted({ROOT / p for p in result.stdout.decode().split('\0') if p})

def heading_ids(text: str) -> set[str]:
    counts: dict[str, int] = {}
    result = set()
    fenced = False
    for line in text.splitlines():
        if line.startswith('```'):
            fenced = not fenced
        if fenced or not re.match(r'^#{1,6} ', line):
            continue
        title = re.sub(r'^#+ ', '', line).lower()
        title = re.sub(r'<[^>]*>', '', title)
        title = re.sub(r'[^\w\- ]', '', title).replace(' ', '-')
        count = counts.get(title, 0)
        counts[title] = count + 1
        result.add(title if not count else f'{title}-{count}')
    return result

def validate_public_path(raw: str, public: set[Path], errors: list[str]) -> None:
    """A canonical publication input must be both contained and explicitly public."""
    if not isinstance(raw, str):
        errors.append('Manifest path must be a string')
        return
    path = Path(raw)
    target = (ROOT / path).resolve()
    if path.is_absolute() or not target.is_relative_to(ROOT):
        errors.append(f'Manifest path escapes repository: {raw}')
    elif target not in public:
        errors.append(f'Manifest path is not a public allowlisted source: {raw}')
    elif not target.is_file():
        errors.append(f'Missing manifest file: {raw}')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--external', action='store_true', help='also probe public HTTP links (network-dependent)')
    args = parser.parse_args()
    errors: list[str] = []
    files = source_files()
    public = {p.resolve() for p in files}
    markdown = [p for p in files if p.suffix == '.md']
    manifest = json.loads((ROOT / 'course.json').read_text())
    modules = manifest['modules']
    if [m['number'] for m in modules] != list(range(11)):
        errors.append('Manifest must retain Modules 00–10 in order')
    lessons = []
    for module in modules:
        entries = module['lessons']
        if len(entries) != (4 if module['number'] == 0 else 3):
            errors.append(f"Wrong chapter count in module {module['number']}")
        for path in [module['index'], module['assessment']]:
            validate_public_path(path, public, errors)
        for lesson in entries:
            lessons.append(lesson)
            for key in ('textbook', 'exercise'):
                validate_public_path(lesson[key], public, errors)
    if len({l['id'] for l in lessons}) != len(lessons):
        errors.append('Duplicate stable lesson identity')
    links = 0
    external = set()
    headings = {p.resolve(): heading_ids(p.read_text()) for p in markdown}
    for p in markdown:
        text = p.read_text()
        fenced = False
        for n, line in enumerate(text.splitlines(), 1):
            if line.startswith('```'):
                if not fenced and not re.match(r'^```[a-zA-Z0-9_+-]+\s*$', line):
                    errors.append(f'{p.relative_to(ROOT)}:{n}: fence needs language')
                fenced = not fenced
            if not fenced and re.search(r'<\s*(script|iframe|object|embed)\b', line, re.I):
                errors.append(f'{p.relative_to(ROOT)}:{n}: active HTML not portable')
        if fenced:
            errors.append(f'{p.relative_to(ROOT)}: unclosed code fence')
        link_text = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)
        link_text = re.sub(r'`[^`\n]*`', '', link_text)
        for match in re.finditer(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+"[^"]*")?\)', link_text):
            raw = match.group(1).strip('<>')
            parsed = urlsplit(raw)
            if parsed.scheme:
                if parsed.scheme not in ('https', 'http', 'mailto'):
                    errors.append(f'{p.relative_to(ROOT)}: unsafe link {raw}')
                if parsed.scheme in ('http', 'https'):
                    external.add(raw)
                continue
            links += 1
            target = (p.parent / unquote(parsed.path)).resolve() if parsed.path else p.resolve()
            if not target.is_relative_to(ROOT):
                errors.append(f'{p.relative_to(ROOT)}: external filesystem link {raw}')
            elif not target.exists():
                errors.append(f'{p.relative_to(ROOT)}: missing local link {raw}')
            elif target.is_file() and target not in public:
                errors.append(f'{p.relative_to(ROOT)}: local link reaches nonpublic input {raw}')
            elif parsed.fragment and target.suffix == '.md' and unquote(parsed.fragment) not in headings.get(target, set()):
                errors.append(f'{p.relative_to(ROOT)}: missing heading {raw}')
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0')
    for path in tracked:
        if re.search(r'(^|/)(lesson\d+-answers\.md|assessment-answers\.md|accounts\.tsv|\.env(?:\..*)?)$', path):
            errors.append(f'Student/private artifact must not be tracked: {path}')
    if args.external:
        from concurrent.futures import ThreadPoolExecutor
        from urllib.request import Request, urlopen
        def probe(url: str) -> tuple[str, str | None]:
            try:
                with urlopen(Request(url, headers={'User-Agent': 'Ethereum0-100 link checker'}), timeout=15) as response:
                    return url, None if response.status < 400 else str(response.status)
            except Exception as exc:
                return url, str(exc)
        failures = []
        with ThreadPoolExecutor(max_workers=8) as pool:
            for url, problem in pool.map(probe, sorted(external)):
                if problem:
                    failures.append((url, problem))
        for url, problem in failures:
            print(f'EXTERNAL CHECK: {problem}: {url}', file=sys.stderr)
        print(f'External URLs: {len(external)}, inaccessible at this check: {len(failures)}')
        # Availability is reported separately: rate limiting is not a broken local curriculum.
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'PASS: {len(modules)} modules, {len(lessons)} lessons/exercises, {len(markdown)} public Markdown files, {links} local links')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
