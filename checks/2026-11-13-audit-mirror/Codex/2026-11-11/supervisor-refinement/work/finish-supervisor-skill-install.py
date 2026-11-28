"""Finish the approved three-skill install; no network, Git, or vendor execution."""
from pathlib import Path
import hashlib
import json
import re
import shutil

B = Path('/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness')
RESEARCH = Path('/Users/andre.richardson/Documents/jackson-richards/Codex/claude-reliability/checks/codex-supervision/research/2026-11-11-research-skills-sh-supervisor-candidates/sources')
DOC = B / 'codex-supervisor'
COMMIT = '9ff0c99108b36d3b886defd825d8ac1f47dba374'
UPSTREAM = 'https://raw.githubusercontent.com/muratcankoylan/Agent-Skills-for-Context-Engineering/' + COMMIT + '/'
SOURCE_FILES = {'harness-engineering': 's7.txt', 'advanced-evaluation': 's4.txt', 'context-degradation': 's5.txt'}
BLOBS = {
    'harness-engineering/SKILL.md': '05c84e7c87fb68e8e4ec154f2f7fdfd8a453205c',
    'advanced-evaluation/SKILL.md': 'b11dd770ab961fba2d817a56e1d3f68f82c5e58d',
    'advanced-evaluation/references/bias-mitigation.md': 'b6595aa18209142afbe8cf890814eb0d0fd76aba',
    'advanced-evaluation/references/evaluation-pipeline.md': '72dc4e328ba65bbd71b7c814db65118adf2fdd4c',
    'advanced-evaluation/references/implementation-patterns.md': '088d5b01f94a7062ad2c8f9608509e648bb9759f',
    'advanced-evaluation/references/metrics-guide.md': '829fa0e2c409bc41fcb7eb9e83a3ea4cf08c67db',
    'advanced-evaluation/scripts/evaluation_example.py': '3839487df76eeab5c0c9cf13cfb8b721de3fe2f9',
    'context-degradation/SKILL.md': '1a6d079940045d5ff6d0058f50d3cc11a6f9610b',
    'context-degradation/references/patterns.md': '663a3c32d960b2a3ca04aa9f9f55d3b74c448626',
    'context-degradation/scripts/degradation_detector.py': '11c0246ab90873b3cfaf807e12c892447cc6b572',
}
CONDITIONAL = {p: UPSTREAM + p for p in ('researcher/README.md', 'researcher/rubrics/harness-change.md', 'researcher/runbooks/autonomous-research-loop.md')}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def vendor_files(root, skill):
    folder = root / skill
    require(folder.is_dir() and not folder.is_symlink(), f'Invalid skill folder: {folder}')
    paths = list(folder.rglob('*'))
    require(not any(p.is_symlink() for p in paths), f'Unexpected symlink: {folder}')
    return {str(p.relative_to(root)) for p in paths if p.is_file()}


def check_pinned(root):
    for skill in SOURCE_FILES:
        expected = {p for p in BLOBS if p.startswith(skill + '/')}
        require(vendor_files(root, skill) == expected, f'Unexpected files under {root / skill}')
    for rel, expected in BLOBS.items():
        content = (root / rel).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest()
        require(blob == expected, f'Pinned upstream mismatch: {root / rel}')
    for skill, research in SOURCE_FILES.items():
        require((root / skill / 'SKILL.md').read_bytes() == (RESEARCH / research).read_bytes(), f'Research mismatch: {skill}')


def local_links(root):
    checked = []
    for skill in SOURCE_FILES:
        for path in (root / skill).rglob('*.md'):
            for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', path.read_text()):
                if re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
                    continue
                target_path = target.split('#', 1)[0].split(' ', 1)[0].strip('<>')
                require((path.parent / target_path).exists(), f'Missing Markdown link: {path} -> {target}')
                checked.append({'file': str(path), 'target': target})
    return checked


