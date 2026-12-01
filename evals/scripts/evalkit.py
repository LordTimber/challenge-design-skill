"""Eval harness helpers for challenge-design.

Reviewer and grader agents run inside Workflow scripts (see evals/prompts.md). Subagents may not
write report files in this environment, so each agent returns its text; this kit extracts the
returned text from the workflow journal into files, which keeps reports out of the lead agent's
context.

Subcommands
  prepare  <arm> <snapshot|none> --cases 01,02 [--model ID] [--effort E]
                                                     create blinded run dirs; print workflow args (JSON)
  extract  <journal.jsonl>                           write reviewer results (label review:<rid>) to files
  blind    <tag> --arms a,b [--cases ...]            build blinded grading sets; print workflow args (JSON)
  grades   <tag> <journal.jsonl>                     save grader results (label grade:<case>) as JSON
  aggregate <tag> [--cases ...]                      print the per-arm metric profile

Run dirs live in the scratchpad (env EVAL_SCRATCH); durable copies live in evals/runs/.
Skill snapshots (evals/skill-versions/<snapshot>/) are copied into each run dir so a reviewer
only needs to read its own run dir.
"""
import json
import os
import random
import re
import secrets
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
EVALS = REPO / "evals"
RUNS = EVALS / "runs"
MANIFEST = RUNS / "manifest.json"
SCRATCH = Path(os.environ["EVAL_SCRATCH"]) if os.environ.get("EVAL_SCRATCH") else None


def posix(p):
    return str(p).replace("\\", "/")


def load(p, default):
    return json.loads(Path(p).read_text(encoding="utf-8")) if Path(p).exists() else default


def save(p, obj):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def case_dirs(cases):
    return [d for d in sorted((EVALS / "cases").iterdir())
            if d.is_dir() and (not cases or d.name[:2] in cases)]


def cmd_prepare(arm, snap, cases, model=None, effort=None):
    assert SCRATCH, "set EVAL_SCRATCH"
    m = load(MANIFEST, {"runs": {}})
    out = []
    for cdir in case_dirs(cases):
        rid = secrets.token_hex(3)
        run_dir = SCRATCH / "runs" / rid
        shutil.copytree(cdir / "artifacts", run_dir / "artifacts")
        skill_dir = None
        if snap != "none":
            shutil.copytree(EVALS / "skill-versions" / snap, run_dir / "skill")
            skill_dir = posix(run_dir / "skill")
        request = (cdir / "request.md").read_text(encoding="utf-8").strip()
        m["runs"][rid] = {"case": cdir.name, "arm": arm, "snapshot": snap, "run_dir": posix(run_dir)}
        if model:
            m["runs"][rid]["model"] = model
        if effort:
            m["runs"][rid]["effort"] = effort
        out.append({"rid": rid, "run_dir": posix(run_dir), "skill_dir": skill_dir, "request": request})
    save(MANIFEST, m)
    print(json.dumps(out, ensure_ascii=True))


def journal_results(journal):
    """Yield (label, result, usage) for every finished agent in a workflow journal.

    'started' lines carry the label, 'result' lines the return value; both share 'key'.
    Usage is summed from the agent transcript next to the journal (deduplicated by message id).
    """
    jdir = Path(journal).parent
    labels, agents = {}, {}
    for line in Path(journal).read_text(encoding="utf-8").splitlines():
        try:
            e = json.loads(line)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "started":
            labels[e["key"]] = e.get("label")
        elif e.get("type") == "result" and e.get("key") in labels:
            yield labels[e["key"]], e.get("result"), agent_usage(jdir / f"agent-{e.get('agentId')}.jsonl")


def agent_usage(path):
    if not path.exists():
        return None
    seen, out, peak = set(), 0, 0
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            msg = json.loads(line).get("message")
        except json.JSONDecodeError:
            continue
        if not isinstance(msg, dict) or not isinstance(msg.get("usage"), dict):
            continue
        mid = msg.get("id")
        if mid in seen:
            continue
        seen.add(mid)
        u = msg["usage"]
        out += u.get("output_tokens", 0)
        peak = max(peak, u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
                   + u.get("cache_read_input_tokens", 0))
    return {"output_tokens": out, "peak_context": peak, "calls": len(seen)}


