"""Prepare pinned sources in an empty directory on a short drive."""
from pathlib import Path
import json
import urllib.request
import zipfile
from build import RUST, run, sha256

PATCHES = {'larp': 'vodka-coop', 'minhook': 'minhook-coop',
           'scripthook-vi': 'scripthook-vi-coop'}


def prepare(root, cache):
    src = root / 'source'
    src.mkdir()
    pins = json.loads((root / 'scripts/upstream.json').read_text())
    for name, (repo, rev, digest) in pins.items():
        archive = (cache or root) / (name + '-upstream.zip')
        if not cache:
            urllib.request.urlretrieve(f'https://codeload.github.com/{repo}/zip/{rev}', archive)
        if sha256(archive.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected upstream archive: {repo} {rev}')
        with zipfile.ZipFile(archive) as z:
            if z.comment.decode() != rev:
                raise ValueError(repo)
            for entry in z.namelist():
                if entry.endswith('/'):
                    continue
                relative = Path(entry.split('/', 1)[1])
                if relative.parts[0] in ('.github', '.vscode', '.vs'):
                    continue
                if (name, relative.parts[0]) in {('larp', 'docs'), ('larp', 'AGENTS.md'),
                                                ('minhook', 'build'), ('zydis', 'msvc')}:
                    continue
                if name == 'imgui' and relative.parts[0] in ('examples', 'misc', 'docs'):
                    continue
                if relative.suffix.lower() in ('.png', '.jpg', '.gif', '.ttf', '.bmp', '.ico'):
                    continue
                dest = src / name / relative
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(z.read(entry))
        if name in PATCHES:
            # Explicit roots prevent git from silently skipping patches inside a parent checkout.
            apply = ['git', '--git-dir=.git', '--work-tree=.', 'apply', '--no-index']
            patch = root / 'patches' / (PATCHES[name] + '.patch')
            run(*apply, patch, cwd=src / name)
            run(*apply, '--reverse', '--check', patch, cwd=src / name)
    sdk = (src / 'scripthook-vi/sdk/include/shvi/shvi.h').read_bytes()
    if not all(token in sdk.splitlines() for token in
               (b'#define SHVI_ABI_MAJOR 1', b'#define SHVI_ABI_MINOR 8')):
        raise ValueError('Expected ScriptHook ABI 1.8')
    if not (src / 'larp/apps/larp/src/scripthook_host.rs').is_file():
        raise ValueError('Missing patched LARP host')
    run('cargo', RUST, 'vendor', '--locked', '--versioned-dirs', src / 'vendor',
        *(['--offline'] if cache else []), cwd=src / 'larp')
    (root / '.cargo').mkdir()
    (root / '.cargo/config.toml').write_text(
        '[source.crates-io]\nreplace-with = "vendored-sources"\n'
        '[source.vendored-sources]\ndirectory = "source/vendor"\n')
