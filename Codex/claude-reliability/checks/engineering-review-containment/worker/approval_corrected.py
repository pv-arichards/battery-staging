"""Fixed audited-source fixture; do not execute before independent source audit.

Copied definitions come from Battery tools/train_ledger.py. The two boundary
stand-ins below are synthetic and prove no filesystem/message provenance.
No full live module, ledger or harvester is imported or invoked.
"""
import datetime
import re

FILE_CHANGED = "a file changed after review: review it again (station 4)"


SHA256 = re.compile(r"^[0-9a-fA-F]{64}$")


TOOL_FAULT = "tool fault"  # a refusal starting with this is the tool's fault, so it is not sent on to Jackson


class Blocked(Exception):
    """Something cannot be established; the message is shown to Jackson after the word BLOCKED."""


def parse_time(s):
    if not isinstance(s, str):
        return None
    try:
        d = datetime.datetime.fromisoformat(s.strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return d if d.tzinfo else d.replace(tzinfo=datetime.timezone.utc)



def fingerprint_now_gap(data, reviewed):
    """Synthetic: accept only the plan's exact fixed upstream review data."""
    expected = {"root": "/fixture", "files": ["/fixture/plan.md"], "fingerprint": "a" * 64}
    if data != expected or reviewed != "a" * 64:
        raise ValueError("unexpected synthetic fingerprint input")
    return None


def harvest_messages(since=None):
    """Synthetic: harvesting must never run; callers inject the full tuple."""
    raise AssertionError("live harvest is forbidden in this fixed fixture")



def words_gap(mine, words, harvest=None):
    """Why the words are not his, or None: they must equal one whole message of his (outer spaces ignored, mine), sent
    after the latest copilot-check OK row (finding R1-55). `harvest` is (messages, error) read before the lock was taken."""
    ok = [parse_time(r.get("time")) for r in mine if r.get("station") == "copilot-check" and r.get("status") == "OK"]
    since = max((d for d in ok if d is not None), default=None)
    if since is None:
        return "the time of the Copilot pass cannot be read"
    return his_message_gap(harvest, words, since, "the Copilot pass", "ask Jackson for a fresh approval message (station 9)")


def his_message_gap(harvest, words, since, after, redo):
    """Why `words` are not one whole message of Jackson's sent after `since`, or None (shared by `approve` and `close`).
    `harvest` is (messages, error) read before the lock was taken, or None to read it now."""
    try:
        if harvest is None:
            harvest = (harvest_messages(), None)
        if harvest[1] is not None:
            raise harvest[1]
        msgs = harvest[0]
    except Blocked as e:
        return f"{TOOL_FAULT}: the tool that reads his messages failed ({e}). This is not a problem with his words. The agent should fix or report the tool, not ask him again"
    if not any(d > since and t.strip() == words.strip() for d, t in msgs):
        return f"the words are not exactly one whole message Jackson sent after {after}. Redo: {redo}"
    return None


def approval_gap(rows, run, row=None, harvest=None):
    """Why `approve` must wait, or None. Jackson: review rounds, then the Copilot review, "then it comes to me for
    approval". Needs the latest `review` row PASS, and after it (line order, since times only count whole seconds)
    a `copilot-check` row OK. The approval's fingerprint must equal data.fingerprint on that latest review PASS row:
    he approves exactly what was reviewed (finding R1-3)."""
    mine = [r for r in rows if r.get("kind") == "station" and r.get("run") == run]
    reviews = [i for i, r in enumerate(mine) if r.get("station") == "review"]
    if not reviews or mine[reviews[-1]].get("status") != "PASS":
        return "the review has not passed. Redo: finish the review, then Copilot (stations 4 to 8)"
    if not any(r.get("station") == "copilot-check" and r.get("status") == "OK" for r in mine[reviews[-1] + 1:]):
        return "the Copilot check has not passed after the review. Redo: finish the review, then Copilot (stations 4 to 8)"
    reviewed = (mine[reviews[-1]].get("data") or {}).get("fingerprint")
    if not isinstance(reviewed, str) or not SHA256.match(reviewed):
        return "the review row has no fingerprint, so what was reviewed cannot be matched. Redo: review it again (station 4)"
    if row is not None and str(row.get("fingerprint", "")).lower() != reviewed.lower():
        return FILE_CHANGED
    if row is not None and fingerprint_now_gap(mine[reviews[-1]].get("data") or {}, reviewed):
        return fingerprint_now_gap(mine[reviews[-1]].get("data") or {}, reviewed)
    if row is not None:
        return words_gap(mine, str(row.get("words", "")), harvest)
    return None



# Keep the copied approval caller intact; change only this test-only boundary.
_source_approval_gap = approval_gap


def approval_gap(rows, run, row=None, harvest=None):
    """Test-only grammar: exact affirmative message after original caller checks."""
    if row is None:
        return "synthetic approval requires a supplied approval row"
    gap = _source_approval_gap(rows, run, row, harvest)
    if gap is not None:
        return gap
    if row.get("words") != "yes, approved":
        return "synthetic approval requires exactly: yes, approved"
    return None
