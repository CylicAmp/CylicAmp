#!/usr/bin/env python3
"""Igor v25 serialized cross-process checkpoint transactions, POSIX only.

Uses flock on a SEPARATE stable .lock inode; a temp file plus os.replace
and directory fsync for crash-resilient snapshot replacement. Not a formal
race detector. No global event-ID deduplication across evicted history.
"""
from __future__ import annotations
import contextlib
import hashlib
import json
import os
from pathlib import Path
import tempfile

try:
    import fcntl
except ImportError:
    fcntl=None

SCHEMA='igor.checkpoint.v25'
GENESIS='0'*64


def compact(data):
    return json.dumps(data,sort_keys=True,separators=(',',':'),ensure_ascii=True)


def hash_data(data):
    return hashlib.sha256(compact(data).encode('ascii')).hexdigest()


def chain_step(previous, position, event_id):
    return hashlib.sha256(f'{previous}|{position}|{event_id}'.encode('ascii')).hexdigest()


def initial():
    s={'schema':SCHEMA,'counter':0,'chain':GENESIS,'recent':[],
       'recent_max':24}
    s['content_sha256']=hash_data(s)
    return s


def validate(s):
    if not isinstance(s,dict) or s.get('schema')!=SCHEMA:
        raise ValueError('bad schema')
    sha=s.get('content_sha256')
    base={k:v for k,v in s.items() if k!='content_sha256'}
    if sha!=hash_data(base):raise ValueError('content hash mismatch')
    if not isinstance(s['counter'],int) or s['counter']<0:
        raise ValueError('bad counter')
    if len(s['recent'])>s['recent_max'] or s['recent_max']>64:
        raise ValueError('unbounded recent state')
    return s


@contextlib.contextmanager
def exclusive_lock(path):
    if fcntl is None: raise RuntimeError('POSIX flock required; fail closed on other platforms')
    lock_path=Path(str(path)+'.lock')
    lock_path.parent.mkdir(parents=True,exist_ok=True)
    with lock_path.open('a+b') as f:
        fcntl.flock(f.fileno(),fcntl.LOCK_EX)
        try:yield
        finally:fcntl.flock(f.fileno(),fcntl.LOCK_UN)


def _atomic_snapshot(path,s,inject_fault=False):
    path=Path(path)
    s={k:v for k,v in s.items() if k!='content_sha256'}
    s['content_sha256']=hash_data(s)
    # Named temp file in same directory permits atomic replace on the same filesystem
    fd,temp=tempfile.mkstemp(prefix=path.name+'.tmp-',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf8') as handle:
            handle.write(json.dumps(s,sort_keys=True,indent=2)+'\n')
            handle.flush();os.fsync(handle.fileno())
        if inject_fault: raise OSError('INJECTED_FAILURE_BEFORE_REPLACE')
        os.replace(temp,path)
        if hasattr(os,'O_DIRECTORY'):
            dfd=os.open(str(path.parent),os.O_RDONLY|os.O_DIRECTORY)
            try:os.fsync(dfd)
            finally:os.close(dfd)
    finally:
        if os.path.exists(temp):os.unlink(temp)
    return s


def transact(path,event_id,inject_fault=False):
    path=Path(path)
    if not isinstance(event_id,str) or not event_id or len(event_id)>160:
        raise ValueError('event id required, length<=160')
    with exclusive_lock(path):
        s=validate(json.loads(path.read_text())) if path.exists() else initial()
        idx=s['counter']+1
        nxt=dict(s)
        nxt['counter']=idx
        nxt['chain']=chain_step(s['chain'],idx,event_id)
        nxt['recent']=(s['recent']+[{'index':idx,'id':event_id}])[-s['recent_max']:]
        committed=_atomic_snapshot(path,nxt,inject_fault)
        return {'index':idx,'event_id':event_id,'chain':committed['chain']}


def read(path):
    path=Path(path)
    with exclusive_lock(path):
        return validate(json.loads(path.read_text())) if path.exists() else initial()

VALID_GRADES=frozenset({'PROVED','FINITE_VERIFIED','REFUTED','UNDEFINED','EXECUTION_FAILURE'})
VALID_NOVELTY=frozenset({'KNOWN','NEW_TO_EGOR','EXTERNAL_UNDETERMINED','PRIOR_ART_FOUND'})


def record_research_event(path, family, claim, grade, novelty, evidence_sha256):
    """Store a claim's CONTENT DIGEST in the serialized event-ID hash chain.

    The record doesn't establish correctness or originality. Both must be
    independently evaluated before this routine is called. It does not check
    global duplicate IDs (bounded retained memory); use one orchestrator for
    retries if globally exactly-once semantics are required.
    """
    if grade not in VALID_GRADES or novelty not in VALID_NOVELTY:
        raise ValueError('unknown evidence classification')
    if not isinstance(evidence_sha256,str) or len(evidence_sha256)!=64 or any(
        ch not in '0123456789abcdef' for ch in evidence_sha256):
        raise ValueError('evidence sha256 must be lowercase 64-character hex')
    claim_record={'family':str(family),'claim':str(claim),'grade':grade,
                  'novelty':novelty,'evidence_sha256':evidence_sha256}
    identity='claim:'+hash_data(claim_record)
    result=transact(path, identity)
    return {**result,'claim_sha256':identity.split(':')[1],
            'grade':grade,'novelty':novelty}
