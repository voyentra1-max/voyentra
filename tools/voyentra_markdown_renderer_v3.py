#!/usr/bin/env python3
"""Voyentra WP8-C v2: task-level deterministic Markdown tracker renderer.
Read-only against repository/candidate; writes only to --output-root.
"""
import argparse, json, hashlib, zipfile, datetime, platform, sys, subprocess, re
from pathlib import Path
from collections import Counter

def sha_file(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def load_json(p): return json.loads(p.read_text(encoding="utf-8"))
def records(obj,key): return obj.get(key,[]) if isinstance(obj,dict) else obj
def md(v):
    if v is None: return ""
    return str(v).replace("|","\\|").replace("\r"," ").replace("\n"," ").strip()
def git(cmd,repo):
    try:
        r=subprocess.run(cmd,cwd=repo,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=20)
        return {"returncode":r.returncode,"output":r.stdout.strip()}
    except Exception as e: return {"error":f"{type(e).__name__}: {e}"}

def section_bounds(text, heading):
    lines=text.splitlines()
    found=[i for i,x in enumerate(lines) if x.strip()==heading]
    if len(found)!=1: raise ValueError(f"Expected exactly one '{heading}' heading; found {len(found)}")
    start=found[0]
    end=next((i for i in range(start+1,len(lines)) if re.match(r"^##\s+",lines[i])),len(lines))
    return lines,start,end

def replace_section(text,heading,replacement):
    lines,start,end=section_bounds(text,heading)
    return "\n".join(lines[:start]+replacement.splitlines()+lines[end:]).rstrip()+"\n"

def render_overview(milestones,tasks):
    count=Counter(t["milestone_id"] for t in tasks)
    auth={m["id"]:Counter(t["authority"] for t in tasks if t["milestone_id"]==m["id"]) for m in milestones}
    out=["## 3. Milestone Overview","","<!-- GENERATED: milestone-overview -->",
      "| Milestone | Scope | Authority | Status | Tasks | Approved / Proposed |",
      "|---|---|---|---|---:|---:|"]
    for m in milestones:
        c=auth[m["id"]]
        out.append(f"| {m['id']} | {md(m.get('name'))} | {md(m.get('authority'))} | {md(m.get('status'))} | {count[m['id']]} | {c['APPROVED']} / {c['PROPOSED']} |")
    out += ["","<!-- END GENERATED: milestone-overview -->"]
    return "\n".join(out)

def render_future(milestones,tasks):
    out=["## 6. Future Milestones","",
      "The following M3–M11 roadmap is the proposed successor roadmap represented by the structured migration candidate. These milestones remain **PROPOSED** and **NOT_STARTED**. Their inclusion in this preview does not authorize execution. M3 execution remains gated by M2 completion and formal handover approval. Milestones are delivered sequentially.","",
      "<!-- GENERATED: future-roadmap -->"]
    for m in milestones:
        mid=m["id"]
        if mid in ("M1","M2"): continue
        related=sorted([t for t in tasks if t["milestone_id"]==mid],key=lambda t:t["id"])
        approved=sum(t.get("authority")=="APPROVED" for t in related)
        proposed=sum(t.get("authority")=="PROPOSED" for t in related)
        out += [f"### {mid} — {md(m.get('name'))}","",
          f"- **Authority:** {md(m.get('authority'))}",
          f"- **Status:** {md(m.get('status'))}",
          f"- **Task records:** {len(related)} ({approved} approved; {proposed} proposed)",
          f"- **Description:** {md(m.get('description'))}","",
          f"#### {mid} Task Register","",
          "| Task ID | Workstream | Task | Priority | Status | Dependencies |",
          "|---|---|---|---|---|---|"]
        for t in related:
            dep=", ".join(t.get("dependencies",[])) or "—"
            out.append(f"| `{md(t.get('id'))}` | {md(t.get('workstream'))} | {md(t.get('title'))} | {md(t.get('priority'))} | {md(t.get('status'))} | {md(dep)} |")
        out.append("")
    out += ["<!-- END GENERATED: future-roadmap -->"]
    return "\n".join(out)

def render_m2_supplement(tasks, original):
    existing = set()
    for line in original.splitlines():
        match = re.match(r"^\|\s*`?(M2(?:\.[A-Z0-9]+)+(?:\.[0-9]+)*)`?\s*\|", line)
        if match:
            existing.add(match.group(1))
    missing = sorted([t for t in tasks if t["milestone_id"] == "M2" and t["id"] not in existing], key=lambda t: t["id"])
    if not missing:
        return "", [], existing
    out = [
        "### Additional M2 Task Records (generated)", "",
        "The following M2 task records were present in the structured candidate but did not have an individual task row in the existing Markdown tracker.", "",
        "| Task ID | Workstream | Task | Priority | Status | Dependencies |",
        "|---|---|---|---|---|---|"
    ]
    for t in missing:
        dep = ", ".join(t.get("dependencies", [])) or "—"
        out.append(f"| `{md(t.get('id'))}` | {md(t.get('workstream'))} | {md(t.get('title'))} | {md(t.get('priority'))} | {md(t.get('status'))} | {md(dep)} |")
    return "\n".join(out), [t["id"] for t in missing], existing

def insert_before_heading(text, heading, block):
    if text.count(heading) != 1:
        raise ValueError(f"Expected exactly one insertion heading: {heading}")
    if not block:
        return text
    return text.replace("\n" + heading, "\n" + block + "\n\n" + heading, 1)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",required=True); ap.add_argument("--candidate",required=True); ap.add_argument("--output-root",required=True)
    a=ap.parse_args()
    repo=Path(a.repo).resolve(); cand=Path(a.candidate).resolve()
    stamp=datetime.datetime.now().astimezone()
    out=Path(a.output_root).resolve()/f"voyentra-wp8c-markdown-renderer-v3-{stamp.strftime('%Y%m%d-%H%M%S')}"
    for d in ("preview","reports","logs","generator"): (out/d).mkdir(parents=True,exist_ok=True)
    source=repo/"docs/PROJECT_KANBAN.md"
    taskfile=cand/"tasks.proposed.json"; milefile=cand/"milestones.proposed.json"; manifestfile=cand/"migration-manifest.json"
    for f in (source,taskfile,milefile,manifestfile):
        if not f.is_file(): raise FileNotFoundError(f"Missing required source: {f}")
    original=source.read_text(encoding="utf-8")
    tasks=records(load_json(taskfile),"tasks"); milestones=records(load_json(milefile),"milestones")
    manifest=load_json(manifestfile)
    if len(tasks)!=332 or len(milestones)!=11: raise ValueError(f"Unexpected candidate counts: tasks={len(tasks)}, milestones={len(milestones)}")
    ids=[t.get("id") for t in tasks]
    if len(ids)!=len(set(ids)): raise ValueError("Duplicate task IDs in candidate")
    expected_counts={"M1":7,"M2":30,"M3":22,"M4":43,"M5":32,"M6":30,"M7":30,"M8":27,"M9":42,"M10":27,"M11":42}
    counts=Counter(t.get("milestone_id") for t in tasks)
    if dict(counts)!=expected_counts: raise ValueError(f"Task distribution mismatch: {dict(counts)}")
    m_ids=[m.get("id") for m in milestones]
    if m_ids!=[f"M{i}" for i in range(1,12)]: raise ValueError(f"Unexpected milestone order: {m_ids}")
    for m in milestones:
        if m["id"] not in ("M1","M2") and (m.get("authority")!="PROPOSED" or m.get("status")!="NOT_STARTED"):
            raise ValueError(f"Future milestone authority/status invalid: {m['id']}")
    task_ids=set(ids)
    unresolved=[(t["id"],d) for t in tasks for d in t.get("dependencies",[]) if d not in task_ids]
    if unresolved: raise ValueError(f"Unresolved dependencies in candidate: {unresolved[:20]}")
    # Verify legacy metadata block and preserve the original revision date.
    old_updated=re.search(r"(?m)^- \*\*Last updated:\*\* (.+)$",original)
    original_revision=old_updated.group(1).strip() if old_updated else "Not stated in source"
    title="# Voyentra — Master Project Kanban"
    if original.count(title)!=1: raise ValueError("Expected exactly one document title")
    banner=(title+"\n\n> **TRANSITION PREVIEW — NOT CANONICAL.** This proposed tracker is generated from the un-applied JSON migration candidate. "
            "The existing `docs/PROJECT_KANBAN.md` remains authoritative until ADR-0004 transition gates pass and the source-of-truth transition is explicitly authorized.\n")
    draft=original.replace(title,banner,1)
    # Replace document metadata lines without mutating the original source.
    metadata=[
      "- **Document status:** Transition preview — non-canonical",
      "- **Owner:** Project Owner / Principal Technology Architect",
      f"- **Original tracker revision date:** {md(original_revision)}",
      f"- **Preview generated:** {stamp.isoformat(timespec='seconds')}",
      "- **Canonical authority:** Existing `docs/PROJECT_KANBAN.md` remains authoritative; this preview has no canonical status.",
      f"- **Source Git HEAD:** `{git(['git','rev-parse','HEAD'],repo).get('output','UNKNOWN')}`",
      f"- **Source Markdown SHA-256:** `{sha_file(source)}`",
      f"- **Candidate task register SHA-256:** `{sha_file(taskfile)}`",
      f"- **Candidate milestone register SHA-256:** `{sha_file(milefile)}`"
    ]
    lines=draft.splitlines()
    # Replace the contiguous metadata list immediately after title/banner and before section 1.
    sec1=next((i for i,x in enumerate(lines) if x.strip()=="## 1. Project Delivery Rules"),None)
    if sec1 is None: raise ValueError("Cannot locate Project Delivery Rules boundary")
    meta_start=next((i for i in range(1,sec1) if lines[i].startswith("- **Document status:**")),None)
    if meta_start is None: raise ValueError("Cannot locate document metadata block")
    lines=lines[:meta_start]+metadata+[""]+lines[sec1:]
    draft="\n".join(lines).rstrip()+"\n"
    draft=replace_section(draft,"## 3. Milestone Overview",render_overview(milestones,tasks))
    m2_supplement, missing_m2_ids, existing_m2_ids = render_m2_supplement(tasks, original)
    draft=insert_before_heading(draft,"## 6. Future Milestones",m2_supplement)
    draft=replace_section(draft,"## 6. Future Milestones",render_future(milestones,tasks))
    preview=out/"preview/PROJECT_KANBAN.proposed.md"
    preview.write_text(draft,encoding="utf-8")
    # Re-render independently and compare bytes.
    draft2=original.replace(title,banner,1)
    lines2=draft2.splitlines()
    sec1b=next(i for i,x in enumerate(lines2) if x.strip()=="## 1. Project Delivery Rules")
    msb=next(i for i in range(1,sec1b) if lines2[i].startswith("- **Document status:**"))
    lines2=lines2[:msb]+metadata+[""]+lines2[sec1b:]
    draft2="\n".join(lines2).rstrip()+"\n"
    draft2=replace_section(draft2,"## 3. Milestone Overview",render_overview(milestones,tasks))
    draft2=insert_before_heading(draft2,"## 6. Future Milestones",m2_supplement)
    draft2=replace_section(draft2,"## 6. Future Milestones",render_future(milestones,tasks))
    checks=[]
    def ck(n,ok,detail): checks.append({"check":n,"passed":bool(ok),"detail":detail})
    ck("deterministic_render",draft==draft2,"Independent render passes are byte-identical")
    h2=[x.strip() for x in draft.splitlines() if x.startswith("## ")]
    ck("unique_second_level_headings",len(h2)==len(set(h2)),str(h2))
    required=["## 1. Project Delivery Rules","## 2. Environment Policy","## 3. Milestone Overview","## 4. Milestone 1 — Workstation and Infrastructure","## 5. Milestone 2 — Codebase and Release Management","## 6. Future Milestones","## 7. Change Control"]
    ck("required_sections_once",all(h2.count(x)==1 for x in required),str(h2))
    ck("metadata_authority_consistent","non-canonical" in draft and "has no canonical status" in draft and "single source of truth for milestone and workstream status" not in draft,"Preview authority clearly distinguished from canonical Markdown")
    ck("revision_and_generation_dates_separated",f"Original tracker revision date:** {md(original_revision)}" in draft and "Preview generated:**" in draft,"Original revision date and preview timestamp are separate")
    ck("task_rows_complete",sum(1 for line in draft.splitlines() if re.match(r"^\| `M(?:3|4|5|6|7|8|9|10|11)\.",line))==sum(expected_counts[f"M{i}"] for i in range(3,12)), "All 295 M3–M11 task records rendered")
    ck("task_ids_exactly_once",all(draft.count(f"| `{t['id']}` |")==1 for t in tasks if t["milestone_id"] not in ("M1","M2")),"Every future task ID appears exactly once")
    m2_rows = set()
    for line in draft.splitlines():
        match = re.match(r"^\|\s*`?(M2(?:\.[A-Z0-9]+)+(?:\.[0-9]+)*)`?\s*\|", line)
        if match: m2_rows.add(match.group(1))
    expected_m2 = {t["id"] for t in tasks if t["milestone_id"] == "M2"}
    ck("all_m2_task_records_rendered", expected_m2.issubset(m2_rows), f"{len(expected_m2 & m2_rows)}/{len(expected_m2)} M2 task IDs have individual rows")
    ck("m2_supplement_only_adds_missing_records", set(missing_m2_ids).isdisjoint(existing_m2_ids) and set(missing_m2_ids).issubset(expected_m2), f"Added only missing M2 task records: {missing_m2_ids}")
    ck("dependencies_rendered",all(((", ".join(t.get("dependencies",[])) or "—") in draft) for t in tasks if t["milestone_id"] not in ("M1","M2")),"Each future task dependency list appears in the generated register")
    ck("obsolete_instruction_removed","M3 and subsequent milestones will be defined in detail only after M2 is completed" not in draft,"Obsolete roadmap instruction absent")
    ck("no_literal_backslash_n",r"\n" not in draft,"No literal backslash-n sequences")
    ck("change_control_preserved",draft[draft.index("## 7. Change Control"):]==original[original.index("## 7. Change Control"):],"Change Control remains byte-identical")
    for marker in ["## 1. Project Delivery Rules","## 2. Environment Policy","## 4. Milestone 1 — Workstation and Infrastructure","## 5. Milestone 2 — Codebase and Release Management"]:
        a0=original.index(marker); a1=original.find("\n## ",a0+1); a1=len(original) if a1<0 else a1
        b0=draft.index(marker); b1=draft.find("\n## ",b0+1); b1=len(draft) if b1<0 else b1
        if marker.startswith("## 5."):
            supplement_start = draft.find("### Additional M2 Task Records (generated)")
            compared = draft[b0:supplement_start].rstrip()+"\n" if supplement_start >= 0 else draft[b0:b1]
            ck("preserved_"+marker,original[a0:a1]==compared,marker+" original content preserved; supplement additive")
        else:
            ck("preserved_"+marker,original[a0:a1]==draft[b0:b1],marker+" preserved byte-for-byte")
    ck("future_milestones_proposed",all(m.get("authority")=="PROPOSED" and m.get("status")=="NOT_STARTED" for m in milestones if m["id"] not in ("M1","M2")),"M3–M11 remain proposed/not started")
    report={"result":"PASS" if all(c["passed"] for c in checks) else "FAIL","checks":checks,
      "task_count":len(tasks),"milestone_count":len(milestones),"future_task_count":sum(expected_counts[f"M{i}"] for i in range(3,12)),"m2_supplement_task_ids":missing_m2_ids,
      "milestone_task_counts":dict(counts),"unresolved_dependency_count":len(unresolved),
      "original_tracker_revision_date":original_revision,"preview_generated":stamp.isoformat(timespec="seconds"),
      "source_markdown_sha256":sha_file(source),"candidate_task_sha256":sha_file(taskfile),
      "candidate_milestone_sha256":sha_file(milefile),"preview_sha256":sha_file(preview),
      "migration_manifest_sha256":sha_file(manifestfile),
      "note":"Preview only. The existing Markdown remains canonical until explicit ADR-0004 transition authorization."}
    (out/"reports/renderer-validation.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"reports/renderer-validation.txt").write_text(report["result"]+"\n"+"\n".join(f"[{'PASS' if c['passed'] else 'FAIL'}] {c['check']}: {c['detail']}" for c in checks)+"\n",encoding="utf-8")
    (out/"reports/git-state.json").write_text(json.dumps({k:git(cmd,repo) for k,cmd in {
      "branch":["git","branch","--show-current"],"head":["git","rev-parse","HEAD"],
      "status":["git","status","--short"],"tracked_diff":["git","diff","--stat"],"staged_diff":["git","diff","--cached","--stat"]}.items()},indent=2)+"\n")
    (out/"generator/voyentra_markdown_renderer_v2.py").write_text(Path(__file__).read_text(encoding="utf-8"),encoding="utf-8")
    (out/"HANDOVER.md").write_text(
      "# Voyentra WP8-C — Markdown Renderer v3\n\n"
      f"**Automated validation: {report['result']}**\n\n"
      "This preview adds explicit non-canonical authority metadata, separates the original tracker revision date from preview generation time, and renders task-level tables for all 295 M3–M11 records (ID, workstream, title, priority, status and dependencies), plus missing M2 task records. "
      "The renderer replaces only the verified Milestone Overview and Future Milestones sections. Existing governance, M1, M2 and Change Control content is preserved; missing M2 task rows are added as a clearly marked supplement.\n\n"
      "Review order:\n1. `preview/PROJECT_KANBAN.proposed.md`\n2. `reports/renderer-validation.txt`\n3. `reports/renderer-validation.json`\n4. `reports/git-state.json`\n5. `generator/voyentra_markdown_renderer_v2.py`\n\n"
      "This remains a preview and renderer prototype, not production transition approval. No repository files were modified.\n",encoding="utf-8")
    (out/"logs/environment.txt").write_text(f"Python={sys.version}\nPlatform={platform.platform()}\n",encoding="utf-8")
    zp=out.with_suffix(".zip")
    def pack():
        with zipfile.ZipFile(zp,"w",zipfile.ZIP_DEFLATED) as z:
            for f in out.rglob("*"):
                if f.is_file() and f!=zp:z.write(f,f.relative_to(out.parent))
    pack()
    with zipfile.ZipFile(zp) as z:
        if z.testzip():raise RuntimeError("ZIP integrity failure")
    (out/"logs/delivery-verification.txt").write_text(f"ZIP={zp}\nBYTES={zp.stat().st_size}\nZIP_TEST=PASS\nRENDERER_RESULT={report['result']}\n",encoding="utf-8")
    pack()
    with zipfile.ZipFile(zp) as z:
        if z.testzip():raise RuntimeError("Final ZIP integrity failure")
    print(f"RESULT={report['result']}")
    print(f"OUTPUT_DIR={out}")
    print(f"ZIP={zp}")
    print(f"ZIP_BYTES={zp.stat().st_size}")
if __name__=="__main__":main()
