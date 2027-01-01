#!/usr/bin/env python3
"""Igor/Egor v26: bounded recursive *evidence interrogation* of user-supplied S8.

This is a transparent programmed research workflow, not a trained model. The
scheduler chooses from a finite set of questions and generates child questions
from completed questions, using source-checked factual fixtures. No live site
scraping or claims of previously unknown discoveries. Hash-chained checkpoint
writes use the v25 implementation without altering previous release files.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import tempfile
import random
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

from igor_checkpoint_v25 import read as checkpoint_read, record_research_event

SCHEMA = 'igor.s8.recursive-inquiry.v26'
SOURCES = {
 'mcdonald_cranor_2008':'https://lorrie.cranor.org/pubs/readingPolicyCost-authorDraft.pdf',
 'obar_oeldorf_hirsch_2018':'https://www.tandfonline.com/doi/abs/10.1080/1369118x.2018.1486870',
 'privacy_paradox_review':'https://www.sciencedirect.com/science/article/pii/S0167404815001017',
 'ftc_2010':'https://search.ftc.gov/news-events/news/press-releases/2010/12/ftc-staff-issues-privacy-report-offers-framework-consumers-businesses-policymakers',
 'ftc_dark_patterns_2022':'https://www.ftc.gov/reports/bringing-dark-patterns-light',
 'openai_api_data_controls':'https://developers.openai.com/api/docs/guides/your-data',
}

# These fixtures transcribe selected published facts, NOT newly measured quantities.
FACTS = {
 'annual_read_hours_2008':244,
 'annual_national_opportunity_cost_2008_usd':781_000_000_000,
 'namedrop_sample_n':543,
 'namedrop_privacy_policy_quick_join_fraction_approx':.74,
 'namedrop_gotcha_missed_fraction_approx':.98,
 'namedrop_non_quick_privacy_policy_read_seconds_mean':73,
 'namedrop_policy_read_min_minutes':29,
 'namedrop_policy_read_max_minutes':32,
 'api_default_abuse_log_max_days':30,
}

@dataclass(frozen=True)
class Question:
    id: str
    parent: str | None
    depth: int
    priority: int
    question: str
    handler: str

TASKS = {
 'S8.burden': (None, 90, 'How large was modeled privacy-policy reading burden?', 'burden'),
 'S8.missing': (None, 90, 'What fraction missed planted clauses in the experimental sample?', 'missing'),
 'S8.intent': (None, 99, 'Does document length establish intentional concealment?', 'intent'),
 'S8.privacy': (None, 75, 'Does a privacy paradox establish individual informed forfeiture?', 'privacy'),
 'S8.api': (None, 98, 'Does the API page actually promise no storage?', 'api'),
 'S8.ftc': (None, 91, 'Does FTC policy make disclosure the only safe harbor?', 'ftc'),
 'S8.burden.scope': ('S8.burden', 82, 'May 2008 modeled costs be presented as present-day measurements?', 'burden_scope'),
 'S8.burden.mechanism': ('S8.burden', 81, 'Does 244 hours prove time literally does not exist?', 'burden_mechanism'),
 'S8.missing.denominator': ('S8.missing', 96, 'Is 2% the overall comprehension rate?', 'denominator'),
 'S8.missing.reading': ('S8.missing', 83, 'How does 73 seconds compare to 29-32 minutes?', 'reading'),
 'S8.missing.intersection': ('S8.missing', 87, 'What joint-rate bounds follow from the two sample percentages?', 'intersection'),
 'S8.missing.association': ('S8.missing.intersection', 94, 'Can the sign of association be inferred from the marginals?', 'association'),
 'S8.intent.alternatives': ('S8.intent', 82, 'Which hypotheses also predict long unread notices?', 'alternatives'),
 'S8.intent.test': ('S8.intent.alternatives', 88, 'Which experiment can separate effects of length from intent?', 'intent_test'),
 'S8.intent.identifiability': ('S8.intent.alternatives', 95, 'Does the same observed behavior identify provider motive?', 'identifiability'),
 'S8.api.training': ('S8.api', 86, 'Is the API used for training by default?', 'api_training'),
 'S8.api.comparison': ('S8.api', 91, 'Does API wording alone prove audience-targeted manipulation?', 'api_comparison'),
 'S8.ftc.operational': ('S8.ftc', 76, 'Which measurable features would test an actual disclosure gap?', 'ftc_operational'),
 'S8.privacy.scope': ('S8.privacy', 65, 'May one study be generalized to everyone?', 'scope'),
 'S8.evidence.test': ('S8.intent.test', 69, 'What research outcome would falsify the stronger causal hypothesis?', 'falsifier'),
}

# A result type evaluates the accuracy of the precise claim under examination:
# SUPPORTED, MODEL_DERIVED, CORRECTED, REFUTED, OPEN, TEST_DESIGN.
RESULT_TYPES = frozenset({'SUPPORTED','MODEL_DERIVED','CORRECTED','REFUTED','OPEN','TEST_DESIGN'})


def evaluate(qid: str) -> dict:
    f=FACTS
    if qid=='S8.burden':
        return dict(grade='SUPPORTED', claim='2008 model estimated 244 annual reading hours and $781 billion national opportunity cost',
          detail='Conditional model using 2008-era website-use and time-value inputs; not observed reading behavior.',
          evidence=['mcdonald_cranor_2008'], metrics={'daily_minutes':round(f['annual_read_hours_2008']*60/365,8), 'historical_2008_usd':f['annual_national_opportunity_cost_2008_usd']})
    if qid=='S8.missing':
        return dict(grade='SUPPORTED',claim='In the NameDrop experiment (N=543), approximately 74% quick-joined and 98% missed planted TOS gotchas',
          detail='Rates belong to one experimental sample and different measured outcomes (PP quick join; TOS gotchas).',
          evidence=['obar_oeldorf_hirsch_2018'],metrics={'sample_n':543,'PP_quick_join_approx':.74,'TOS_missed_gotchas_approx':.98})
    if qid=='S8.intent':
        return dict(grade='OPEN',claim='Providers deliberately make agreements long in order to keep them unread',
          detail='Length and low readership demonstrate an effect, not purpose; cannot infer specific actors\' motives from these studies.',
          evidence=['mcdonald_cranor_2008','obar_oeldorf_hirsch_2018'])
    if qid=='S8.privacy':
        return dict(grade='CORRECTED',claim='Privacy paradox is studied, but individual informed forfeiture is not established by accepting a notice',
          detail='Literature includes supporting and challenging evidence; consent, knowledge, and actual disclosure are distinct outcomes.',
          evidence=['privacy_paradox_review'])
    if qid=='S8.api':
        return dict(grade='REFUTED',claim='API inputs are never persistently stored as a general default policy',
          detail='The published API documentation allows up to 30 days of default abuse monitoring logs and some persistent application state. ZDR requires eligibility/approval and has exceptions.',
          evidence=['openai_api_data_controls'],metrics={'default_max_abuse_log_days':f['api_default_abuse_log_max_days']})
    if qid=='S8.ftc':
        return dict(grade='REFUTED',claim='Disclosure is the only safe harbor under a general FTC steering doctrine',
          detail='FTC guidance covers deceptive interfaces, timing, informed choice and underlying conduct; disclosure alone is not a universal safe harbor.',
          evidence=['ftc_2010','ftc_dark_patterns_2022'])
    if qid=='S8.burden.scope':
        return dict(grade='CORRECTED',claim='244 annual hours / $781B can be reported as current measurements',
          detail='They are modeled estimates from the 2008 study, not automatically applicable to 2026.',evidence=['mcdonald_cranor_2008'])
    if qid=='S8.burden.mechanism':
        return dict(grade='CORRECTED',claim='244 reading hours means no human can possibly read any notice',
          detail='The point estimate equals about 40.11 minutes/day under its model. A substantial burden is not a logical impossibility for every individual.',
          evidence=['mcdonald_cranor_2008'], metrics={'modeled_daily_minutes':round(244*60/365,8)})
    if qid=='S8.missing.denominator':
        return dict(grade='REFUTED',claim='2% is the general privacy-policy comprehension rate',
          detail='Approximately 2% noticed planted clauses in the NameDrop experiment; this is neither a standardized comprehension score nor an estimate for everyone.',
          evidence=['obar_oeldorf_hirsch_2018'])
    if qid=='S8.missing.reading':
        shortest=73/(32*60); longest=73/(29*60)
        return dict(grade='MODEL_DERIVED',claim='Observed 73-second average is ~3.8%-4.2% of estimated full PP reading time',
          detail='Ratio of times, NOT comprehension or fraction of text read. Rates based on NameDrop non-quick-join subset.',
          evidence=['obar_oeldorf_hirsch_2018'],metrics={'time_ratio_min_pct':round(shortest*100,6),'time_ratio_max_pct':round(longest*100,6)})
    if qid=='S8.missing.intersection':
        a,b=.74,.98
        return dict(grade='MODEL_DERIVED',claim='At least ~72% and at most ~74% of NameDrop participants were both PP quick-joiners and TOS gotcha-missers',
          detail='Fréchet bounds for two approximately reported marginals in the same experimental sample; not a causal association. Approximate inputs imply approximate bounds.',
          evidence=['obar_oeldorf_hirsch_2018'],metrics={'lower_fraction_approx':round(max(0,a+b-1),8),'upper_fraction_approx':round(min(a,b),8)})
    if qid=='S8.missing.association':
        # Same sample, but the published marginals alone do NOT fix a joint table.
        a,b=.74,.98
        independent=a*b
        lo=max(0,a+b-1);hi=min(a,b)
        return dict(grade='MODEL_DERIVED',claim='Reported marginals cannot even establish the sign of association between skipping PP and missing TOS gotchas',
          detail='All negative, zero and positive covariance tables are compatible with the approximate marginal proportions. It would be an error to infer individual causal pathways from these two percentages.',
          evidence=['obar_oeldorf_hirsch_2018'],metrics={'joint_min_approx':round(lo,8),'joint_if_independent':round(independent,8),'joint_max_approx':round(hi,8),
          'covariance_min_approx':round(lo-independent,8),'covariance_max_approx':round(hi-independent,8)})
    if qid=='S8.intent.alternatives':
        return dict(grade='OPEN',claim='Length reflects malicious hiding rather than legal coverage, product complexity, risk management, or accumulated amendments',
          detail='Several causal models predict lengthy notices and low readership; these two observables do not distinguish among the models.',
          evidence=['mcdonald_cranor_2008','ftc_2010'])
    if qid=='S8.intent.identifiability':
        return dict(grade='MODEL_DERIVED',claim='Long policies and low readership do not identify the causal motive of the author',
          detail='Observational equivalence: a deliberate-obscuring model and a complexity/legal-risk model can both produce long notices with low reading rates. Only evidence distinguishing them permits causal attribution.',
          evidence=['mcdonald_cranor_2008','ftc_2010'],metrics={'identified_motive':False,'equivalent_models_conceptual':2})
    if qid=='S8.intent.test':
        return dict(grade='TEST_DESIGN',claim='Randomize equivalent disclosures into long/short/layered formats',
          detail='Pre-register measures: reading/attention, recall of material terms, retention of choices, and actual data-sharing settings. Hold underlying terms constant. Format effects do not establish original author intent.',
          evidence=['ftc_2010','ftc_dark_patterns_2022'])
    if qid=='S8.api.training':
        return dict(grade='SUPPORTED',claim='API data are not used for model training by default, absent opt-in',
          detail='Distinct from data storage and abuse-monitoring retention.',evidence=['openai_api_data_controls'])
    if qid=='S8.api.comparison':
        return dict(grade='OPEN',claim='Different API and consumer disclosures prove intentional exploitation by audience',
          detail='Documentation supports difference in stated terms; intent requires comparable product terms, incentives, temporal controls and design evidence.',
          evidence=['openai_api_data_controls','ftc_dark_patterns_2022'])
    if qid=='S8.ftc.operational':
        return dict(grade='TEST_DESIGN',claim='Audit gap between interface promise, actual settings and measured processing behavior',
          detail='Record exact product/version/date, enrollment defaults, user choices, collection/retention behavior, and policy text. Legal assessment requires applicable facts/law.',
          evidence=['ftc_dark_patterns_2022'])
    if qid=='S8.privacy.scope':
        return dict(grade='CORRECTED',claim='The 543-person NameDrop rates apply to all users and platforms',
          detail='A purposive experimental sample cannot justify universal population claims absent representative replication.',
          evidence=['obar_oeldorf_hirsch_2018','privacy_paradox_review'])
    if qid=='S8.evidence.test':
        return dict(grade='TEST_DESIGN',claim='Falsification criteria for claimed deliberate concealment',
          detail='Observe whether simplified/layered policies with equal terms improve comprehension and settings decisions; motive still requires design records or comparable evidence. Null effect challenges proposed length mechanism, not all manipulation theories.',
          evidence=['ftc_2010','ftc_dark_patterns_2022'])
    raise KeyError(qid)


def make_question(qid, parent_done):
    parent,priority,prompt,handler=TASKS[qid]
    return Question(qid,parent,0 if parent is None else parent_done[parent]['depth']+1,priority,prompt,handler)


def _atomic_state_write(path, state):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    data=dict(state)
    data['state_sha256']=hashlib.sha256(json.dumps(state,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.tmp-',dir=path.parent)
    try:
        with os.fdopen(fd,'w',encoding='utf8') as out:
            out.write(json.dumps(data,sort_keys=True,indent=2)+'\n')
            out.flush();os.fsync(out.fileno())
        os.replace(tmp,path)
        if hasattr(os,'O_DIRECTORY'):
            dfd=os.open(str(path.parent),os.O_RDONLY|os.O_DIRECTORY)
            try:os.fsync(dfd)
            finally:os.close(dfd)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)


def _load_state(path,seed):
    raw=json.loads(Path(path).read_text(encoding='utf8'))
    digest=raw.pop('state_sha256',None)
    expected=hashlib.sha256(json.dumps(raw,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if raw.get('schema')!=SCHEMA or raw.get('seed')!=seed or digest!=expected:
        raise ValueError('invalid state schema, seed or content digest')
    if len(raw['events'])>len(TASKS):
        raise ValueError('unbounded state or invalid history')
    return raw


def run(*, seed=20261009, rounds=30, checkpoint=None, audit_path=None, state_path=None):
    if not 1<=rounds<=1000:raise ValueError('rounds must be 1..1000')
    rng=random.Random(seed)
    done={};events=[]
    available=[make_question(qid,{}) for qid,(parent,*_) in TASKS.items() if parent is None]
    if state_path and Path(state_path).exists():
        previous=_load_state(state_path,seed)
        if bool(previous.get('checkpoint_filename'))!=bool(checkpoint):
            raise ValueError('checkpoint usage must be consistent across generations')
        if checkpoint and previous['checkpoint_filename']!=Path(checkpoint).name:
            raise ValueError('checkpoint file name does not match saved state')
        if checkpoint and checkpoint_read(checkpoint)['counter']!=len(previous['events']):
            raise ValueError('checkpoint and state divergence; fail closed rather than replay')
        # Replay the deterministic scheduler decisions to verify the existing
        # state represents a valid prefix before continuing. No duplicate work.
        for record in previous['events']:
            high=max(q.priority for q in available)
            choice=rng.choice(sorted((q for q in available if q.priority==high),key=lambda q:q.id))
            check=evaluate(choice.id)
            if record['id']!=choice.id or record['evidence_sha256']!=hashlib.sha256(
                json.dumps({k:v for k,v in record.items() if k!='evidence_sha256'},sort_keys=True,separators=(',',':')).encode()).hexdigest():
                raise ValueError('replay event mismatch')
            if any(record[k]!=v for k,v in check.items()):raise ValueError('replay result mismatch')
            events.append(record)
            available.remove(choice)
            done[choice.id]={'depth':choice.depth,'grade':check['grade']}
            for child,(parent,*_) in TASKS.items():
                if parent==choice.id:available.append(make_question(child,done))
    while available and len(events)<rounds:
        # deterministic evidence-first search: high priority, favor expanding unresolved nodes,
        # seeded random tie breaks. The priority agenda is finite and documented.
        high=max(q.priority for q in available)
        choice=rng.choice(sorted((q for q in available if q.priority==high),key=lambda q:q.id))
        available.remove(choice)
        result=evaluate(choice.id)
        assert result['grade'] in RESULT_TYPES
        payload={'round':len(events)+1,**asdict(choice),**result,
                 'novelty':'NEW_TO_EGOR_APPLICATION_OF_KNOWN_MATH' if result['grade']=='MODEL_DERIVED' else 'EXTERNAL_NOT_CLAIMED',
                 'source_urls':[SOURCES[k] for k in result['evidence']]}
        payload['evidence_sha256']=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        events.append(payload)
        done[choice.id]={'depth':choice.depth,'grade':result['grade']}
        for child,(parent,*_) in TASKS.items():
            if parent==choice.id:
                available.append(make_question(child,done))
        if checkpoint:
            # serialized writer is inherited from v25; no silent changes to it
            grade_map={'SUPPORTED':'FINITE_VERIFIED','MODEL_DERIVED':'PROVED',
                       'CORRECTED':'REFUTED','REFUTED':'REFUTED',
                       'OPEN':'UNDEFINED','TEST_DESIGN':'UNDEFINED'}
            record_research_event(checkpoint,'S8',choice.id,grade_map[result['grade']],
                                  'NEW_TO_EGOR' if result['grade']=='MODEL_DERIVED' else 'KNOWN',
                                  payload['evidence_sha256'])
        if state_path:
            # A checkpoint/state pair is NOT a cross-file atomic transaction;
            # a crash between these writes is detected on resume and fails closed.
            _atomic_state_write(state_path,{'schema':SCHEMA,'seed':seed,
                                'checkpoint_filename':Path(checkpoint).name if checkpoint else None,
                                'events':events})
    grade_counts={grade:sum(e['grade']==grade for e in events) for grade in sorted(RESULT_TYPES)}
    report={'schema':SCHEMA,'seed':seed,'rounds_requested':rounds,'rounds_completed':len(events),
            'finite_question_library':len(TASKS),'remaining_questions':len(TASKS)-len(events),
            'status':'EXHAUSTED' if len(events)==len(TASKS) else 'BOUNDED_STOP',
            'source_catalog':SOURCES,'grade_counts':grade_counts,
            'external_world_first_claims':0,'events':events}
    if checkpoint:
        snap=checkpoint_read(checkpoint)
        report['checkpoint']={'filename':Path(checkpoint).name,'total_commits':snap['counter'],
                              'hash_chain_sha256':snap['chain']}
    if audit_path:
        Path(audit_path).write_text(json.dumps(report,sort_keys=True,indent=2)+'\n',encoding='utf8')
    return report


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--rounds',type=int,default=30)
    p.add_argument('--seed',type=int,default=20261009)
    p.add_argument('--checkpoint',type=Path)
    p.add_argument('--state',type=Path,help='persistent, resumable inquiry ledger')
    p.add_argument('--output',type=Path,default=Path('igor_s8_v26_audit.json'))
    a=p.parse_args()
    result=run(seed=a.seed,rounds=a.rounds,checkpoint=a.checkpoint,state_path=a.state,audit_path=a.output)
    print(json.dumps({k:result[k] for k in ('status','rounds_completed','grade_counts','remaining_questions','external_world_first_claims')},indent=2))

if __name__=='__main__':main()