def folder_index(root, skill):
    entries = sorted(p for p in BLOBS if p.startswith(skill + '/'))
    lines = [f'# {skill} installation inventory', '',
             'Purpose: this folder contains the approved upstream skill and its bundled resources; this inventory is local installation metadata. ˢʳᶜ', '',
             f'Upstream revision: `{COMMIT}`. Vendor files are unchanged; fingerprints are recorded in [the installation receipt](../../../codex-supervisor/skill-installation.json). ˢʳᶜ', '',
             '## Bundled contents', '']
    for rel in entries:
        item = rel.split('/', 1)[1]
        purpose = 'skill instructions' if item == 'SKILL.md' else ('supporting reading' if item.startswith('references/') else 'bundled example; not executed by this installation')
        lines.append(f'- [{item}]({item}): {purpose}. ˢʳᶜ')
    if any('/references/' in p for p in entries):
        lines.append('- `references/`: bundled supporting documents. ˢʳᶜ')
    if any('/scripts/' in p for p in entries):
        lines.append('- `scripts/`: bundled example programs; installation does not prove runtime behavior. ˢʳᶜ')
    lines += ['', 'Conditional cross-skill and researcher-runtime leads are not installed dependencies. This installation does not approve their workflow or replace Battery instructions. See [installation scope](../../../codex-supervisor/SKILL-INSTALLATION.md). ˢʳᶜ', '']
    (root / skill / 'INDEX.md').write_text('\n'.join(lines))


def replace_once(text, old, new):
    require(text.count(old) == 1, f'Expected exactly one target: {old}')
    return text.replace(old, new, 1)


def install_receipt(hashes, links):
    return {
        'status': 'PASS', 'scope': 'Static installation and source-fidelity checks only; no execution, formal train, enforcement, or local effectiveness proof.',
        'authorization': 'Install the three shortlisted skills into Battery',
        'authorization_source': 'Exact user answer supplied by parent for this task; not independently re-extracted from transcripts.',
        'source_repository': 'muratcankoylan/Agent-Skills-for-Context-Engineering', 'source_revision': COMMIT,
        'helper_configuration': 'Recorded prior configuration: gpt-6.1-sol/high; runtime identity not independently exposed.',
        'skill_names': list(SOURCE_FILES), 'vendor_file_count_per_root': len(BLOBS),
        'roots': [str(B / '.claude/skills'), str(B / '.agents/skills')],
        'checks': {'pinned_git_blob_hashes_match': True, 'research_skill_bytes_match': True, 'canonical_codex_vendor_bytes_match': True, 'local_markdown_links_resolve': True, 'all_documented_folders_have_purposes': True},
        'sha256': hashes, 'local_markdown_links': links, 'conditional_resources_not_installed': CONDITIONAL,
        'not_performed': ['Bundled script execution', 'Extra skill or researcher-runtime installation', 'Policy adoption', 'Model or settings changes', 'Git writes', 'Formal review-train pass'],
    }


def write_scope():
    lines = ['# Three-skill installation', '',
             'Jackson authorized: “Install the three shortlisted skills into Battery”. Source: exact user answer relayed by the parent for this task. ˢʳᶜ', '',
             f'Installed source: `muratcankoylan/Agent-Skills-for-Context-Engineering` at `{COMMIT}`. This receipt supersedes the lookup-time “not installed” status. ˢʳᶜ', '',
             '## Installed folders', '']
    for skill in SOURCE_FILES:
        lines.append(f'- `{skill}`: canonical [inventory](../.claude/skills/{skill}/INDEX.md); Codex [inventory](../.agents/skills/{skill}/INDEX.md). ˢʳᶜ')
    lines += ['', '## Conditional source resources', '',
              'The harness skill names the following upstream resources for implementing, evaluating or running its separate researcher workflow. They remain upstream references; that runtime and its transitive dependencies are not installed or activated. ˢʳᶜ', '']
    lines += [f'- [{path}]({url})' for path, url in CONDITIONAL.items()]
    lines += ['', '## Verification and limits', '',
              'The [machine receipt](skill-installation.json) records pinned file hashes, exact research-source equality, equality of both installed copies and local Markdown link checks. Component indexes document the installed folders and resources. ˢʳᶜ', '',
              'Vendor SKILL.md, references and scripts remain unchanged. Bundled scripts were not run. Installation adopts no numeric thresholds, approval rules, autonomous research loop or supervisor enforcement. Battery rules and the existing review route remain controlling. Source: this installation scope and static receipt. ˢʳᶜ', '',
              'Recorded prior helper configuration: `gpt-6.1-sol/high`; runtime identity was not independently exposed. No formal review-train or local-effectiveness pass is claimed. ˢʳᶜ', '']
    (DOC / 'SKILL-INSTALLATION.md').write_text('\n'.join(lines))


