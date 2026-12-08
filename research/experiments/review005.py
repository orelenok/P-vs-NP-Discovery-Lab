import random, itertools, math
rng=random.Random(20261208)
def span(g):
    s={0}
    for v in g: s|={x^v for x in s}
    return sorted(s)
def dot(x,y): return (x&y).bit_count()%2
def dual(S,n):
    return sorted({tuple(dot(x,y) for y in S) for x in range(1<<n)})
def trans(f,S):
    return {c:sum(v*(-1)**a[i] for a,v in f.items()) for i,c in enumerate(S)}
def trial(n):
    A=span([rng.randrange(1<<n) for _ in range(rng.randrange(n+2))])
    B=span([rng.randrange(1<<n) for _ in range(rng.randrange(n+2))])
    U=sorted({a^b for a in A for b in B})
    C=span([rng.choice(U) for _ in range(rng.randrange(n+2))])
    D=sorted(set(A)&set(B))
    f={a:rng.randrange(-5,6) for a in dual(A,n)}
    g={b:rng.randrange(-5,6) for b in dual(B,n)}
    h={c:0 for c in dual(C,n)}
    for lam in dual(U,n):
        lookup=dict(zip(U,lam))
        h[tuple(lookup[c] for c in C)]+=f[tuple(lookup[a] for a in A)]*g[tuple(lookup[b] for b in B)]
    F,G,H=trans(f,A),trans(g,B),trans(h,C)
    for c in C:
        a=next(a for a in A if a^c in G); b=a^c
        assert sum(F[a^d]*G[b^d] for d in D)==len(D)*H[c]
    for t,value in h.items():
        assert sum(H[c]*(-1)**t[i] for i,c in enumerate(C))==len(C)*value
    a,b,c,d=(len(x).bit_length()-1 for x in (A,B,C,D));w=max(a,b,c)
    assert 2*min(a+b-d,c+d)<=3*w
    return (d==0,d==min(a,b),len(C))
res=[trial(n) for n in range(7) for _ in range(150)]
print(len(res),sum(a for a,b,c in res),sum(b for a,b,c in res),sum(c for a,b,c in res))
om=math.log2(7)
k=0
for s,p,q,r in itertools.product(range(21),repeat=4):
    w=s+max(p+q,q+r,p+r)
    assert s+p+q+r-(3-om)*min(p,q,r)<=om*w/2+1e-10
    k+=1
print(k)
