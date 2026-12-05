#!/usr/bin/env python3
"""Canonical Voyentra Kanban Markdown publisher; wraps the accepted WP8-C renderer."""
import argparse, datetime, hashlib, json, subprocess, sys, tempfile
from pathlib import Path

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",required=True); ap.add_argument("--candidate"); ap.add_argument("--output-root",required=True)
    a=ap.parse_args(); repo=Path(a.repo).resolve(); out=Path(a.output_root).resolve()
    source_md=repo/"docs/PROJECT_KANBAN.md"
    source_lines=source_md.read_text(encoding="utf-8").splitlines()
    revision=next((x for x in source_lines if x.startswith("- **Original tracker revision date:**")),None)
    if revision is None:
        old=next((x for x in source_lines if x.startswith("- **Last updated:**")),None)
        revision=("- **Original tracker revision date:** "+old.split(":**",1)[1].strip()) if old else "- **Original tracker revision date:** Not stated in source"
    renderer=repo/"tools/voyentra_markdown_renderer_v3.py"
    if not renderer.is_file(): raise SystemExit("accepted renderer missing")
    with tempfile.TemporaryDirectory(prefix="voyentra-render-") as td:
        if a.candidate:
            cand=Path(a.candidate).resolve()
        else:
            cand=Path(td)/"canonical-register-input"
            cand.mkdir()
            (cand/"tasks.proposed.json").write_bytes((repo/"docs/kanban/tasks.json").read_bytes())
            (cand/"milestones.proposed.json").write_bytes((repo/"docs/kanban/milestones.json").read_bytes())
            (cand/"migration-manifest.json").write_text(json.dumps({"source":"canonical-registers"})+"\n",encoding="utf-8")
        p=subprocess.run([sys.executable,str(renderer),"--repo",str(repo),"--candidate",str(cand),"--output-root",td],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if p.returncode: print(p.stdout); raise SystemExit(p.returncode)
        previews=list(Path(td).glob("voyentra-wp8c-markdown-renderer-v3-*/preview/PROJECT_KANBAN.proposed.md"))
        if len(previews)!=1: raise SystemExit("expected exactly one renderer preview")
        text=previews[0].read_text(encoding="utf-8")
    head=subprocess.run(["git","rev-parse","HEAD"],cwd=repo,text=True,stdout=subprocess.PIPE,check=True).stdout.strip()
    tasks=repo/"docs/kanban/tasks.json"; milestones=repo/"docs/kanban/milestones.json"
    stamp=datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
    lines=text.splitlines(); banner="> **TRANSITION PREVIEW — NOT CANONICAL.**"
    idx=[i for i,x in enumerate(lines) if x.startswith(banner)]
    if len(idx)!=1: raise SystemExit("preview banner mismatch")
    lines.pop(idx[0])
    reps={"- **Document status:** Transition preview — non-canonical":"- **Document status:** Canonical — generated from structured registers",
    "- **Canonical authority:** Existing `docs/PROJECT_KANBAN.md` remains authoritative; this preview has no canonical status.":"- **Canonical authority:** `docs/kanban/tasks.json` and `docs/kanban/milestones.json` are canonical; this Markdown file is generated output."}
    for old,new in reps.items():
        if lines.count(old)!=1: raise SystemExit("canonical metadata mismatch: "+old)
        lines[lines.index(old)]=new
    rev_ix=[i for i,x in enumerate(lines) if x.startswith("- **Original tracker revision date:**")]
    if len(rev_ix)!=1: raise SystemExit("original revision metadata missing")
    lines[rev_ix[0]]=revision
    prefixes={"- **Preview generated:**":f"- **Canonical tracker generated:** {stamp}","- **Source Git HEAD:**":f"- **Source Git HEAD:** `{head}`","- **Candidate task register SHA-256:**":f"- **Canonical task register SHA-256:** `{sha(tasks)}`","- **Candidate milestone register SHA-256:**":f"- **Canonical milestone register SHA-256:** `{sha(milestones)}`"}
    for prefix,value in prefixes.items():
        ix=[i for i,x in enumerate(lines) if x.startswith(prefix)]
        if len(ix)!=1: raise SystemExit("metadata prefix mismatch: "+prefix)
        lines[ix[0]]=value
    result="\n".join(lines).rstrip()+"\n"
    if "TRANSITION PREVIEW — NOT CANONICAL" in result or "preview has no canonical status" in result: raise SystemExit("preview-only language remains")
    target=repo/"docs/PROJECT_KANBAN.md"; tmp=target.with_suffix(".md.wp8i-tmp")
    tmp.write_text(result,encoding="utf-8",newline="\n"); tmp.replace(target)
    out.mkdir(parents=True,exist_ok=True); (out/"canonical-render.json").write_text(json.dumps({"result":"PASS","output":str(target),"sha256":sha(target),"generated_at":stamp},indent=2)+"\n")
    print("CANONICAL RENDER PASS",target,sha(target))
if __name__=="__main__": main()
