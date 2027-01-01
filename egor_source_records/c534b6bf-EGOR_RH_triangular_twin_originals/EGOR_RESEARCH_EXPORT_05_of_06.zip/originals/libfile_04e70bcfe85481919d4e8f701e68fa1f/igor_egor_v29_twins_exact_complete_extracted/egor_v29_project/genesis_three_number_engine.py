#!/usr/bin/env python3
"""Genesis three-number operator engine.

A *state* is an ordered triple of base-ten digits (0..9). A primitive transfer
changes one source digit by -1 and a different destination digit by +1.
Its digit sum and digital root are conserved. Pairwise aggregation also
conserves the sum, but reduces the number of positions.

These rules encode the user-confirmed transitions 123 -> 222 / 213 and
222 -> 24 -> 6. Other previously listed strings (e.g. 123 -> 313)
are NOT produced by the declared operators and remain undefined.
"""
from __future__ import annotations

import argparse
from collections import Counter, deque
import csv
import json
from pathlib import Path
from typing import Iterable

Triple = tuple[int, int, int]


def parse_triple(value: str | Iterable[int]) -> Triple:
    if isinstance(value, str):
        if len(value) != 3 or any(c not in '0123456789' for c in value):
            raise ValueError('expected exactly three decimal digits, e.g. 123 or 033')
        result = tuple(int(c) for c in value)
    else:
        result = tuple(value)
    if len(result) != 3 or any(type(x) is not int or not 0 <= x <= 9 for x in result):
        raise ValueError('expected exactly three integer digits 0..9')
    return result  # type: ignore[return-value]


def display(state: Triple) -> str:
    return ''.join(str(x) for x in state)


def digital_root(n: int) -> int:
    if n < 0:
        raise ValueError('digital root here is only defined for nonnegative totals')
    return 0 if n == 0 else 1 + (n-1) % 9


def transfer(state: Triple | str, source: int, dest: int, *, minimum: int = 0) -> Triple:
    """Indices 0,1,2. Move one physical unit; no other digit changes."""
    state = parse_triple(state)
    if source not in range(3) or dest not in range(3) or source == dest:
        raise ValueError('source and destination must be different positions 0..2')
    if minimum not in (0, 1):
        raise ValueError('minimum must be 0 or 1')
    if state[source] <= minimum or state[dest] >= 9:
        raise ValueError('move violates digit bounds')
    out = list(state)
    out[source] -= 1
    out[dest] += 1
    return parse_triple(out)


def neighbors(state: Triple | str, *, minimum: int = 0, adjacent_only: bool = False) -> list[dict]:
    triple = parse_triple(state)
    result: list[dict] = []
    for source in range(3):
        for dest in range(3):
            if source == dest or (adjacent_only and abs(source-dest) != 1):
                continue
            try:
                next_state = transfer(triple, source, dest, minimum=minimum)
            except ValueError:
                continue
            result.append({'source':source+1, 'destination':dest+1,
                           'output': display(next_state), 'sum':sum(next_state),
                           'adjacent':abs(source-dest)==1})
    return sorted(result, key=lambda entry:(entry['source'], entry['destination']))


def sum_folds(state: Triple | str) -> dict:
    a,b,c = parse_triple(state)
    return {'left_aggregation': [a+b,c], 'right_aggregation':[a,b+c],
            'complete_total':a+b+c, 'left_expression':'(a+b)+c',
            'right_expression':'a+(b+c)'}


def target_balanced(state: Triple | str) -> Triple:
    total=sum(parse_triple(state))
    q,r=divmod(total,3)
    return parse_triple((q,)*(3-r)+(q+1,)*r)


def minimal_transfer_path(state: Triple | str, target: Triple | str | None = None,
                          *, minimum: int = 0, adjacent_only: bool = False) -> list[str]:
    """Shortest path by breadth-first search in the specified state graph."""
    start=parse_triple(state)
    end=target_balanced(start) if target is None else parse_triple(target)
    if sum(start)!=sum(end):
        raise ValueError('sum conservation forbids this destination')
    if min(start)<minimum or min(end)<minimum:
        raise ValueError('state violates minimum digit')
    parent: dict[Triple, Triple | None]={start:None}
    queue=deque([start])
    while queue:
        node=queue.popleft()
        if node == end:
            break
        for step in neighbors(node, minimum=minimum, adjacent_only=adjacent_only):
            next_node=parse_triple(step['output'])
            if next_node not in parent:
                parent[next_node]=node
                queue.append(next_node)
    if end not in parent:
        raise ValueError('destination unreachable')
    path=[]
    node:Triple|None=end
    while node is not None:
        path.append(display(node))
        node=parent[node]
    return path[::-1]


def reachable(state: Triple | str, *, minimum: int = 0) -> list[str]:
    start=parse_triple(state)
    if min(start)<minimum:
        raise ValueError('state violates minimum digit')
    total=sum(start)
    # Exact closed description of the connected component: digit bounded triples
    # with fixed sum. Unit moves connect all such triples.
    return [display((a,b,total-a-b))
            for a in range(minimum,10) for b in range(minimum,10)
            if minimum<=total-a-b<=9]


