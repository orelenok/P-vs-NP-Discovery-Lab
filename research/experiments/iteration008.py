from itertools import product
from random import Random

def basis(vectors):
    b = {}
    for v in vectors:
        while v:
            p = v.bit_length() - 1
            if p in b:
                v ^= b[p]
            else:
                b[p] = v
                break
    return tuple(b[p] for p in sorted(b))

def coords(b):
    c = {0: 0}
    for j, v in enumerate(b):
        c.update({u ^ v: k | (1 << j) for u, k in list(c.items())})
    return c

def value(c, a, v):
    return (c[v] & a).bit_count() & 1

def restrict(c, a, b):
    return sum(value(c, a, v) << j for j, v in enumerate(b))

def count(d, clauses, stats):
    all_ids = tuple(range(len(clauses)))
    def span(ids):
        return basis(v for i in ids for v, _ in clauses[i])
    def boundary(ids, s):
        out = set(ids)
        return basis(set(coords(s)) & set(coords(span(i for i in all_ids if i not in out))))
    def node(ids):
        s = span(ids)
        b = boundary(ids, s)
        t = [0] * (1 << len(b))
        if len(ids) == 1:
            c = coords(s)
            for a in range(1 << len(s)):
                if any(value(c,a,v)^offset for v,offset in clauses[ids[0]]):
                    t[restrict(c,a,b)] += 1
            return s,b,t
        mid = len(ids)//2
        sj,bj,tj = node(ids[:mid]); sk,bk,tk = node(ids[mid:])
        joint = basis(bj+bk); cj = coords(joint)
        shared = set(coords(sj)) & set(coords(sk))
        overlap_rank = len(basis(shared))
        assert len(joint) == len(bj)+len(bk)-overlap_rank
        assert all(v in cj for v in b)
        pairs = set()
        for a in range(1 << len(joint)):
            j,k = restrict(cj,a,bj),restrict(cj,a,bk)
            pairs.add((j,k))
            t[restrict(cj,a,b)] += tj[j]*tk[k]
        assert len(pairs)==1 << len(joint)
        if len(bj)+len(bk)<=10:
            c1,c2 = coords(bj),coords(bk)
            brute_pairs = {(j,k) for j in range(1<<len(bj)) for k in range(1<<len(bk)) if all(value(c1,j,v)==value(c2,k,v) for v in shared)}
            assert pairs==brute_pairs
            stats['compatibility_checks'] += 1
        stats['merge_checks'] += 1
        stats['naive_pairs'] += 1 << (len(bj)+len(bk))
        stats['joint_assignments'] += 1 << len(joint)
        return s,b,t
    if not all_ids: return 1 << d
    s,b,t = node(all_ids)
    assert not b and len(t)==1
    return t[0]*(1 << (d-len(s)))

def brute(d, clauses):
    return sum(all(any(((x&v).bit_count()&1)^offset for v,offset in cl) for cl in clauses) for x in range(1<<d))

if __name__ == '__main__':
    rng=Random(20261205)
    stats=dict(instances=0,merge_checks=0,compatibility_checks=0,naive_pairs=0,joint_assignments=0)
    for d in range(8):
        for _ in range(75):
            clauses=[[(rng.randrange(1<<d),rng.randrange(2)) for j in range(rng.randrange(4))] for i in range(rng.randrange(9))]
            assert count(d,clauses,stats)==brute(d,clauses),(d,clauses)
            stats['instances']+=1
    print(stats)
