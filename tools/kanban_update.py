#!/usr/bin/env python3
"""WP9.1 controlled, recoverable updates for existing Voyentra Kanban records."""
from __future__ import annotations
import argparse, base64, fcntl, hashlib, json, os, shutil, subprocess, sys, tempfile, uuid, stat
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
K=ROOT/'docs/kanban'
FILES=('docs/kanban/tasks.json','docs/kanban/milestones.json','docs/kanban/history.jsonl','docs/PROJECT_KANBAN.md')
TF={'workstream','title','description','priority','status','authority','dependencies','acceptance_criteria','evidence','source','owner','target_date','notes','record_kind'}
MF={'name','authority','status','status_source','execution_gate','description'}

def readj(p): return json.loads(p.read_text(encoding='utf-8'))
def dumpb(x): return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
def digest(b): return hashlib.sha256(b).hexdigest()
def fsyncdir(p):
    fd=os.open(p,os.O_RDONLY)
    try: os.fsync(fd)
    finally: os.close(fd)
def atomic(p,b):
    p.parent.mkdir(parents=True,exist_ok=True); t=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp')
    mode=stat.S_IMODE(p.stat().st_mode) if p.exists() else 0o664
    try:
        with t.open('xb') as f:
            os.fchmod(f.fileno(),mode)
            f.write(b); f.flush(); os.fsync(f.fileno())
        os.replace(t,p); fsyncdir(p.parent)
    finally:
        if t.exists(): t.unlink()
def state_root(root):
    git_meta=root/'.git'
    return (git_meta/'voyentra-kanban-state') if git_meta.is_dir() else (root/'.kanban-state')

def recover(root):
    jr=state_root(root)/'transactions'; done=[]
    if not jr.exists(): return done
    if jr.is_symlink() or not jr.is_dir(): raise RuntimeError('Unsafe transaction journal path')
    # A crash before publishing a complete journal leaves only private staging dirs.
    for orphan in sorted(x for x in jr.iterdir() if x.name.startswith('.txn-') and x.is_dir()):
        shutil.rmtree(orphan); fsyncdir(jr)
    for d in sorted(x for x in jr.iterdir() if x.is_dir()):
        jp=d/'transaction.json'
        if not jp.is_file(): raise RuntimeError(f'Incomplete transaction journal requires manual inspection: {d.name}')
        m=readj(jp); eid=m.get('event_id'); hp=root/'docs/kanban/history.jsonl'
        try:
            if not isinstance(eid,str) or str(uuid.UUID(eid))!=eid: raise ValueError()
        except (ValueError, AttributeError, TypeError):
            raise RuntimeError('Malformed transaction journal event ID')
        if not isinstance(m.get('files'),dict) or set(m['files'])!=set(FILES):
            raise RuntimeError('Malformed transaction journal file inventory')
        lines=hp.read_text(encoding='utf-8').splitlines() if hp.exists() else []
        committed=any(json.loads(x).get('event_id')==eid for x in lines if x.strip())
        for rel,v in m['files'].items():
            if rel not in FILES: raise RuntimeError('Unsafe path in transaction journal: '+str(rel))
            target=root/rel
            b=base64.b64decode(v['after'] if committed else v['before'],validate=True)
            expected=v['after_sha256'] if committed else v['before_sha256']
            if digest(b)!=expected: raise RuntimeError('Corrupt transaction journal: '+rel)
            if rel.endswith('history.jsonl'):
                current=target.read_bytes() if target.exists() else b''
                if current!=b: raise RuntimeError('History commit marker differs from journal; manual recovery required')
                continue
            if not target.exists() or target.read_bytes()!=b: atomic(target,b)
        shutil.rmtree(d); fsyncdir(jr); done.append(('ROLLED_FORWARD:' if committed else 'ROLLED_BACK:')+eid)
    return done

def stage_repo(root, td):
    s=Path(td)/'stage'; s.mkdir()
    for n in ('docs','tools'): shutil.copytree(root/n,s/n)
    shutil.copy2(root/'pyproject.toml',s/'pyproject.toml')
    return s

