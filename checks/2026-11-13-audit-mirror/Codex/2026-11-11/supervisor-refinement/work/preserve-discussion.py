"""Preserve public discussion records; omit reasoning and system instructions."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'work' / 'discussion-archive'
SOURCES = [
    Path('/Users/andre.richardson/.codex/sessions/2026/11/11/rollout-2026-11-11T12-38-11-01a1cbb0-4d27-7063-a094-8fad5927b354.jsonl'),
    Path('/Users/andre.richardson/.codex/sessions/2026/11/13/rollout-2026-11-13T15-52-13-01a1cbb0-4d27-7063-a094-8fad5927b354_01a1d6ae-aabb-76b0-9223-f28bf78526f7.jsonl'),
]

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def visible_record(event):
    payload = event.get('payload', {})
    if event.get('type') == 'event_msg' and payload.get('type') == 'item_completed':
        item = payload.get('item', {})
        if item.get('type') in ('UserMessage', 'AgentMessage'):
            return item
    if event.get('type') == 'response_item':
        if payload.get('type') == 'message' and payload.get('role') in ('user', 'assistant'):
            if payload.get('phase') not in ('analysis', 'summary'):
                return {k: payload[k] for k in ('type', 'id', 'role', 'phase', 'content') if k in payload}
        if payload.get('type') == 'function_call' and 'request_user_input' in payload.get('name', ''):
            return {k: payload[k] for k in ('type', 'id', 'name', 'call_id', 'arguments') if k in payload}
    return None

def text_parts(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in text_parts(item)]
    if isinstance(value, dict):
        if isinstance(value.get('text'), str):
            return [value['text']]
        if 'content' in value:
            return text_parts(value['content'])
    return []

DEST.mkdir(exist_ok=True)
records, sources = [], []
for path in SOURCES:
    raw = path.read_bytes()
    end = raw.rfind(b'\n') + 1
    snapshot = raw[:end]
    selected = 0
    for number, line in enumerate(snapshot.splitlines(), 1):
        event = json.loads(line)
        record = visible_record(event)
        if record is not None:
            records.append({'source': str(path), 'line': number,
                            'timestamp': event.get('timestamp'),
                            'record_kind': event.get('type'), 'record': record})
            selected += 1
    sources.append({'path': str(path), 'prefix_bytes': end,
                    'prefix_sha256': digest(snapshot), 'lines': len(snapshot.splitlines()),
                    'discussion_records': selected, 'partial_tail_bytes': len(raw)-end})

records.sort(key=lambda r: (r['timestamp'] or '', r['source'], r['line']))
encoded = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in records).encode()
(DEST / 'discussion.jsonl').write_bytes(encoded)
parts = ['# Preserved discussion\n',
         'Exact text extraction from preserved public message records. Mirrored event/response records are retained intentionally; repeated text is not necessarily a repeated instruction. JSONL is the lossless selected-record source. Tool results, system/developer instructions and private reasoning are excluded.\n']
for index, entry in enumerate(records, 1):
    record = entry['record']
    role = record.get('role', record.get('type'))
    parts.append(f'\n## Record {index}: {role} — {entry["timestamp"]}\n')
    parts.append(f'Source: `{Path(entry["source"]).name}` record {entry["line"]}; ID `{record.get("id", "unavailable")}`.\n')
    parts.extend(text_parts(record.get('content', record.get('arguments', ''))))
    parts.append('\n')
(DEST / 'DISCUSSION.md').write_text('\n'.join(parts))
manifest = {'thread_id': '01a1cbb0-4d27-7063-a094-8fad5927b354',
            'scope': 'All selected public discussion records in the complete-line prefixes of the two discovered local session logs; not all tools, hidden reasoning or other chats.',
            'sources': sources, 'records': len(records),
            'archive_sha256': digest(encoded),
            'readable_sha256': digest((DEST / 'DISCUSSION.md').read_bytes()),
            'last_record_timestamp': records[-1]['timestamp']}
(DEST / 'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
print(json.dumps(manifest, indent=2))