def words(text):
    return len(re.findall(r"\S+", text))


def cmd_extract(journal):
    m = load(MANIFEST, {"runs": {}})
    n = 0
    for label, res, usage in journal_results(journal):
        if not label.startswith("review:"):
            continue
        rid = label.split(":", 1)[1]
        r = m["runs"].get(rid)
        if not r or not isinstance(res, str):
            print("skip", label, type(res).__name__)
            continue
        Path(r["run_dir"], "report.md").write_text(res, encoding="utf-8")
        dst = RUNS / r["case"] / f"{r['arm']}.md"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(res, encoding="utf-8")
        r["words"] = words(res)
        r["usage"] = usage
        n += 1
        print(rid, r["case"], r["arm"], r["words"], "words", usage)
    save(MANIFEST, m)
    print("extracted", n)


def cmd_usage(rid, tokens):
    m = load(MANIFEST, {"runs": {}})
    m["runs"][rid]["tokens"] = int(tokens)
    save(MANIFEST, m)


def cmd_blind(tag, arms, cases):
    assert SCRATCH, "set EVAL_SCRATCH"
    gdir_root = RUNS / "grading" / tag
    bmap = load(gdir_root / "blind-map.json", {})
    out = []
    for cdir in case_dirs(cases):
        case = cdir.name
        avail = [a for a in arms if (RUNS / case / f"{a}.md").exists()]
        if len(avail) < 1:
            continue
        random.shuffle(avail)
        gdir = SCRATCH / "grading" / secrets.token_hex(3)
        gdir.mkdir(parents=True)
        labels, files = {}, []
        for i, arm in enumerate(avail):
            label = f"R{i + 1}"
            shutil.copy(RUNS / case / f"{arm}.md", gdir / f"{label}.md")
            labels[label] = arm
            files.append(posix(gdir / f"{label}.md"))
        bmap[case] = labels
        out.append({"case": case, "key": posix(EVALS / "keys" / f"{case}.md"),
                    "artifacts": posix(cdir / "artifacts"), "request": posix(cdir / "request.md"),
                    "reports": files})
    save(gdir_root / "blind-map.json", bmap)
    print(json.dumps(out, ensure_ascii=True))


def cmd_grades(tag, journal):
    n = 0
    for label, res, _ in journal_results(journal):
        if not label.startswith("grade:"):
            continue
        case = label.split(":", 1)[1]
        if isinstance(res, str):
            res = json.loads(res)
        save(RUNS / "grading" / tag / f"{case}.json", res)
        n += 1
    print("saved grades", n)


def cmd_dump(journal, prefix, outdir):
    """Write every result whose label starts with prefix to outdir/<label-suffix>.md."""
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    for label, res, usage in journal_results(journal):
        if label.startswith(prefix) and isinstance(res, str):
            name = label[len(prefix):].strip(":").replace(":", "-") or "result"
            (out / f"{name}.md").write_text(res, encoding="utf-8")
            print(name, words(res), "words", usage)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 2) if xs else None


METRICS = ["recall", "mustfind", "sev_ok", "trap_fp_rate", "valid_extra", "noise", "wrong", "verdict_ok", "verdict_label",
           "clarity", "alternatives", "experiments", "strengths", "evidence", "handoff", "words", "out_tokens", "peak_ctx", "rank1",
           "recheck_status"]