def validate_and_render(stage, root):
    env=os.environ.copy(); gd=root/'.git'
    if gd.exists(): env.update(GIT_DIR=str(gd),GIT_WORK_TREE=str(stage))
    cmds=[
      [sys.executable,str(stage/'tools/validate_kanban.py')],
      [sys.executable,str(stage/'tools/validate_kanban_transition.py'),'--mode','post-transition','--repo',str(stage)],
      [sys.executable,str(stage/'tools/render_kanban.py'),'--repo',str(stage),'--output-root',str(stage/'.kanban-render-output')],
    ]
    for c in cmds:
        p=subprocess.run(c,cwd=stage,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if p.returncode: raise RuntimeError('Validation/render failed:\n'+p.stdout)
    return (stage/'docs/PROJECT_KANBAN.md').read_bytes()

def run(a):
    root=ROOT.resolve(); lockp=state_root(root)/'update.lock'; lockp.parent.mkdir(parents=True,exist_ok=True)
    with lockp.open('a+') as lock:
      fcntl.flock(lock,fcntl.LOCK_EX); recovered=recover(root)
      before={r:(root/r).read_bytes() for r in FILES}
      typ=a.record_type; field=a.field; allowed=TF if typ=='TASK' else MF
      if field not in allowed: raise ValueError(f'Field not allowed for {typ}: {field}')
      if field in ('id','milestone_id'): raise ValueError('Identifiers and task milestone assignment are immutable')
      old=json.loads(a.expected_value_json); new=json.loads(a.value_json); refs=json.loads(a.evidence_json)
      if not isinstance(refs,list) or any(not isinstance(x,str) or not x.strip() for x in refs): raise ValueError('Evidence must be a JSON array of non-empty strings')
      if not a.actor.strip() or not a.reason.strip(): raise ValueError('Actor and reason are required')
      td=readj(K/'tasks.json'); md=readj(K/'milestones.json')
      rows=td['tasks'] if typ=='TASK' else md['milestones']; matches=[r for r in rows if r['id']==a.record_id]
      if len(matches)!=1: raise ValueError(f'Expected exactly one {typ} {a.record_id}; found {len(matches)}')
      rec=matches[0]
      if rec.get(field)!=old: raise ValueError('Optimistic concurrency conflict: current value differs from expected value')
      if old==new: raise ValueError('No-op update rejected')
      if rec.get('authority')=='PROPOSED' and field=='status' and new!='NOT_STARTED': raise ValueError('Proposed records must remain NOT_STARTED until approved')
      if field=='authority' and new=='APPROVED':
        if not refs: raise ValueError('Authority approval requires evidence references')
        if typ=='TASK':
          registered={e.get('reference') for e in rec.get('evidence',[])}
          if not set(refs).issubset(registered): raise ValueError('Task approval evidence references must exist in the task evidence register')
      if field=='status' and new=='COMPLETE':
        if rec.get('authority')!='APPROVED': raise ValueError('Proposed records cannot be completed')
        if not refs: raise ValueError('Completion requires evidence references')
        if typ=='TASK':
          verified=json.loads(a.verified_criteria_json) if a.verified_criteria_json else None
          criteria=rec.get('acceptance_criteria',[])
          if not isinstance(verified,list) or len(verified)!=len(criteria) or set(verified)!=set(criteria): raise ValueError('Completion requires verified criteria matching every acceptance criterion exactly')
          if rec.get('record_kind')!='TASK': raise ValueError('Grouped summaries cannot be independently completed')
          registered={e.get('reference') for e in rec.get('evidence',[])}
          if not set(refs).issubset(registered): raise ValueError('Completion evidence references must exist in the task evidence register')
      # Mutate isolated source copy and validate before touching live files.
      with tempfile.TemporaryDirectory(prefix='voyentra-kanban-stage-') as tmp:
        s=stage_repo(root,tmp); sp=s/'docs/kanban/tasks.json' if typ=='TASK' else s/'docs/kanban/milestones.json'
        doc=readj(sp); sr=doc['tasks'] if typ=='TASK' else doc['milestones']; target=next(x for x in sr if x['id']==a.record_id); target[field]=new
        atomic(sp,dumpb(doc))
        et='STATUS_CHANGED' if field=='status' else 'AUTHORITY_CHANGED' if field=='authority' else 'FIELD_UPDATED'
        eid=str(uuid.uuid4()); now=datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00','Z')
        event={'event_id':eid,'schema_version':'1.0','occurred_at':now,'event_type':et,'record_type':typ,'record_id':a.record_id,'field':field,'previous_value':old,'new_value':new,'reason':a.reason.strip(),'actor':a.actor.strip(),'evidence':refs,'git_reference':None}
        sh=s/'docs/kanban/history.jsonl'; atomic(sh,sh.read_bytes()+(json.dumps(event,ensure_ascii=False,separators=(',',':'))+'\n').encode())
        md_after=validate_and_render(s,root)
        after={
          'docs/kanban/tasks.json':(s/'docs/kanban/tasks.json').read_bytes(),
          'docs/kanban/milestones.json':(s/'docs/kanban/milestones.json').read_bytes(),
          'docs/kanban/history.jsonl':(s/'docs/kanban/history.jsonl').read_bytes(),
          'docs/PROJECT_KANBAN.md':md_after,
        }
      # Compare every source, preventing lost edits while staging.
      if any((root/r).read_bytes()!=before[r] for r in FILES): raise RuntimeError('Concurrent source modification detected; no files written')
      sr=state_root(root); sr.mkdir(parents=True,exist_ok=True)
      jr=sr/'transactions'; jr.mkdir(exist_ok=True)
      if jr.is_symlink() or not jr.is_dir(): raise RuntimeError('Unsafe transaction journal path')
      fsyncdir(sr); fsyncdir(sr.parent)
      j=jr/eid; pending=jr/('.txn-'+eid)
      pending.mkdir()
      mf={}
      for r in FILES:
        mf[r]={'before':base64.b64encode(before[r]).decode(),'before_sha256':digest(before[r]),'after':base64.b64encode(after[r]).decode(),'after_sha256':digest(after[r])}
      atomic(pending/'transaction.json',dumpb({'event_id':eid,'files':mf})); fsyncdir(pending)
      os.replace(pending,j); fsyncdir(jr)
      # Register/Markdown first; atomically replacing history is the commit marker.
      for r in ('docs/kanban/tasks.json','docs/kanban/milestones.json','docs/PROJECT_KANBAN.md'): atomic(root/r,after[r])
      atomic(root/'docs/kanban/history.jsonl',after['docs/kanban/history.jsonl'])
      shutil.rmtree(j); fsyncdir(jr)
      print(json.dumps({'result':'PASS','event_id':eid,'record_type':typ,'record_id':a.record_id,'field':field,'previous_value':old,'new_value':new,'recovery_actions':recovered,'files_updated':list(FILES),'git_commit_created':False,'git_push_performed':False},indent=2,ensure_ascii=False))
    return 0

def do_recover(_args):
    root=ROOT.resolve(); lockp=state_root(root)/'update.lock'; lockp.parent.mkdir(parents=True,exist_ok=True)
    with lockp.open('a+') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        actions=recover(root)
    print(json.dumps({'result':'PASS','recovery_actions':actions},indent=2))
    return 0

def main():
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
    u=sub.add_parser('update'); u.add_argument('--record-type',choices=('TASK','MILESTONE'),required=True); u.add_argument('--record-id',required=True); u.add_argument('--field',required=True)
    u.add_argument('--expected-value-json',required=True); u.add_argument('--value-json',required=True); u.add_argument('--reason',required=True); u.add_argument('--actor',required=True)
    u.add_argument('--evidence-json',default='[]'); u.add_argument('--verified-criteria-json'); u.set_defaults(func=run)
    r=sub.add_parser('recover',help='Recover an interrupted Kanban update transaction'); r.set_defaults(func=do_recover)
    a=p.parse_args()
    try: return a.func(a)
    except Exception as e: print(f'KANBAN UPDATE FAILED: {type(e).__name__}: {e}',file=sys.stderr); return 1
if __name__=='__main__': raise SystemExit(main())