def analyze(state: str | Triple) -> dict:
    triple=parse_triple(state)
    token=display(triple)
    total=sum(triple)
    cases=neighbors(triple)
    target=target_balanced(triple)
    return {'input':token, 'sum':total, 'digital_root':digital_root(total),
            'reverse':token[::-1], 'one_unit_transfers':cases,
            'transfer_count':len(cases),
            'aggregation':sum_folds(triple),
            'balanced_target':display(target),
            'minimum_transfers_to_balance':len(minimal_transfer_path(triple))-1,
            'shortest_balance_path':minimal_transfer_path(triple),
            'equal_balance_possible':total%3==0,
            'reachability_size':len(reachable(triple)),
            'classification':'SUM_CONSERVING_UNIT_TRANSFERS'}


def audit_999() -> dict:
    records=[analyze(f'{i:03d}') for i in range(1,1000)]
    degree_counts=Counter(r['transfer_count'] for r in records)
    distinct_sums=Counter(r['sum'] for r in records)
    sample=analyze('123')
    example_735=analyze('735')
    example_222=analyze('222')
    assert {r['output'] for r in sample['one_unit_transfers']}=={'024','033','114','132','213','222'}
    assert len(reachable('123'))==28
    assert len(reachable('123',minimum=1))==10
    assert minimal_transfer_path('123','222')==['123','222']
    assert minimal_transfer_path('123','222',adjacent_only=True) in (
        ['123','132','222'], ['123','213','222'])
    assert sum_folds('222')['right_aggregation']==[2,4]
    assert sum_folds('222')['complete_total']==6
    assert target_balanced('735')==(5,5,5)
    assert not any(r['sum']!=sum(map(int,r['input'])) for r in records)
    assert not any(step['sum']!=r['sum'] for r in records for step in r['one_unit_transfers'])
    assert len(records)==999
    return {'schema_version':1, 'name':'Genesis Three-Number Unit Transfer Engine',
            'arithmetic_status':'VERIFIED_FINITE_FOR_DECLARED_OPERATOR',
            'domain':'001..999 inclusive; triples are padded digit strings, zeros allowed',
            'operator_rule':'A transfer subtracts exactly one unit at source and adds one at different destination.',
            'index_convention':'Recorded source and destination positions are 1-based.',
            'invariants':['digit sum','digital root','three-position length under transfers'],
            'non_invariants':['position order','individual digits'],
            'other_operation':'Adjacent aggregation maps triple to ordered pair; another sum maps to scalar.',
            'undefined_operations':['123 -> 313', '123 -> 212 (unless a distinct rule is supplied)'],
            'counts':{'inputs':len(records), 'degree_distribution':dict(sorted(degree_counts.items())),
                      'total_sum_histogram':dict(sorted(distinct_sums.items())),
                      'sum6_component_allows_zero':28,
                      'sum6_component_positive_only':10,
                      'sum6_component_directed_edges':sum(len(neighbors(x)) for x in reachable('123')),
                      'sum6_component_undirected_edges':sum(len(neighbors(x)) for x in reachable('123'))//2},
            'examples':{'123':sample,'222':example_222,'735':example_735,
                        '123_to_222_adjacent_path': minimal_transfer_path('123','222',adjacent_only=True)},
            'records':records}


def write_csv(path: Path, records: list[dict]):
    with path.open('w',encoding='utf-8',newline='') as fh:
        writer=csv.writer(fh)
        writer.writerow(['input','sum','digital_root','reverse','balanced_target',
                         'one_step_outputs','degree','reachable_states','minimum_balance_moves',
                         'left_aggregate','right_aggregate'])
        for row in records:
            writer.writerow([row['input'],row['sum'],row['digital_root'],row['reverse'],
                             row['balanced_target'], ';'.join(x['output'] for x in row['one_unit_transfers']),
                             row['transfer_count'],row['reachability_size'],row['minimum_transfers_to_balance'],
                             ':'.join(map(str,row['aggregation']['left_aggregation'])),
                             ':'.join(map(str,row['aggregation']['right_aggregation']))])


def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--triple',default='123')
    parser.add_argument('--json',default='genesis_three_number_999_audit.json')
    parser.add_argument('--csv',default='genesis_three_number_999_audit.csv')
    args=parser.parse_args()
    result=audit_999()
    Path(args.json).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    write_csv(Path(args.csv),result['records'])
    print('AUDIT: PASS; states:',result['counts']['inputs'])
    print('123 unit transfers:',[(step['source'],step['destination'],step['output']) for step in result['examples']['123']['one_unit_transfers']])
    print('sum-6 reachability:',result['counts']['sum6_component_allows_zero'])
    print('222 additive fold:',result['examples']['222']['aggregation'])
    print('requested triple:', analyze(args.triple))

if __name__=='__main__':
    main()

# Phase extension: query both operation families without altering the
# legacy 999-record schema or its established sum-conservation tests.
def analyze_with_rotation(state: str | Triple, rows: int = 4) -> dict:
    from genesis_three_number_rotation import audit as rotation_audit
    triple = parse_triple(state)
    return {
        'redistribution_and_aggregation': analyze(triple),
        'parallel_rotation_and_diagonals': rotation_audit(display(triple), rows),
    }