def cmd_aggregate(tag, cases):
    m = load(MANIFEST, {"runs": {}})
    gdir = RUNS / "grading" / tag
    bmap = load(gdir / "blind-map.json", {})
    rows, per_case = {}, []
    for case, labels in sorted(bmap.items()):
        if cases and case[:2] not in cases:
            continue
        g = load(gdir / f"{case}.json", None)
        if not g:
            print("no grade for", case)
            continue
        key_text = (EVALS / "keys" / f"{case}.md").read_text(encoding="utf-8")
        mustfind = set(re.findall(r"^\|\s*(K\d+)\s*\|.*\|\s*yes\s*\|\s*$", key_text, re.M | re.I))
        ranking = g.get("ranking", [])
        for label, arm in labels.items():
            rep = g["reports"][label]
            run = next((r for r in m["runs"].values() if r["case"] == case and r["arm"] == arm), {})
            sc = {"hit": 1, "partial": 0.5, "miss": 0}
            iss = rep.get("issues", {})
            recall = sum(sc.get(v, 0) for v in iss.values()) / len(iss) if iss else None
            mf = [sc.get(v, 0) for k, v in iss.items() if k in mustfind]
            sev = [v for v in rep.get("severity_ok", {}).values() if v is not None]
            traps = rep.get("traps", {})
            fp = sum(1 for v in traps.values() if v == "FP")
            of = rep.get("other_findings", {})
            rc = rep.get("recheck")
            alt = rep.get("alternatives")
            d = rows.setdefault(arm, {k: [] for k in METRICS})
            vals = {
                "recall": recall, "mustfind": (sum(mf) / len(mf)) if mf else None,
                "sev_ok": (sum(sev) / len(sev)) if sev else None,
                "trap_fp_rate": (fp / len(traps)) if traps else None,
                "valid_extra": of.get("valid"), "noise": of.get("noise"), "wrong": of.get("wrong"),
                "verdict_ok": 1 if rep.get("verdict_correct") else 0,
                "verdict_label": (1 if rep.get("verdict_label_in_set") else 0) if "verdict_label_in_set" in rep else None,
                "clarity": rep.get("decision_clarity"), "alternatives": None if alt == "NA" else alt,
                "experiments": rep.get("experiments"), "strengths": rep.get("strengths"),
                "evidence": rep.get("evidence_discipline"), "handoff": rep.get("handoff"),
                "words": run.get("words"),
                "out_tokens": (run.get("usage") or {}).get("output_tokens"),
                "peak_ctx": (run.get("usage") or {}).get("peak_context"), "rank1": 1 if ranking and ranking[0] == label else 0,
                "recheck_status": (rc["status_correct"] / rc["status_total"]) if rc and rc.get("status_total") else None,
            }
            for k, v in vals.items():
                d[k].append(v)
            per_case.append((case[:2], arm, round(recall, 2) if recall is not None else None, fp,
                             of.get("wrong"), of.get("noise"), rep.get("verdict_mapped"),
                             rep.get("verdict_correct"), run.get("words"), ranking.index(label) + 1 if label in ranking else None))
    arms = list(rows)
    print("| metric | " + " | ".join(arms) + " |")
    print("|---|" + "---|" * len(arms))
    for k in METRICS:
        print(f"| {k} | " + " | ".join(str(mean(rows[a][k])) for a in arms) + " |")
    print()
    print("| case | arm | recall | trapFP | wrong | noise | verdict | ok | words | rank |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for row in per_case:
        print("| " + " | ".join(str(x) for x in row) + " |")


def case_values(tag, arm, m):
    """Per-case metric values for one arm in one grading tag."""
    gdir = RUNS / "grading" / tag
    bmap = load(gdir / "blind-map.json", {})
    out = {}
    for case, labels in bmap.items():
        inv = {v: k for k, v in labels.items()}
        g = load(gdir / f"{case}.json", None)
        if not g or arm not in inv:
            continue
        rep = g["reports"][inv[arm]]
        key_text = (EVALS / "keys" / f"{case}.md").read_text(encoding="utf-8")
        mustfind = set(re.findall(r"^\|\s*(K\d+)\s*\|.*\|\s*yes\s*\|\s*$", key_text, re.M | re.I))
        sc = {"hit": 1, "partial": 0.5, "miss": 0}
        iss = rep.get("issues", {})
        mf = [sc.get(v, 0) for k, v in iss.items() if k in mustfind]
        sev = [v for v in rep.get("severity_ok", {}).values() if v is not None]
        traps = rep.get("traps", {})
        run = next((r for r in m["runs"].values() if r["case"] == case and r["arm"] == arm), {})
        alt = rep.get("alternatives")
        out[case] = {
            "mustfind": (sum(mf) / len(mf)) if mf else None,
            "recall": (sum(sc.get(v, 0) for v in iss.values()) / len(iss)) if iss else None,
            "sev_ok": (sum(sev) / len(sev)) if sev else None,
            "trap_fp": sum(1 for v in traps.values() if v == "FP"),
            "noise": rep.get("other_findings", {}).get("noise"),
            "wrong": rep.get("other_findings", {}).get("wrong"),
            "valid_extra": rep.get("other_findings", {}).get("valid"),
            "verdict_ok": 1 if rep.get("verdict_correct") else 0,
            "verdict_label": (1 if rep.get("verdict_label_in_set") else 0) if "verdict_label_in_set" in rep else None,
            "experiments": rep.get("experiments"), "strengths": rep.get("strengths"),
            "alternatives": None if alt == "NA" else alt,
            "evidence": rep.get("evidence_discipline"), "clarity": rep.get("decision_clarity"),
            "words": run.get("words"),
            "rank": (g.get("ranking", []).index(inv[arm]) + 1) if inv[arm] in g.get("ranking", []) else None,
        }
    return out


LOWER_BETTER = {"trap_fp", "noise", "wrong", "words", "rank"}


def sign_p(w, l):
    from math import comb
    n = w + l
    if n == 0:
        return None
    k = min(w, l)
    return round(min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n), 3)


