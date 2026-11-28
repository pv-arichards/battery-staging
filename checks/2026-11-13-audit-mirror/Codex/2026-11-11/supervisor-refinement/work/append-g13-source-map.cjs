'use strict';
// Documentation-only append. Parent applies after reviewing the prepared appendix.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const target = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/OPEN-PATHS.md";
const manifestPath = "/Users/andre.richardson/Documents/jackson-richards/pv-arichards/battery-harness/codex-supervisor/diagram-checks.json";
const appendixPath = "/Users/andre.richardson/Documents/Codex/2026-11-11/supervisor-refinement/work/g13-skill-applicability-appendix.md";
const expected = {"target":"2fe83fbc3d25a9689dce21fb4614fce6d5c0c210a60588af61633c797e3c82ff","manifest":"ca4d5077b823f864f89e8d9524e23ad9cfed1a5c836e7e90f1eedcc50d9df828","appendix":"6f81be671cd734db1096c87b32b0c97c020bfeabfe7499ae296f9dd33774019c"};
const sha = text => crypto.createHash('sha256').update(text).digest('hex');
const requireThat = (condition, message) => { if (!condition) throw new Error(message); };
const before = fs.readFileSync(target, 'utf8');
const manifestBefore = fs.readFileSync(manifestPath, 'utf8');
const appendix = fs.readFileSync(appendixPath, 'utf8');
requireThat(sha(before) === expected.target, 'OPEN-PATHS changed; fresh read and re-prepare required.');
requireThat(sha(manifestBefore) === expected.manifest, 'Manifest changed; fresh read and re-prepare required.');
requireThat(sha(appendix) === expected.appendix, 'Appendix changed; review and re-prepare required.');
const heading = '## G13 — applicable skills and governing limits — 2026-11-11';
const anchor = '| G13 | Existing generic skills can conflict with the supervisor contract. |';
const hostHeading = '## Installed host source map — G1/G8 — 2026-11-11';
requireThat(before.split(anchor).length === 2, 'Expected exactly one unchanged G13 anchor.');
requireThat(before.split(hostHeading).length === 2, 'Expected the installed-host appendix once.');
requireThat(!before.includes(heading), 'G13 appendix already present.');
requireThat(appendix.startsWith(heading + '\n'), 'Wrong appendix heading.');
const manifest = JSON.parse(manifestBefore);
requireThat(manifest.sha256['OPEN-PATHS.md'] === sha(before), 'Existing OPEN-PATHS fingerprint is stale.');
for (const [name, fingerprint] of Object.entries(manifest.sha256)) {
  requireThat(sha(fs.readFileSync(path.join(path.dirname(target), name))) === fingerprint,
    'Existing manifest fingerprint mismatch: ' + name);
}
const after = before + (before.endsWith('\n') ? '\n' : '\n\n') + appendix.trimEnd() + '\n';
requireThat(after.trimEnd().split('\n').length < 500, 'Append would exceed the document limit.');
const marker = '"OPEN-PATHS.md": "' + manifest.sha256['OPEN-PATHS.md'] + '"';
requireThat(manifestBefore.split(marker).length === 2, 'Expected one exact OPEN-PATHS manifest entry.');
const manifestAfter = manifestBefore.replace(marker, '"OPEN-PATHS.md": "' + sha(after) + '"');
const checked = JSON.parse(manifestAfter);
const oldRest = structuredClone(manifest); delete oldRest.sha256['OPEN-PATHS.md'];
const newRest = structuredClone(checked); delete newRest.sha256['OPEN-PATHS.md'];
requireThat(JSON.stringify(oldRest) === JSON.stringify(newRest), 'Unexpected manifest change.');
// Recheck immediately before the only target mutations.
requireThat(fs.readFileSync(target, 'utf8') === before, 'Concurrent target edit detected.');
requireThat(fs.readFileSync(manifestPath, 'utf8') === manifestBefore, 'Concurrent manifest edit detected.');
fs.writeFileSync(target, after);
try { fs.writeFileSync(manifestPath, manifestAfter); }
catch (error) { fs.writeFileSync(target, before); throw error; }
requireThat(fs.readFileSync(target, 'utf8') === after, 'Target readback mismatch.');
requireThat(fs.readFileSync(manifestPath, 'utf8') === manifestAfter, 'Manifest readback mismatch.');
console.log(JSON.stringify({scope: 'G13 source-only documentation append; no workflow or runtime pass',
  lines: after.trimEnd().split('\n').length, openPathsSha256: sha(after),
  manifestChange: 'OPEN-PATHS.md fingerprint only'}, null, 2));