def update_documents():
    index = DOC / 'INDEX.md'
    text = replace_once(index.read_text(), 'no selection or installation.', 'lookup-time findings; later installation is recorded in SKILL-INSTALLATION.md.')
    text = replace_once(text, '- OPEN-PATHS.md:', '- SKILL-INSTALLATION.md: approved three-skill installation, pinned source, scope and conditional upstream references.\n- skill-installation.json: static installation checks and file fingerprints.\n- OPEN-PATHS.md:')
    index.write_text(text)
    candidate = DOC / 'SKILL-CANDIDATES.md'
    text = replace_once(candidate.read_text(), 'Status: research only. No skill installed, executed or adopted.', 'Status at lookup: research only; no skill had then been installed, executed or adopted. The later approved installation is recorded in [SKILL-INSTALLATION.md](SKILL-INSTALLATION.md); method adoption remains separate.')
    text = replace_once(text, 'No selection is recorded here.', 'This lookup records no method adoption; the later installation selection is recorded in [SKILL-INSTALLATION.md](SKILL-INSTALLATION.md).')
    candidate.write_text(text)
    manifest_path = DOC / 'diagram-checks.json'
    manifest = json.loads(manifest_path.read_text())
    manifest['sha256']['INDEX.md'] = sha(index)
    manifest['documentation_metadata_refresh'] = 'Installation inventory pointers and lookup-time status updated. Only INDEX fingerprint metadata refreshed; drawing sources and earlier drawing checks unchanged. Installation checks live in skill-installation.json.'
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')


def main():
    canonical, codex = B / '.claude/skills', B / '.agents/skills'
    check_pinned(canonical)
    for skill in SOURCE_FILES:
        require(not (codex / skill).exists() and not (codex / skill).is_symlink(), f'Destination exists: {codex / skill}')
    for name in ('SKILL-INSTALLATION.md', 'skill-installation.json'):
        require(not (DOC / name).exists(), f'Receipt already exists: {name}')
    manifest = json.loads((DOC / 'diagram-checks.json').read_text())
    for name, expected in manifest['sha256'].items():
        require(sha(DOC / name) == expected, f'Existing diagram metadata is stale: {name}')
    for skill in SOURCE_FILES:
        shutil.copytree(canonical / skill, codex / skill)
    check_pinned(codex)
    for root in (canonical, codex):
        for skill in SOURCE_FILES:
            folder_index(root, skill)
    write_scope()
    receipt_path = DOC / 'skill-installation.json'
    receipt_path.write_text('{}\n')  # Reserved receipt path for inventory-link verification.
    hashes, links = {}, []
    for rel in BLOBS:
        require((canonical / rel).read_bytes() == (codex / rel).read_bytes(), f'Copy mismatch: {rel}')
        for root in (canonical, codex):
            hashes[str(root / rel)] = sha(root / rel)
    for root in (canonical, codex):
        links.extend(local_links(root))
    receipt_path.write_text(json.dumps(install_receipt(hashes, links), indent=2) + '\n')
    update_documents()
    require(all((DOC / n).exists() for n in ('SKILL-INSTALLATION.md', 'skill-installation.json')), 'Missing receipt')
    print('PASS: three pinned skills mirrored; indexes, receipts and metadata updated; no vendor programs executed.')


if __name__ == '__main__':
    main()
