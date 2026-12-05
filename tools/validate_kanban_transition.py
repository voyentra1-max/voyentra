#!/usr/bin/env python3
# Read-only Kanban validator: pre-transition, candidate, post-transition.
import argparse, hashlib, json, sys, uuid
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
EXPECTED={"M1":7,"M2":30,"M3":22,"M4":43,"M5":32,"M6":30,"M7":30,"M8":27,"M9":42,"M10":27,"M11":42}
MUTABLE={"docs/kanban/tasks.json","docs/kanban/milestones.json","docs/PROJECT_KANBAN.md"}
TF={"workstream","title","description","priority","status","authority","dependencies","acceptance_criteria","evidence","source","owner","target_date","notes","record_kind"}
MF={"name","authority","status","status_source","execution_gate","description"}
def load(p):
    try:return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception as e:raise ValueError(f"invalid JSON {p}: {e}")
def arr(o,k):
    if not isinstance(o,dict) or not isinstance(o.get(k),list):raise ValueError(f"expected {k} array")
    return o[k]
def find_pair(root):
    pairs=[(t,m) for t in Path(root).rglob("tasks.proposed.json") for m in Path(root).rglob("milestones.proposed.json") if t.parent==m.parent]
    if len(pairs)!=1:raise ValueError(f"expected one co-located tasks/milestones pair; found {len(pairs)}")
    return pairs[0]
def candidate(root):
    tp,mp=find_pair(root); ts=arr(load(tp),"tasks"); ms=arr(load(mp),"milestones")
    ids=[x.get("id") for x in ts]; mids=[x.get("id") for x in ms]
    if len(ts)!=332 or len(set(ids))!=332:raise ValueError("candidate must have 332 unique tasks")
    if len(ms)!=11 or len(set(mids))!=11:raise ValueError("candidate must have 11 unique milestones")
    dist={mid:sum(1 for t in ts if t.get("milestone_id")==mid) for mid in mids}
    if dist!=EXPECTED:raise ValueError(f"milestone distribution mismatch: {dist}")
    idset=set(ids); graph={x:[] for x in ids}; edges=0
    for t in ts:
        for dep in t.get("dependencies",[]) or []:
            did=dep if isinstance(dep,str) else dep.get("task_id") or dep.get("id")
            edges+=1
            if did not in idset:raise ValueError(f"unresolved dependency: {t['id']} -> {did}")
            graph[t["id"]].append(did)
    visiting=set();done=set()
    def visit(n):
        if n in visiting:raise ValueError("dependency cycle")
        if n in done:return
        visiting.add(n)
        for d in graph[n]:visit(d)
        visiting.remove(n);done.add(n)
    for n in graph:visit(n)
    approved=sum(1 for t in ts if t.get("authority")=="APPROVED" or isinstance(t.get("authority"),dict) and t["authority"].get("status")=="APPROVED")
    proposed=sum(1 for t in ts if t.get("authority")=="PROPOSED" or isinstance(t.get("authority"),dict) and t["authority"].get("status")=="PROPOSED")
    if (approved,proposed)!=(29,303):raise ValueError(f"authority counts mismatch: {approved}/{proposed}")
    return {"tasks":len(ts),"milestones":len(ms),"distribution":dist,"dependencies":edges,"approved":approved,"proposed":proposed}
def replay_events(snapshot, lines, history_schema):
    """Replay validated append-only events from immutable task/milestone snapshots."""
    hv=Draft202012Validator(history_schema,format_checker=FormatChecker())
    state={"TASK":{k:dict(v) for k,v in snapshot["TASK"].items()},
           "MILESTONE":{k:dict(v) for k,v in snapshot["MILESTONE"].items()}}
    seen=set(); count=0
    for no,line in enumerate(lines,1):
        if not line.strip(): raise ValueError(f"blank history line {no}")
        try:e=json.loads(line)
        except Exception as ex:raise ValueError(f"invalid history JSON line {no}: {ex}")
        errs=list(hv.iter_errors(e))
        if errs:raise ValueError(f"history schema line {no}: {errs[0].message}")
        try:
            if str(uuid.UUID(e["event_id"]))!=e["event_id"]:raise ValueError()
        except Exception:raise ValueError(f"noncanonical event UUID line {no}")
        if e["event_id"] in seen:raise ValueError("duplicate event UUID")
        seen.add(e["event_id"]); typ=e["record_type"]; rid=e["record_id"]; field=e["field"]
        if rid not in state.get(typ,{}):raise ValueError(f"unknown record {typ}:{rid}")
        allowed=TF if typ=="TASK" else MF
        if field not in allowed:raise ValueError(f"field not allowed: {field}")
        et=e["event_type"]
        if et=="STATUS_CHANGED" and field!="status":raise ValueError("STATUS_CHANGED must target status")
        if et=="AUTHORITY_CHANGED" and field!="authority":raise ValueError("AUTHORITY_CHANGED must target authority")
        if et=="FIELD_UPDATED" and field in ("status","authority"):raise ValueError("dedicated event type required")
        rec=state[typ][rid]
        if e["previous_value"]==e["new_value"]:raise ValueError("no-op history event")
        if rec.get(field)!=e["previous_value"]:raise ValueError(f"previous_value mismatch at line {no}")
        rec[field]=e["new_value"];count+=1
    return state,count
