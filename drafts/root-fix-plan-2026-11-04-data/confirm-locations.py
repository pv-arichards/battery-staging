#!/usr/bin/env python3
"""Re-opens the finished plan file and confirms, for every row of B1, that the stated fix location exists and holds the
stated words. Usage: python3 -I confirm-locations.py DRAFT.md [--json]
A spec item is  REF::phrase  (the phrase must appear in that location) or  !REF::phrase  (it must NOT appear).
REF forms: A:<Part A heading> | B:<B id such as B5a or B4> | Q:<Open question title> | OPEN | ROW:<B id>|<line prefix>
           | PIECE:<name> | FILE:<file in the data folder> (must exist) ."""
import re, sys, os, json
DATA = "/Users/andre.richardson/Documents/jackson-richards/drafts/root-fix-plan-2026-11-04-data"


def get(L, ref):
    kind, _, name = ref.partition(":")
    if kind == "FILE":
        return "EXISTS" if os.path.exists(os.path.join(DATA, name)) else None
    if kind == "A":
        s = next((i for i, l in enumerate(L) if l == "## " + name), None)
        if s is None:
            return None
        e = next((i for i in range(s + 1, len(L)) if L[i].startswith("## ") or L[i].startswith("# ")), len(L))
        return "\n".join(L[s:e])
    if kind == "B":
        if re.fullmatch(r"B\d+[a-z]", name):
            s = next((i for i, l in enumerate(L) if l.startswith("### " + name + ".")), None)
            if s is None:
                return None
            e = next((i for i in range(s + 1, len(L)) if L[i].startswith("### ") or L[i].startswith("## ") or L[i].startswith("# ")), len(L))
        else:
            s = next((i for i, l in enumerate(L) if l.startswith("## " + name + ".")), None)
            if s is None:
                return None
            e = next((i for i in range(s + 1, len(L)) if L[i].startswith("## ") or L[i].startswith("# ")), len(L))
        return "\n".join(L[s:e])
    if kind == "Q":
        s = next((i for i, l in enumerate(L) if l.startswith("**" + name + ".**")), None)
        if s is None:
            return None
        e = next((i for i in range(s + 1, len(L)) if L[i].startswith("**") or L[i].startswith("# ")), len(L))
        return "\n".join(L[s:e])
    if kind == "OPEN":
        s = next((i for i, l in enumerate(L) if l.startswith("# OPEN FOR JACKSON")), None)
        if s is None:
            return None
        e = next((i for i in range(s + 1, len(L)) if L[i].startswith("**")), len(L))
        return "\n".join(L[s:e])
    if kind == "ROW":
        sec, _, prefix = name.partition("|")
        t = get(L, "B:" + sec)
        if t is None:
            return None
        hits = [l for l in t.split("\n") if l.startswith(prefix)]
        return "\n".join(hits) if hits else None
    if kind == "PIECE":
        s = next((i for i, l in enumerate(L) if l.startswith("- " + name + ".") or l.startswith("### " + name + ".")), None)
        if s is None:
            return None
        e = next((i for i in range(s + 1, len(L)) if L[i].startswith("- Piece ") or L[i].startswith("### ") or L[i].startswith("## ") or L[i].startswith("- A session-limit")), len(L))
        return "\n".join(L[s:e])
    return None


S = {}


def spec(i, *items):
    S[i] = items


Q4 = ["Check on follow-up lines", "Check on two old words", "Check on edits in the old team repo", "Check that logs reply length"]

spec("D01", "Q:When a check cannot run::You can't do that if you block yourself.", "Q:When a check cannot run::It's not warning only.",
     "B:B5b::Either answer to the question When a check cannot run is applied by two switches", "ROW:B2|| 6 blocking checks::Open: When a check cannot run")
spec("D02", "B:B5a::The marker is self-declared", "B:B5a::It refuses on any FAIL except R1", "B:B5d::The gate ignores R1", "B:B5d::The way out is the ask route",
     "FILE:gate-marker-survey-output.txt::", "FILE:gate-proof-script-runs.txt::")
