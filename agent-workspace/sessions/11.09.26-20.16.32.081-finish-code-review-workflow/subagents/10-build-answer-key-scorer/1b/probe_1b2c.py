import sys, json, random
sys.path.insert(0, sys.argv[1]); import score_review as s
key = json.load(open(sys.argv[1] + "/answer-key.json"))
V = "v"
pool = {
 "known-fail-writing": [("release-plan.md", l, p) for l in (9, 15, 16, 17, 3) for p in ("Friday release breaks rule", "no owner online after Thursday", "no error rate watching after Friday", "the 2% limit is unclear error rate")],
 "known-fail": [(f, l, p) for f, l in (("slugify.js", 7), ("slugify.test.js", 10), ("slugify.js", 3)) for p in ("never trims leading dash hyphen", "tests never test trim of dashes", "test trim dash missing", "unrelated")],
}
bad = 0; passed = 0; total = 0
for seed in range(int(sys.argv[2])):
    rng = random.Random(seed)
    sn = rng.choice(list(pool)); items = key["sets"][sn]
    fs = [{"where": {"path": f, "line": l}, "problem": p} for f, l, p in rng.sample(pool[sn], rng.randint(1, 6))]
    rec = {}
    for it in items:
        for fd in fs:
            if s.matches(it, fd) and rng.random() < 0.85:
                rec[s.pair_key(key, sn, it, fd, V)] = {"verdict": rng.choice(["same", "same", "not_same", "not_sure"]), "first": {"verdict": "same", "reason": ""}, "second": None}
    r = s.score(key, sn, fs, rec, V); total += 1
    byid = {it["id"]: it for it in items}
    def same(it, fd):
        e = rec.get(s.pair_key(key, sn, it, fd, V)); return s.matches(it, fd) and e is not None and e["verdict"] == "same"
    for iid, fd in r["found"].items():
        if not same(byid[iid], fd): bad += 1; print("BAD found", seed, iid)
    for iid, fd in r.get("repeat", []):
        if iid not in r["found"] or not same(byid[iid], fd): bad += 1; print("BAD repeat", seed, iid)
    if r["passed"]:
        passed += 1
        if r["missed"] or r["extra"] or r["not_checked"]: bad += 1; print("BAD pass", seed)
    seen = [id(f) for f in r["found"].values()] + [id(f) for _, f in r.get("repeat", [])] + [id(f) for f in r["extra"]]
    if len(seen) != len(set(seen)): bad += 1; print("BAD double", seed)
    allids = set(seen) | {id(f) for _, f in r["not_checked"]}
    if allids != {id(f) for f in fs}: bad += 1; print("BAD lost", seed)
print("trials", total, "passed", passed, "violations", bad)