def post(root,bp,hp):
    root=Path(root); k=root/"docs/kanban"; b=load(bp); s=load(k/"baseline.schema.json")
    Draft202012Validator.check_schema(s)
    errors=list(Draft202012Validator(s,format_checker=FormatChecker()).iter_errors(b))
    if errors:raise ValueError("baseline schema: "+errors[0].message)
    if not Path(hp).is_file():raise ValueError("history.jsonl missing")
    files={x["path"]:x for x in b["files"]}
    snap={}
    for typ, suffix, key in [("TASK","baseline-snapshots/tasks.json","tasks"),("MILESTONE","baseline-snapshots/milestones.json","milestones")]:
        matches=[p for p in files if p.endswith(suffix)]
        if len(matches)!=1:raise ValueError(f"files inventory must contain one {suffix}")
        rel=Path(matches[0])
        if rel.is_absolute() or ".." in rel.parts:raise ValueError("unsafe snapshot path")
        p=root/rel; item=files[matches[0]]
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=item["sha256"] or p.stat().st_size!=item["bytes"]:
            raise ValueError(f"snapshot hash/bytes mismatch: {rel}")
        rows=arr(load(p),key)
        if item.get("record_count") is not None and item["record_count"]!=len(rows):raise ValueError("snapshot record_count mismatch")
        snap[typ]={x["id"]:dict(x) for x in rows}
        if len(snap[typ])!=len(rows):raise ValueError("duplicate snapshot IDs")
    tasks=arr(load(k/"tasks.json"),"tasks"); ms=arr(load(k/"milestones.json"),"milestones")
    if len(tasks)!=b["record_counts"]["tasks"] or len(ms)!=b["record_counts"]["milestones"]:raise ValueError("register counts differ from baseline")
    lines=Path(hp).read_text(encoding="utf-8").splitlines()
    snap,count=replay_events(snap,lines,load(k/"history.schema.json"))
    current={"TASK":{x["id"]:x for x in tasks},"MILESTONE":{x["id"]:x for x in ms}}
    for typ in ("TASK","MILESTONE"):
        if set(current[typ])!=set(snap[typ]):raise ValueError(f"{typ} IDs differ from baseline snapshot")
        for rid in snap[typ]:
            if snap[typ][rid]!=current[typ][rid]:raise ValueError(f"{typ} {rid} differs from baseline + history")
    # Hash only immutable snapshot/supporting evidence. Canonical register and Markdown
    # hashes are historical metadata, not a requirement that mutable files never change.
    for rel,item in files.items():
        if rel in MUTABLE or rel.endswith("/tasks.json") or rel.endswith("/milestones.json") or rel.endswith("PROJECT_KANBAN.md"):continue
        p=Path(rel)
        if p.is_absolute() or ".." in p.parts:raise ValueError("unsafe baseline file path")
        full=root/p
        if not full.is_file() or hashlib.sha256(full.read_bytes()).hexdigest()!=item["sha256"] or full.stat().st_size!=item["bytes"]:
            raise ValueError(f"immutable evidence hash mismatch: {rel}")
    return {"tasks":len(tasks),"milestones":len(ms),"history_events":count}
def main():
    a=argparse.ArgumentParser();a.add_argument("--mode",choices=["pre-transition","candidate","post-transition"],required=True)
    a.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument("--candidate",type=Path)
    a.add_argument("--baseline",type=Path);a.add_argument("--history",type=Path);x=a.parse_args();k=x.repo/"docs/kanban"
    try:
        if x.mode=="pre-transition":
            if (k/"baseline.json").exists() or (k/"history.jsonl").exists():raise ValueError("baseline/history must be absent")
            print(f"PRE-TRANSITION PASS: tasks={len(arr(load(k/'tasks.json'),'tasks'))}; milestones={len(arr(load(k/'milestones.json'),'milestones'))}");return 0
        if x.mode=="candidate":
            if not x.candidate:raise ValueError("--candidate required")
            print("CANDIDATE PASS:",json.dumps(candidate(x.candidate),sort_keys=True));return 0
        print("POST-TRANSITION PASS:",json.dumps(post(x.repo,x.baseline or k/"baseline.json",x.history or k/"history.jsonl"),sort_keys=True));return 0
    except Exception as e:print("VALIDATION: FAILED");print("ERROR:",e);return 1
if __name__=="__main__":sys.exit(main())