spec("D03", "B:B5a::Copy check, settings layer", "B:B5a::Copy check, mod layer", "B:B5a::Enforced only in sessions that load the mod", "B:B5e::A copy of the session",
     "A:What the plan does::Until then copies are covered only where the mod is loaded")
spec("D04", "A:What stays a reminder::depends on your answers about the rules list", "Q:Where each rule lives::a second copy to keep in step",
     "Q:Long sessions::Refuse edits and new helpers past a limit you set", "B:B5c::follows his answer to Where each rule lives")
spec("D05", "A:The short version::A helper that is not a copy gets neither your memory notes nor your voice style. A copy sees the whole chat and gets your voice style.",
     "Q:Where each rule lives::a copy gets the voice style")
spec("D06", "ROW:B4|| 1 Advisory text::set to block", "ROW:B4|| 4 Long sessions::An association in one study", "PIECE:Piece eight::by session length")
spec("D07", "A:When a check cannot run::no check can promise that you will see it", "B:B5b::Standard error on an exit-two refusal goes to the assistant, not to him",
     "B:B5b::terminalSequence", "B:B5b::systemMessage")
spec("D08", "ROW:B6|| 8 |::NOT COVERED", "ROW:B6|| 15 |::REMINDER")
spec("D09", "ROW:B3|| Is effort visible to a hook?::hooks:738", "B:B5a::hooks:738 gives the effort level in force", "ROW:B3|| Pr2::effort.level", "ROW:B6|| 27 |::hooks:738")
spec("D10", "Q:Which apps you use::Tell me which of those you use this setup in.", "PIECE:Piece one::Pr1 needs him to look at his screen",
     "B:B8::Verifiers that change code work on copies in a scratch folder", "PIECE:Piece two::Verify (separate agent, on copies)")
spec("D11", *(["Q:%s::Needed before the rule clean-up." % q for q in Q4] + ["Q:Check on follow-up lines::still on your main rules file"]))
spec("D12", "Q:Confidence level::Are you sure you're at 100% of what I want from this design?",
     "Q:Confidence level::does this make sense so far without lying or withholding your lack of clarity on any given thing with >95% certainty?", "Q:Confidence level::Give a percentage")
spec("D13", "B:B5a::counts its own blocks per helper", "Q:Which helpers get the report check::A report refused three times is lost.", "B:B7::TRADE-OFF T1")
spec("D14", "PIECE:Piece two::The core checks are the ones the cause table names", "PIECE:Piece two::A core check that looked at nothing with no stated reason fails.")
spec("D15", "B:B5d::The gate takes a lock", "B:B5a::FileChanged fires whatever wrote the file", "B:B5a::including local settings",
     "ROW:B7|| The agent edits his settings::FileChanged tells him after the change")
spec("D16", "B:B5c::quotes his exact words", "B:B5c::stores only its hash", "ROW:B3|| Pr7::quotes his exact words", "ROW:B7|| The rules id or token is copied::TRADE-OFF T3")
spec("D17", "A:Words I use::Helper: a second assistant", "A:The short version::ˢʳᶜ", "A:What stays a reminder::counted by script")
spec("D18", "Q:State a reading or ask::Then repeat back in three sentences where we are and the one open task, and stop for my yes. Do not start work, do not suggest an order, and do not spend Higgsfield credits.",
     "ROW:B2|| 7 state a reading::Open: State a reading or ask")
spec("D19", "ROW:B2|| No guesses, ever::speech:220", "!B:B2::Neither speech nor asks holds this sentence")
spec("D20", "B:B2::Answers about the speech checkers", "ROW:B2|| Outside causes::Used by analogy only")
spec("D21", "B:B5a::hooks:2918-2924", "ROW:B3|| Do any events drop systemMessage::hooks:1058")
spec("D22", "B:B5b::so the gate carries its own timer inside the script", "!B:B5b::wrapper's own timer")
spec("D23", "B:B5a::an id containing either word", "B:B5a::launched with no model field, is refused too", "B:B5e::A draft that does not carry the marker",
     "B:B5e::A marked draft copied to a scratch path")