def cmd_paired(tags, arm_a, arm_b):
    m = load(MANIFEST, {"runs": {}})
    a, b = {}, {}
    for tag in tags:
        a.update({f"{tag}:{c}": v for c, v in case_values(tag, arm_a, m).items()})
        b.update({f"{tag}:{c}": v for c, v in case_values(tag, arm_b, m).items()})
    cases = sorted(set(a) & set(b))
    print(f"{arm_b} vs {arm_a} over {len(cases)} cases ({', '.join(c.split(':')[1][:2] for c in cases)})")
    print("| metric | mean " + arm_a + " | mean " + arm_b + " | " + arm_b + " better | worse | tie | sign-test p |")
    print("|---|---|---|---|---|---|---|")
    for k in a[cases[0]].keys():
        pa = [a[c][k] for c in cases if a[c][k] is not None and b[c][k] is not None]
        pb = [b[c][k] for c in cases if a[c][k] is not None and b[c][k] is not None]
        if not pa:
            continue
        better = sum(1 for x, y in zip(pa, pb) if (y < x if k in LOWER_BETTER else y > x))
        worse = sum(1 for x, y in zip(pa, pb) if (y > x if k in LOWER_BETTER else y < x))
        tie = len(pa) - better - worse
        print(f"| {k} | {round(sum(pa)/len(pa), 2)} | {round(sum(pb)/len(pb), 2)} | {better} | {worse} | {tie} | {sign_p(better, worse)} |")


def take_opt(argv, name):
    if name in argv:
        i = argv.index(name)
        v = argv[i + 1].split(",")
        del argv[i:i + 2]
        return v
    return None


if __name__ == "__main__":
    argv = sys.argv[1:]
    cases = take_opt(argv, "--cases")
    arms = take_opt(argv, "--arms")
    model = take_opt(argv, "--model")      # optional, recorded in the manifest (prepare only)
    effort = take_opt(argv, "--effort")    # optional, recorded in the manifest (prepare only)
    cmd, a = argv[0], argv[1:]
    {"prepare": lambda: cmd_prepare(a[0], a[1], cases, model and model[0], effort and effort[0]),
     "extract": lambda: cmd_extract(a[0]),
     "usage": lambda: cmd_usage(*a),
     "blind": lambda: cmd_blind(a[0], arms, cases),
     "grades": lambda: cmd_grades(a[0], a[1]),
     "aggregate": lambda: cmd_aggregate(a[0], cases),
     "dump": lambda: cmd_dump(a[0], a[1], a[2]),
     "paired": lambda: cmd_paired(a[0].split(","), a[1], a[2])}[cmd]()
