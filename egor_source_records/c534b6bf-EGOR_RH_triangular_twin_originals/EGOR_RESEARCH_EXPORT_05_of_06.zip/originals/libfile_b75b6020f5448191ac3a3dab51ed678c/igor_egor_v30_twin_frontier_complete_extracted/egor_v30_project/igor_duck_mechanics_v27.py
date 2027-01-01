#!/usr/bin/env python3
"""Igor/Egor v27: DUCK mechanism recursion.

DUCK (not a legal doctrine):
D - Decompose propositions into individual actors, actions, interfaces, outcomes.
U - Unbundle direct observations, hypotheses, motive, and legal standards.
C - Compare causal mechanisms, counterexamples, and interventions.
K - Keep provenance, competing explanations, and unresolved edges.

The 'duck test' is a *heuristic for observable signatures*, distinct from
actual US waterfowl law. The waterfowl case uses sourced statutes as a
comparative example, not as legal authority over consumer platforms.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from collections import Counter
from dataclasses import dataclass, asdict
from pathlib import Path

SCHEMA='igor.duck.mechanics.v27'
SOURCE={
    'USFWS_LACEY': 'https://www.fws.gov/story/2000-05/nation-marks-lacey-act-centennial',
    'USFWS_MBTA': 'https://www.fws.gov/law/migratory-bird-hunting-regulations',
    'USFWS_STAMP': 'https://www.fws.gov/program/federal-duck-stamp',
    'USFWS_STAMP_ACT': 'https://www.fws.gov/law/migratory-bird-hunting-and-conservation-stamp-act',
    'DUCK_2023': 'https://www.govinfo.gov/content/pkg/PLAW-118publ25/html/PLAW-118publ25.htm',
    'HOLLAND': 'https://www.law.cornell.edu/supremecourt/text/252/416',
    'FTC_DECEPTION': 'https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business',
    'FTC_UNFAIRNESS': 'https://www.ftc.gov/legal-library/browse/ftc-policy-statement-unfairness',
    'FTC_DARK': 'https://www.ftc.gov/reports/bringing-dark-patterns-light',
    'NAMEDROP': 'https://www.tandfonline.com/doi/abs/10.1080/1369118x.2018.1486870',
    'CRANOR': 'https://lorrie.cranor.org/pubs/readingPolicyCost-authorDraft.pdf',
}
EVIDENCE_STATUS={
    'LEGAL_TEXT','SOURCE_REPORTED','DERIVED_MATH','PROPOSED_MECHANISM','NOT_ESTABLISHED'
}

@dataclass(frozen=True)
class Link:
    source: str
    target: str
    status: str
    explanation: str
    citations: tuple[str,...]=()
    def __post_init__(self):
        if self.status not in EVIDENCE_STATUS:
            raise ValueError('invalid evidence status')
        if self.source==self.target: raise ValueError('self loop')
        if any(c not in SOURCE for c in self.citations): raise ValueError('unknown source ID')

@dataclass(frozen=True)
class Case:
    name: str
    description: str
    links: tuple[Link,...]
    controls: dict[str,dict]
    start: str
    end: str
    actionable_edges: tuple[tuple[str,str], ...]


WATERFOWL=Case(
  'waterfowl',
  'Comparison of legal mechanisms; arrows denote simplified causal models, NOT estimated historical causal effects.',
  (
    Link('commercial_hunting','unlawful_take','PROPOSED_MECHANISM','Relevant market hunting could involve illegal taking, subject to applicable laws.'),
    Link('unlawful_take','interstate_trade','PROPOSED_MECHANISM','A market channel can transport illegally harvested birds.'),
    Link('interstate_trade','population_pressure','PROPOSED_MECHANISM','Commercial trade can amplify pressure; magnitude not identified here.'),
    Link('wetland_drainage','habitat_loss','SOURCE_REPORTED','Habitat loss affects waterfowl, but this graph does not quantify causal shares.',('USFWS_STAMP',)),
    Link('habitat_loss','population_pressure','PROPOSED_MECHANISM','Habitat loss can pressure populations.'),
  ),
  {
   'Lacey_1900':{'mechanism':'Trade/transport control for illegally taken game','target':'unlawful_take -> interstate_trade','type':'RESTRICTS_CONDUCT','citations':['USFWS_LACEY']},
   'MBTA_1918':{'mechanism':'Prohibition on taking protected migratory birds absent authorization; regulated seasons','target':'commercial_hunting -> unlawful_take','type':'RESTRICTS_CONDUCT','citations':['USFWS_MBTA']},
   'Duck_stamp_1934':{'mechanism':'Dedicated conservation revenue buys/leases protected habitat','target':'wetland_drainage -> habitat_loss','type':'FINANCES_MITIGATION','citations':['USFWS_STAMP','USFWS_STAMP_ACT']},
   'Duck_stamp_2023':{'mechanism':'Enables fully electronic stamps; changes compliance interface','target':'purchase_and_possession_of_stamps','type':'ACCESS_MODERNIZATION','citations':['DUCK_2023']},
  },
  'commercial_hunting','population_pressure',
  (('commercial_hunting','unlawful_take'),('unlawful_take','interstate_trade'),('interstate_trade','population_pressure'))
)

PRIVACY=Case(
  'privacy_notice',
  'ILLUSTRATIVE risk pathways: not a verified causal graph for any named provider or platform.',
  (
    Link('enroll','notice_shown','PROPOSED_MECHANISM','A notice can be displayed in enrollment.'),
    Link('notice_shown','reading_cost','DERIVED_MATH','Reading time = words / reading speed for fixed inputs.'),
    Link('reading_cost','notice_skipped','PROPOSED_MECHANISM','High reading cost may discourage reading; the cited marginal rates do not identify this edge.'),
    Link('notice_skipped','material_term_missed','NOT_ESTABLISHED','The 74% PP skip and 98% TOS missed rates are distinct marginals; joint behavior is not given.',('NAMEDROP',)),
    Link('material_term_missed','accept_terms','PROPOSED_MECHANISM','Acceptance can occur without recognizing a particular term; requires individual-level linkage.'),
    Link('accept_terms','data_processed','NOT_ESTABLISHED','Processing may depend on choice, settings, legal bases and implementation; platform evidence needed.'),
    Link('enroll','default_setting','PROPOSED_MECHANISM','A default setting may govern processing independently of reading the notice.'),
    Link('default_setting','data_processed','NOT_ESTABLISHED','Needs actual setting and processing observations for an identified product.'),
    Link('data_processed','privacy_impact','NOT_ESTABLISHED','Processing is not itself proof of a specific injury or regulatory violation.'),
  ),
  {
   'short_disclosure':{'mechanism':'Reduce reading cost and test recall','target':'reading_cost -> notice_skipped','type':'COGNITIVE_INTERVENTION','citations':['CRANOR']},
   'meaningful_opt_out':{'mechanism':'Make terms-related processing depend on real user choice','target':'accept_terms -> data_processed','type':'DATA_GATING','citations':['FTC_DARK']},
   'default_off':{'mechanism':'Prevent optional collection before explicit permission','target':'default_setting -> data_processed','type':'DATA_GATING','citations':['FTC_DARK']},
  },
  'enroll','data_processed',
  (('reading_cost','notice_skipped'),('accept_terms','data_processed'),('default_setting','data_processed')),
)


def paths(case:Case, *, start=None, end=None, blocked=(), max_paths=2000):
    """Enumerate simple directed paths in fixture graph; no assumptions of causal truth."""
    start=start or case.start; end=end or case.end
    banned=set(map(tuple,blocked))
    adj={}
    for link in case.links:
        if (link.source,link.target) not in banned:
            adj.setdefault(link.source,[]).append(link.target)
    ans=[]; stack=[(start,[start])]
    while stack:
        current,path=stack.pop()
        if current==end:
            ans.append(path)
            if len(ans)>max_paths: raise ValueError("path search budget exceeded")
            continue
        for nxt in adj.get(current,[]):
            if nxt not in path: stack.append((nxt,path+[nxt]))
    return sorted(ans)


def minimal_actionable_cuts(case:Case):
    """Smallest cardinality cut among explicitly modeled actionable edges.

    This is a model-only intervention analysis, NOT evidence of effectiveness.
    """
    original=paths(case)
    if not original: return []
    for k in range(1,len(case.actionable_edges)+1):
        found=[]
        for candidate in itertools.combinations(case.actionable_edges,k):
            if not paths(case,blocked=candidate): found.append([list(x) for x in candidate])
        if found:return found
    return []


def audit_edges(case:Case):
    counts=dict(sorted(Counter(x.status for x in case.links).items()))
    results=[]
    pths=paths(case)
    for edge in case.links:
        hits=sum(any((a,b)==(edge.source,edge.target) for a,b in zip(p,p[1:])) for p in pths)
        if edge.status in ('NOT_ESTABLISHED','PROPOSED_MECHANISM'):
            results.append({'edge':[edge.source,edge.target], 'status':edge.status,
              'paths_depending_on_edge':hits,'question':'Does changing '+edge.source+' change '+edge.target+' under otherwise comparable conditions?',
              'null_alternative':'Both values may be driven by an unmeasured common cause or different data-generating mechanisms.',
              'discriminating_test':'Measure the endpoints jointly; where feasible randomize or intervene on source, pre-register target, compare to controls.',
              'evidence_needed':'Matched observations, timestamped traces, intervention/control group or a documented system transition; explicit scope and sample.',
              'cannot_conclude':'Provider intent, consumer harm, or a statutory violation from this arrow alone.'})
    return {'case':case.name,'edge_status_counts':counts,'open_edges':sorted(results,key=lambda x:(-x['paths_depending_on_edge'],x['edge'])),
      'risk_paths':pths,'actionable_minimum_cuts':minimal_actionable_cuts(case)}


def fraction_joint_bounds(a:float,b:float):
    if not (0<=a<=1 and 0<=b<=1): raise ValueError('fractions outside [0,1]')
    lo=max(0.,a+b-1); hi=min(a,b)
    return {'joint_min':round(lo,10),'joint_max':round(hi,10),
      'covariance_min':round(lo-a*b,10),'covariance_max':round(hi-a*b,10),
      'identified_positive_association': lo-a*b>0,
      'identified_negative_association':hi-a*b<0}


def duck_signature(signals:dict[str,str]):
    """Behavioral classification only. NOT a finding of legal liability or intent."""
    possible={'OBSERVED','ABSENT','UNKNOWN'}
    if set(signals.values())-possible: raise ValueError('bad signal value')
    yes=sum(v=='OBSERVED' for v in signals.values())
    unknown=sum(v=='UNKNOWN' for v in signals.values())
    n=len(signals)
    if not n: raise ValueError('at least one signal needed')
    # Show bounds rather than converting absence of evidence into a negative.
    return {'signals':signals,'positive_evidence':yes,'unknown_signals':unknown,
      'min_fraction':yes/n,'max_fraction':(yes+unknown)/n,
      'label':'BEHAVIORALLY_CONSISTENT' if yes/n>=.75 else ('NOT_SUPPORTED' if (yes+unknown)/n <.75 else 'INSUFFICIENT'),
      'intent_inferred':False,'legal_violation_inferred':False}


def decompose_claims():
    """Atomic claims about the waterfowl report and S8, with separate evidence grades."""
    return [
      {'id':'W01','claim':'Lacey Act originally constrained interstate transportation of unlawfully killed birds', 'grade':'SOURCE_REPORTED','sources':['USFWS_LACEY']},
      {'id':'W02','claim':'Lacey Act alone ended commercial market hunting','grade':'NOT_ESTABLISHED','sources':['USFWS_LACEY'],'missing':'historical counterfactual and causal attribution'},
      {'id':'W03','claim':'MBTA protects covered migratory birds except as authorized through regulations','grade':'LEGAL_TEXT','sources':['USFWS_MBTA']},
      {'id':'W04','claim':'Federal Duck Stamps direct ~98% of stamp receipts to habitat conservation','grade':'SOURCE_REPORTED','sources':['USFWS_STAMP']},
      {'id':'W05','claim':'2023 Duck Stamp Modernization Act is still only a proposed reform','grade':'REFUTED_BY_SOURCE','sources':['DUCK_2023'],'correction':'Public Law 118-25 enacted Dec 19, 2023.'},
      {'id':'W06','claim':'Missouri v Holland held the treaty-implementing MBTA valid against the Tenth Amendment challenge','grade':'LEGAL_TEXT','sources':['HOLLAND']},
      {'id':'S801','claim':'2008 model estimated 244 annual reading hours','grade':'SOURCE_REPORTED','sources':['CRANOR']},
      {'id':'S802','claim':'NameDrop reported about 74% PP skip and 98% missed TOS clauses','grade':'SOURCE_REPORTED','sources':['NAMEDROP']},
      {'id':'S803','claim':'The two marginals prove intent to conceal or causation from skipped PP to missed TOS terms','grade':'NOT_ESTABLISHED','sources':['NAMEDROP'],'missing':'joint behavior and causal identification'},
      {'id':'S804','claim':'A complaint can examine objectively misleading material practices even without proving an author wanted them unread','grade':'LEGAL_STANDARD','sources':['FTC_DECEPTION'],'note':'Case-specific application required; not a finding about a particular provider.'},
      {'id':'S805','claim':'An unfairness analysis is identical to a deception analysis','grade':'REFUTED_BY_SOURCE','sources':['FTC_UNFAIRNESS','FTC_DECEPTION'],'correction':'Standards differ; unfairness addresses substantial injury and countervailing benefits/avoidability.'},
    ]


def case_from_dict(data: dict) -> Case:
    """Validate and load externally specified, bounded analysis graph."""
    if not isinstance(data,dict): raise TypeError('case must be a dictionary')
    links=tuple(Link(x['source'],x['target'],x['status'],x.get('explanation',''),tuple(x.get('citations',()))) for x in data['links'])
    if len(links)>64: raise ValueError('maximum 64 edges per case')
    controls=dict(data.get('controls',{}))
    if len(controls)>24: raise ValueError('maximum 24 controls')
    actionable=tuple(tuple(x) for x in data.get('actionable_edges',()))
    if len(actionable)>12: raise ValueError('maximum 12 actionable edges')
    if len(set((x.source,x.target) for x in links))!=len(links): raise ValueError('duplicate edges')
    universe={(x.source,x.target) for x in links}
    if any(x not in universe for x in actionable):raise ValueError('actionable edge not in graph')
    return Case(str(data['name']),str(data['description']),links,controls,str(data['start']),str(data['end']),actionable)


def run(rounds=40,seed=20261009,custom_case:Case|None=None):
    if not 1<=rounds<=10000: raise ValueError('rounds must be 1..10000')
    if not isinstance(seed,int): raise TypeError('integer seed required')
    water=audit_edges(WATERFOWL); privacy=audit_edges(PRIVACY)
    cases=[water,privacy]
    if custom_case is not None: cases.append(audit_edges(custom_case))
    queue=[]
    for c in cases:
        for gap in c['open_edges']:
            e=gap['edge']; key=c['case']+':'+'>'.join(e)
            queue.append((gap['paths_depending_on_edge'],key,c['case'],gap))
    # Seed only changes tie-breaking, not priority. No direct math target is supplied.
    import random
    rng=random.Random(seed)
    queue.sort(key=lambda t:(-t[0],t[1])); prioritized=[]
    for _,group in itertools.groupby(queue,key=lambda t:t[0]):
        batch=list(group);rng.shuffle(batch);prioritized.extend(batch)
    events=[]
    tasks=('MEASURE','FALSIFY','INTERVENE')
    for _,key,casename,gap in prioritized:
        for stage in tasks:
            if len(events)>=rounds: break
            if stage=='MEASURE': output=gap['evidence_needed']
            elif stage=='FALSIFY': output=gap['null_alternative']
            else: output=gap['discriminating_test']
            events.append({'event':len(events)+1,'case':casename,'claim_key':key,
                           'stage':stage,'edge':gap['edge'],'answer':output,
                           'status':'TEST_PLAN_NOT_EXECUTED',
                           'intent_required_to_examine_mechanism':False})
        if len(events)>=rounds: break
    facts=decompose_claims()
    result={'schema':SCHEMA,'seed':seed,'status':'PASS','rounds':len(events),'exhausted':len(events)==3*len(prioritized),
       'method':'DUCK=Decompose/Unbundle/Compare/Keep; heuristic, not legal doctrine',
       'source_registry':SOURCE,'atomic_claims':facts,'mechanics':{case['case']:case for case in cases},
       's8_marginals':fraction_joint_bounds(.74,.98),
       'duck_test_example':duck_signature({'complexity_burden':'OBSERVED','low_readership':'OBSERVED','objective_data_flow_gap':'UNKNOWN','documented_design_link':'UNKNOWN'}),
       'regulatory_separation':{'waterfowl':'Lacey, MBTA and Duck Stamp address different conduct, crossings, conservation funding. These do not regulate platform consent.',
       'consumer_protection':'FTC deception considers misleading material representations/omissions/practices; unfairness has separate standards. No platform violation asserted.',
       'motive':'Always evaluate outcome and operational mechanism separately from speculation about specific decision makers.'},
       'recursion':events,
       'scope':'Illustrative graphs are hypotheses; reported aggregate percentages do not measure causal links or provider intent.'}
    result['sha256']=hashlib.sha256(json.dumps(result,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return result


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--rounds',type=int,default=40)
    p.add_argument('--seed',type=int,default=20261009)
    p.add_argument('--output',type=Path,default=Path('igor_duck_v27_audit.json'))
    p.add_argument('--case-json',type=Path,default=None,help='Optional bounded user case graph (see README)')
    a=p.parse_args()
    report=run(a.rounds,a.seed,case_from_dict(json.loads(a.case_json.read_text())) if a.case_json else None)
    a.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':report['status'],'rounds':report['rounds'],'exhausted':report['exhausted'],
        'waterfowl_paths':len(report['mechanics']['waterfowl']['risk_paths']),
        'privacy_paths':len(report['mechanics']['privacy_notice']['risk_paths']),
        'privacy_minimum_actionable_cuts':report['mechanics']['privacy_notice']['actionable_minimum_cuts'],
        'sha256':report['sha256']},indent=2))

if __name__=='__main__':main()