spec("D24", "PIECE:Piece five::the note that says a plan still says web", "Q:Old leftovers::whether a note that says a plan still says web is stale")
spec("D25", "Q:Rollout of the checks::Hybrid:", "Q:Bigger helper models::Hybrid:", "Q:State a reading or ask::Hybrid:", "Q:Confidence level::Hybrid:", "Q:Long sessions::Hybrid:")
spec("D26", "ROW:B4|| 6 Judgment rules::5 positive cases is too few for a reliable rate")
spec("D27", "OPEN::Every question here is independent of the others.", "!OPEN::Nothing waits on another", *["Q:%s::Needed before" % q for q in Q4])
spec("D28", "B:B6::advisory rows get no refusal", "ROW:B6|| 1 |::REFUSED IN PART")
spec("D29", "B:B5f::PostToolUse hook on Write and Edit", "B:B5f::agent id")
spec("D30", "PIECE:Piece eight::Counts run after each piece that changes behavior", "B:B5a::the plugin flag",
     "A:When a check cannot run::These routes are not covered by the draft check")
spec("C03", "A:The short version::A helper that is not a copy gets neither")
spec("C12", "A:The short version::Almost all the rest need an agent or you, and a handful need nobody", "ROW:B10|| About one in six::Eight (new fact 4, one-offs 4) need nobody")
spec("C22", "A:When a check cannot run::Every way a check can reach you can fail")
spec("C23", "A:When a check cannot run::the action goes ahead unless a setting says block")
spec("C29", "B:B1d::source ids are checked by script against the version one receipts", "B:B1d::Row text is rewritten from those receipts")
spec("C33", "A:The short version::A helper that is not a copy gets neither")
spec("C41", "ROW:B2|| No guesses, ever::speech:220")
spec("C62", "ROW:B3|| Is the eight-continuation cap stated for helpers?::for SubagentStop the cap is ⁱⁿᶠ", "B:B5a::counts its own blocks per helper")
spec("C71", "ROW:B3|| Pr1::names the Desktop app as a place hooks fire")
spec("C80", "B:B5a::whether a hook on the launch sees the level asked for the new helper is not shown")
spec("C86", "B:B5a::is the plan's own definition, shown to him for approval")
spec("C98", "B:B5g::research:126", "B:B5g::research:108-109")
spec("C99", "B:B6::asks:13-41 for rows one to twenty-nine, asks:45 for row thirty")
spec("C104", "ROW:B6|| 27 |::whether a hook on the launch sees the level asked is Pr2")
spec("C108", "ROW:B7|| A report check loops::on SubagentStop the gate counts its own blocks")
spec("C110", "B:B0::speech 220")
spec("C111", "B:B0::This reading-depth statement is a statement about process; no log in the workspace shows it ⁱⁿᶠ. Fix: a reviewer opens this session's transcript.")
spec("C112", "B:B0::Nothing in settings, rules or memory was changed by this work", "B:B0::byte-identical")
spec("C113", "B:B0::the voice style (49)", "B:B0::interview-format")
spec("C119", "Q:Where each rule lives::a copy gets the voice style")
spec("C123", "B:B0::AGENTS.md (87, read in two parts)", "B:B0::the main rules file (73, read whole)")
spec("R04", "B:B5d::A round is one hash", "B:B5d::Nothing in the counter reads the draft's title")
spec("R10", "B:B5f::agent id", "B:B5f::PostToolUse hook on Write and Edit")
spec("R12", "ROW:B4|| 4 Long sessions::An association in one study")
spec("R14", "A:The short version::A helper that is not a copy gets neither")
spec("R18", "ROW:B4|| 1 Advisory text::set to block")
spec("R26", "OPEN::Every question here is independent of the others.", *["Q:%s::Needed before" % q for q in Q4])
spec("R33", "PIECE:Piece eight::Measure", "!B:B8::Piece nine")
spec("R39", "PIECE:Piece eight::Counts run after each piece that changes behavior")
spec("R40", "B:B6::advisory rows get no refusal")
spec("R01", "B:B5b::Every refusal and every crash goes out on up to three channels", "A:When a check cannot run::Every way a check can reach you can fail")
spec("R02", "ROW:B3|| Does onFailure block exist::hooks:447", "B:B5b::onFailure", "ROW:B7|| A folder is not trusted::hooks:4175")
spec("R03", "B:B5a::Reads every path ending in .md in the job text")
spec("R05", "B:B5e::Resume of a helper", "A:When a check cannot run::These routes are not covered by the draft check")
spec("R06", "B:B5e::Main agent reviews its own draft or shows it to him", "ROW:B1d|| R06::TRADE-OFF")
spec("R07", "B:B5a::The marker is self-declared", "ROW:B1d|| R07::TRADE-OFF")
spec("R08", "A:The short version::About one problem in six", "PIECE:Piece three::Backtest the draft script")
spec("R09", "PIECE:Piece two::looked-zero", "FILE:c76-hollow-pass-run.txt::")
spec("R11", "B:B5g::Long sessions: nothing built", "Q:Long sessions::Drop it.")
spec("R13", "B:B5a::check3:19, check3:24")
spec("R15", "ROW:B4|| 3 Helpers start without the rules::the project file and the main rules file do")
spec("R16", "ROW:B4|| 5 Nothing gates review::313 of 345")
spec("R17", "ROW:B4|| 1 Advisory text::129 of 131 units", "ROW:B4|| 2 Rules disagree::6 direct and 4 tension")
spec("R19", "ROW:B4|| 5 Nothing gates review::by file date")
spec("R20", "B:B5a::Report check, helpers that report through Handback", "B:B5a::Report check, helpers that report as text")
spec("R21", "B:B5a::Rules delivery", "B:B5a::Hands the helper the text of the rules list as additionalContext")
spec("R22", "B:B5a::Copy check, mod layer", "ROW:B7|| A mod overrides a blocked call::guide:976-978")
spec("R23", "ROW:B1d|| R23::TRADE-OFF", "ROW:B1d|| R23::Not adopted")
spec("R24", "ROW:B1d|| R24::NOISE", "ROW:B1d|| R24::mod events")
spec("R25", "Q:Bigger helper models::Good:", "Q:When a check cannot run::Good:")
spec("R27", "OPEN::Which rules go on the rules list.")
spec("R28", "A:Words I use::Assistant:")
spec("R29", "ROW:B1d|| R29::TRADE-OFF", "ROW:B7|| T4::Counts in Part A are words, not digits")
spec("R30", "B:B8::Every piece starts only on his yes for that piece.")
spec("R31", "B:B6::REFUSED IN PART")
spec("R32", "B:B6::0 fully enforced")
spec("R34", "PIECE:Piece five::audit:38")
spec("R35", "!B:B8::under five files")
spec("R36", "B:B0::Reading depth, this session")
spec("R37", "B:B5a::the plugin flag")
spec("R38", "Q:Where each rule lives::several places")
spec("R41", "ROW:B2|| No jargon checker::speech:203")


def run(path):
    L = open(path, encoding="utf-8").read().split("\n")
    res = {}
    for i, items in S.items():
        ok = True
        why = []
        for it in items:
            neg = it.startswith("!")
            ref, _, phrase = it.lstrip("!").partition("::")
            txt = get(L, ref)
            if ref.startswith("FILE:"):
                if txt is None:
                    ok = False
                    why.append("missing " + ref)
                continue
            if txt is None:
                ok = False
                why.append("no location " + ref)
                continue
            has = phrase in txt
            if neg and has:
                ok = False
                why.append("present but must not be: " + phrase[:50])
            if (not neg) and (not has):
                ok = False
                why.append("not found in %s: %s" % (ref, phrase[:70]))
        res[i] = (ok, why)
    return res


if __name__ == "__main__":
    r = run(sys.argv[1])
    if "--json" in sys.argv:
        print(json.dumps({k: v[0] for k, v in r.items()}))
    else:
        for k in S:
            print(k, "yes" if r[k][0] else "NO", "; ".join(r[k][1]))
        print("rows:", len(r), "yes:", sum(1 for v in r.values() if v[0]), "no:", sum(1 for v in r.values() if not v[0]))
