"""Finite synthetic authorization model. No network, vendor code, or real credentials.
Two principals, one resource, read/write rights, immutable generation-stamped
capabilities in server-managed slots. Epoch 2 is a fail-closed terminal state.
"""
from collections import deque, Counter
from itertools import product
from pathlib import Path
import json

SEALED = 2
RIGHTS = (1, 2, 3) # read, write, both
INITIAL = (0, None, None)
# action = (kind, trusted, requester, target/owner, rights, resource_match)
ACTIONS = []
for t, p, r in product((False, True), range(2), RIGHTS):
    ACTIONS.append(('grant', t, -1, p, r, True))
for t, p, r in product((False, True), range(2), RIGHTS):
    ACTIONS.append(('delegate', t, p, 1-p, r, True))
for t, p, owner, r, match in product((False, True), range(2), range(2), RIGHTS, (False, True)):
    ACTIONS.append(('use', t, p, owner, r, match))
for t in (False, True):
    ACTIONS.append(('revoke', t, -1, -1, 0, True))


def step(state, action, mutant=None):
    epoch, *slots = state
    kind, trusted, who, target, rights, match = action
    if not trusted and mutant != 'omit_trust': return state, False
    if epoch == SEALED: return state, False
    if kind == 'revoke': return (epoch+1, *slots), True
    if kind == 'grant':
        slots[target] = (epoch, rights)
        return (epoch, *slots), True
    owner = who if kind == 'delegate' else target
    token = slots[owner]
    if token is None: return state, False
    issued, mask = token
    if issued != epoch and mutant != 'omit_epoch': return state, False
    if kind == 'use':
        if who != owner and mutant != 'omit_holder': return state, False
        if not match and mutant != 'omit_resource': return state, False
    if rights & ~mask and mutant != ('omit_delegation_scope' if kind == 'delegate' else 'omit_use_scope'):
        return state, False
    if kind == 'delegate':
        slots[target] = (epoch, rights)
        return (epoch, *slots), True
    return state, True


def rights_set(mask):
    return {i for i in (1, 2) if mask & i}


def reference(state, action):
    """Independent set-based specification of the allowed transition."""
    epoch, *slots = state
    kind, trusted, who, target, requested, match = action
    if not trusted or epoch >= SEALED: return state, False
    live = {i: rights_set(tok[1]) for i,tok in enumerate(slots) if tok is not None and tok[0] == epoch}
    need = rights_set(requested)
    if kind == 'revoke': return (epoch+1,*slots), True
    if kind == 'grant' or (kind == 'delegate' and who in live and need <= live[who]):
        return tuple([epoch] + [(epoch, requested) if i == target else slots[i] for i in range(2)]), True
    if kind == 'use' and match and who == target and who in live and need <= live[who]:
        return state, True
    return state, False


def run():
    mutants = ('omit_trust','omit_epoch','omit_holder','omit_resource','omit_delegation_scope','omit_use_scope')
    seen = {INITIAL}; queue = deque([INITIAL]); parents = {INITIAL:None}
    stats = Counter(); hits = Counter(); witnesses = {}
    def path(s):
        out = []
        while parents[s] is not None:
            s, a = parents[s]; out.append(a)
        return out[::-1]
    while queue:
        s = queue.popleft()
        for a in ACTIONS:
            expected = reference(s,a)
            result = step(s,a)
            assert result == expected, (s,a,result,expected)
            stats['transition_checks'] += 1
            stats['accepted' if result[1] else 'denied'] += 1
            if result[0] not in seen:
                seen.add(result[0]); queue.append(result[0]); parents[result[0]] = (s,a)
            for m in mutants:
                mutated = step(s,a,m)
                stats['mutation_comparisons'] += 1
                if mutated[1] and not expected[1]:
                    hits[m] += 1
                    if m not in witnesses:
                        witnesses[m] = {'setup':path(s),'state':s,'action':a,'expected':expected,'mutated':mutated}
    for m in mutants: assert hits[m] > 0, m
    return {'scope':__doc__, 'reachable_states':len(seen),'states_by_epoch':dict(Counter(s[0] for s in seen)), 'actions_per_state':len(ACTIONS),'counts':dict(stats),'unsafe_mutant_accepts':dict(hits),'witnesses':witnesses,'mutation_detection_assertions':len(mutants),'failed_assertions':0}


if __name__ == '__main__':
    report = run()
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('scope','witnesses')},indent=2))
