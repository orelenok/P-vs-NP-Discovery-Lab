# Public research ledger — snapshot 2026-12-04

AI-assisted research; informal derivations and reported experiments. No independently validated original theorem or Lean verification claimed. Historical experiment counts are reported, not independently reproduced by this publication.

# Research charter

Launched 27 November 2026. Objective: discover a rigorous proof of P = NP or P ≠ NP, or original intermediate theorems. No predetermined termination or preferred conclusion. One substantive daily iteration and an audit every seventh iteration.

# Verification protocol

Lean 4 and mathlib are the target formal verification stack. Pin compiler and dependency versions. Distinguish informal argument, uncompiled Lean source, compiler-checked lemma, and fully verified theorem with audited definitions and axioms. No `sorry`, `admit`, custom axioms that assume the conclusion, or unverified imports in accepted proofs. Record actual commands, outputs, dependencies, and `#print axioms` results. If no Lean executable is available, record the blocker and retain source as untested. Never imply a formal check was performed when it was not.

# Research register

Use stable IDs for conjectures, lemmas, experiments, failed arguments and citations. Preserve exact theorem statements, dependencies, counterexamples, status and next steps. Append dated research entries; maintain a compact current frontier. Test approaches against relativization, natural proofs and algebrization when applicable. Distinguish restricted circuit/proof models from general deterministic computation.

# Iteration 000 — Initialization

Status: charter established; no original theorem claimed; no Lean execution verified. Initial direction: formalize Boolean formulas, satisfiability, encoding size and reductions; distinguish the decision problem from witness search. Then examine algorithm-to-lower-bound connections and restricted-model lower bounds, prioritizing precise intermediate claims.

# Iteration 001 — 2026-11-28

Sponsor summary: 2 informal mathematical results, 1 refuted shortcut, 347 computational checks passed, 0 Lean checks. No novelty or P vs NP breakthrough claimed.

## L-001 — residual injection (known OBDD technique; informal proof)

F_n(x,y)=AND_i(x_i iff y_i), 2n clauses of 2-CNF. For prefix x=a, R_a(y)=[y=a]. If a≠b, evaluation at y=a distinguishes R_a and R_b. Thus 2^n distinct residuals, requiring 2^n states at the cut in a deterministic layered ordered decision diagram. Evaluation itself takes O(n) Boolean operations and SAT is trivial. Standard bit encoding of indices adds logarithmic factors; no general machine lower bound follows.

## L-002 — exact arbitrary-cut width (informal proof; novelty unestablished)

For any partition of the 2n variables into processed/unprocessed, let s count pairs split and c count completely processed pairs. Distinct residual functions W=2^s+1_{c>0}. Consistent completed pairs vanish; split pairs impose independently chosen values on their unprocessed partners; untouched pairs impose common equality constraints. Each of 2^s patterns is satisfiable and distinguishable by a completion; inconsistent completed pair gives the additional zero function iff c>0. This counts residual functions including terminals, not necessarily internal OBDD nodes. Grouped ordering gives maximum 2^n for n≥2; interleaved gives maximum 3 for n≥2.

## E-001 — actual Python experiments

Executed exhaustive enumeration: n=1..7 grouped residual truth tables yielded 2,4,8,16,32,64,128. For n=1..4 all 4,16,64,256 cuts respectively verified W formula, zero failures. 347 checks total. Reproduction:

```python
from itertools import product
for n in range(1,8):
 a=list(product(range(2),repeat=n))
 assert len({tuple(x==y for y in a) for x in a})==2**n
for n in range(1,5):
 for mask in range(1<<(2*n)):
  p=[i for i in range(2*n) if mask>>i&1]
  q=[i for i in range(2*n) if not mask>>i&1]
  s=sum((mask>>i&1)!=(mask>>(n+i)&1) for i in range(n))
  c=sum((mask>>i&1) and (mask>>(n+i)&1) for i in range(n))
  rows=set()
  for a in product(range(2),repeat=len(p)):
   row=[]
   for b in product(range(2),repeat=len(q)):
    d=dict(zip(p,a)); d.update(zip(q,b))
    row.append(all(d[i]==d[n+i] for i in range(n)))
   rows.add(tuple(row))
  assert len(rows)==2**s+bool(c)
```

## F-001 — refuted

Exponential residual count for some variable ordering implies exponential SAT decision time. Counterexample F_n; even evaluation is easy. Stronger all-order OBDD lower bounds would still not prove general circuit or machine lower bounds. Distinguish SAT of a fixed formula from evaluating its Boolean function.

## Lean 4 audit and source (UNCOMPILED)

Actual environment: command -v lean, lake, elan returned no paths; ~/.elan absent or inaccessible; curl -IL --max-time 8 https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst returned curl (6) Could not resolve host: github.com. No executable verification, compiler version, dependency manifest or axiom output obtained. Candidate baseline pin Lean v4.19.0 and mathlib v4.19.0, not installed or verified. Source formalizes injection only, not cardinality or computational model:

```lean
import Mathlib
def residual {n : Nat} (a : Fin n → Bool) : (Fin n → Bool) → Prop :=
  fun y => y = a
theorem residual_injective (n : Nat) :
    Function.Injective (@residual n) := by
  intro a b h
  have h₁ : residual a a := rfl
  have h₂ : residual b a := by rw [← h]; exact h₁
  exact h₂
#print axioms residual_injective
```

Provision externally if authorized: elan toolchain install leanprover/lean4:v4.19.0; set lean-toolchain to leanprover/lean4:v4.19.0; Lake require mathlib from git https://github.com/leanprover-community/mathlib4.git @ v4.19.0; lake update; lake exe cache get; lake env lean Residual.lean. Record actual manifest and axiom output, audit equality encoding and finite cardinality bridge. Do not claim compilation.

## Literature and barriers

Bryant (1986) https://doi.org/10.1109/TC.1986.1676819 — ordered BDDs; result is classical in spirit. Baker/Gill/Solovay (1975) https://doi.org/10.1137/0204037 — oracle equality and separation; no nonrelativizing bridge established. Razborov/Rudich (1997) https://doi.org/10.1006/JCSS.1997.1494 — natural proofs conditional on strong pseudorandomness; no general-circuit useful property established. Aaronson/Wigderson (2008) https://eccc.weizmann.ac.il/eccc-reports/2008/TR08-005/ — algebrization; no algebraic oracle argument or evasion established. Williams (2011) https://doi.org/10.1109/CCC.2011.36 — restricted ACC SAT algorithms to lower bounds, promising alternative track.
Library leads (README claims only, no independent build): https://github.com/SamuelSchlesinger/complexitylib reports concrete multitape Turing machine and Cook–Levin; https://github.com/chainsyncstore/lean4-complexity-adjudicator reports Mathlib finite multistack model, composition and CNF verifier; https://github.com/alonamaloh/complexity-lean reports explicit while-language cost model. Audit exact source, encoding, time bounds, uniformity, axioms before adoption. Standard target: P deterministic uniform polynomial time on binary strings; NP polynomial length witnesses with uniform polynomial verifier; 3SAT decision language with explicit binary encoding; circuit lower bounds stronger than needed, restricted model insufficient. No reliance on unverified online P=NP claims.

## Frontier for iteration 002

Move beyond syntactic residual equality: derive residual counts for affine constraints over F2 via rank of cross-cut linear maps; then seek a separation between residual width and semantic SAT summaries. Explicitly compare Gaussian elimination (polytime) against high-width representations. Investigate whether graph separator measures predict algorithmic cost only for restricted models. In parallel examine Williams algorithm-to-lower-bound transfer prerequisites and select a concrete target that could move beyond OBDD. Attempt Lean provisioning again if environment changes. No weekly audit due yet (iteration 1).

# Iteration 002 — 2026-11-29

L-003 (informal proof; novelty unestablished): For Ax+By=c over F2, U=im A, V=im B. If c∉U+V, W=1. Otherwise W=2^dim(U∩V)+1_{U⊄V}. Proof: residual at a is the fiber By=c-Aa. Distinct attainable targets have disjoint nonempty fibers. Targets form (c+U)∩V=t0+(U∩V) if nonempty. Zero residual exists iff c+U not contained in V, equivalent under consistency to U⊄V. Dimension equals rank A+rank B-rank[A B]. Counts all residuals including constants.

L-004 (informal proof): For consistent affine systems, the number of distinct existentially projected prefix feasibility values is at most two, and exactly two iff U⊄V. Indeed feasible prefixes satisfy c-Aa∈V; membership is a linear system in a obtained by applying a quotient map with kernel V. Gaussian elimination computes the quotient constraints in polynomial time. This is not a general SAT algorithm. F-002 refuted: exponential residual count implies exponentially many distinct existential feasibility summaries. A=B=I_n, c=0 gives 2^n residuals but all prefixes feasible. The quotient is zero. This strengthens F-001 but remains a restricted model.

E-002 executed exhaustive Python, 43144 systems, zero failures, counts by equations 72,1600,41472. Reproduction:

```python
from itertools import product
def span(cols):
 s={0}
 for a in cols:s |= {x^a for x in s}
 return s
for m in range(1,4):
 for p,q in [(1,1),(2,1),(1,2),(2,2)]:
  for cols in product(range(1<<m),repeat=p+q):
   U,V=span(cols[:p]),span(cols[p:])
   S={a^b for a in U for b in V}
   for c in range(1<<m):
    rows={tuple((a^b)==c for b in sorted(V)) for a in U}
    assert len(rows)==(len(U&V)+(not U<=V) if c in S else 1)
```

LEAN-002 UNCOMPILED: generic disjoint nonempty fibers lemma, only injectivity component, no dimension or computational model formalized.

```lean
import Mathlib
theorem fiber_injective {X Y : Type*} (f : X → Y)
    (hf : Function.Surjective f) :
    Function.Injective (fun t : Y => fun x : X => f x = t) := by
  intro a b h
  obtain ⟨x, hx⟩ := hf a
  have he := congrFun h x
  have hb : f x = b := Eq.mp he hx
  exact hx.symm.trans hb
#print axioms fiber_injective
```

INF-001: command -v lean lake elan returned no paths; ~/.elan and /opt/lean* not found; curl -IL --max-time 5 https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst returned curl (6) Could not resolve host: github.com. No actual compiler or axiom output. Prior proposed pin v4.19.0 Lean/mathlib remains unverified; prior setup instructions retained.

Adversarial audit: high width measures ordered evaluation, not SAT of input descriptions; quotient projection exploits affine closure, not arbitrary CNF. No general computational lower bound. No nonrelativizing or nonalgebrizing bridge, no useful general-circuit property under natural proofs framework. Literature anchors from prior ledger: Bryant https://doi.org/10.1109/TC.1986.1676819; Williams https://doi.org/10.1109/CCC.2011.36; barriers as recorded in iteration 001. No fresh literature retrieval this iteration, no novelty claim.

Frontier 003: investigate existential elimination for affine systems with k nonaffine clauses, derive precise FPT bound by enumerating satisfying literal choices (≤3^k for 3-CNF) and linear consistency, then seek compression of choices via rank or quotient structure. Challenge with independent constraints and reductions from general 3SAT. In parallel inspect Williams transfer prerequisites, avoid confusing NEXP circuit lower bounds with P vs NP. No weekly audit due. No breakthrough.

# Iteration 003 — 2026-11-30

L-005 (informal proof; novelty unestablished): Given consistent Ax=b over F2, parametrize x=x0+Nz, z∈F2^d with N a nullspace basis. Each clause's violation B_i is an affine system (all literals false). For S⊆[k], stack violation equations M_S z=q_S. h(S)=0 if inconsistent, otherwise 2^(d-rank M_S). Inclusion-exclusion gives exact count Z=Σ_S (-1)^|S| h(S), SAT iff Z>0. Complexity O(2^k poly(L)), improving naive 3^k literal-selection enumeration, with polynomial-bit arithmetic (intermediate counts ≤2^(d+k)). Inconsistent Ax=b returns zero.

L-006 (informal proof): Stack coefficient vectors of all transformed affine literals into H; r=rank H. Clause truth depends only on Hz. Enumerate image H using a basis, with 2^r outputs each having 2^(d-r) preimages. Exact count via multiplying satisfying image outputs by that fiber size. Combining algorithms gives O(2^min(k,r) poly(L)), polynomial when min(k,r)=O(log L). Not unrestricted SAT. No novelty claim.

F-003 (refuted shortcut): Rank compression always makes nonlinear dimension logarithmic, or exponential k,r implies hardness. For k disjoint positive 3-clauses on 3k variables with A empty, H=I, r=3k, yet count is 7^k and decision trivial. Both bounds exponential while factorization is efficient. General 3SAT with A empty has r equal to number of distinct used variables. Need additional structural decomposition or a genuine new algorithmic principle. Natural proofs: no general circuit lower bound or useful property; relativization and algebrization not overcome. No general separation.

E-003: executed Python, 1400 random systems (seed 30112026), d=0..6, 200 each, k=0..6, clause lengths 0..3, zero mismatches for L-005. L-006 not separately tested. Reproduction:

```python
from random import Random
rng=Random(30112026)
def rank(rows):
 b={}
 for x in rows:
  while x:
   j=x.bit_length()-1
   if j in b:x^=b[j]
   else:b[j]=x;break
 return len(b)
def count(d,eq):
 r=rank([a for a,b in eq]); s=rank([a|(b<<d) for a,b in eq]);return 0 if s!=r else 1<<(d-r)
def val(a,x):return (a&x).bit_count()%2
for d in range(7):
 for t in range(200):
  clauses=[[(rng.randrange(1<<d),rng.randrange(2)) for _ in range(rng.randrange(4))] for _ in range(rng.randrange(7))]
  brute=sum(all(any(val(a,x)==b for a,b in c) for c in clauses) for x in range(1<<d))
  ie=0
  for mask in range(1<<len(clauses)):
   eq=[(a,1-b) for i,c in enumerate(clauses) if mask>>i&1 for a,b in c]
   ie+=(-1)**mask.bit_count()*count(d,eq)
  assert brute==ie
```

LEAN-003 (UNCOMPILED): formalizes violation of a disjunction of predicates, not inclusion-exclusion or rank counting.

```lean
import Mathlib
theorem violation_iff {X I : Type*} (lit : I → X → Prop) (x : X) :
    (¬ ∃ i, lit i x) ↔ ∀ i, ¬ lit i x := by
  constructor
  · intro h i hi
    exact h ⟨i, hi⟩
  · intro h he
    obtain ⟨i, hi⟩ := he
    exact h i hi
#print axioms violation_iff
```

INF-001 repeated: command -v lean/lake/elan no paths; ~/.elan and /opt/lean* not found; curl -IL --max-time 5 https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst returned curl (6) Could not resolve host: github.com. No compiler, build, or axiom output. Proposed pin and setup in iteration 001 remain unverified.

Literature: established inclusion-exclusion and Gaussian elimination, no fresh primary literature retrieved today; previous Williams anchor https://doi.org/10.1109/CCC.2011.36 and proof-barrier references in iteration 001 remain background, not evidence of novelty. Frontier 004: factor clause groups whose coefficient spans form a direct sum; prove exact count product times free-fiber size. Then investigate separator subspace intersection rank, conditional factorization and whether recursive balanced cuts provide FPT algorithm beyond disjoint components. Explicitly test high-rank connected instances, and compare against known matroid branchwidth/constraint decomposition before claiming originality. Parallel Williams transfer track still not investigated substantively. No weekly audit due. No breakthrough.

# Iteration 004 — 2026-12-01

L-007 (informal proof): For coefficient subspaces U,V of (F2^d)* with dimensions u,v and intersection W dimension λ, local satisfying functional counts A(t),B(t) conditioned on t∈W* give Z=2^(d-u-v+λ) Σ_t A(t)B(t). Compatible linear functionals glue uniquely on U+V via f(a+b)=f_U(a)+f_V(b); well-defined because differences lie in W. Every glued functional extends to ambient dual with exactly 2^(d-dim(U+V)) choices. This includes independent groups and empty/inconsistent constraints.

L-008 (informal proof): Given rooted binary clause-subspace decomposition, S_I=sum of clause spans inside I, boundary D_I=S_I∩S_complement. Table T_I(t) counts satisfying functionals on S_I restricting to t on D_I. For children J,K, enumerate compatible boundary assignments a,b on D_J,D_K (agreement on S_J∩S_K, which lies in both). D_I⊆D_J+D_K: write w∈D_I as j+k, then j∈S_J∩(S_K+S_complement), likewise k. Thus a,b determine parent boundary; sum T_J(a)T_K(b) over compatible pairs inducing t. Unique gluing proves no overcount. Leaves enumerate ≤8 local assignments for ≤3 literals; root multiply by 2^(d-dim S_root). Given width w=max dim D_I, runtime O(2^(2w) poly(L)), polynomial for supplied logarithmic-width decomposition. No claim of unrestricted SAT algorithm. Existing decomposition parameter exactly matches Jeong/Kim/Oum, https://doi.org/10.1137/19M1285895 (primary abstract checked; FPT construction for fixed width, not necessarily polynomial for logarithmic width); related Hlineny https://doi.org/10.1017/S0963548305007297. Novelty unestablished.

F-004: Low pairwise overlap does not imply low cut width: take n² pairwise distinct one-dimensional spans in F2^(2n) generated by e_i+f_j. Pairwise intersections zero. Cut by first half of rows versus rest; each side contains all f_j+f_1, so intersection dimension ≥n−1. This refutes pairwise independence shortcut, not a lower bound on optimal decomposition. No general circuit property, no nonrelativizing or nonalgebrizing bridge; restricted decomposition only.

E-004 executed Python seed 12012026, 2000 random cases d=0..7, 250 each, random U,V generated by up to d+1 vectors, random allowed local functional sets generated by sampling ambient assignments. Compared direct count to L-007, zero discrepancies. Reproduction algorithm: span starts {0}, for each generator x union {x xor y:y in span}; basis greedily adds sorted vectors outside current span. For each ambient z evaluate basis via parity of bitwise AND. Sample allowed local tuples independently by retaining each ambient z with probability 1/2 for each group. Deduplicate local tuples and count by intersection tuple, multiply conditional counts and free fiber size. L-008 not computationally tested.

LEAN-004 UNCOMPILED, only compatibility necessity (not gluing or counting):

```lean
import Mathlib
theorem compatible_restrictions {X A B C : Type*}
    (p : X → A) (q : X → B) (r : A → C) (s : B → C)
    (h : ∀ x, r (p x) = s (q x)) (x : X) :
    r (p x) = s (q x) := h x
#print axioms compatible_restrictions
```

This is deliberately only a tautological interface check, not substantive verification; next formalize gluing itself. INF-001: command -v lean/lake/elan returned no paths; curl -IL --max-time 5 https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst failed DNS (6). No actual compilation or axiom audit. Prior proposed v4.19.0 pin and setup retained.

Frontier 005: implement and test L-008 on recursive decompositions; investigate whether boundary tables can be compressed via Fourier support or affine structure and construct explicit counterexamples to universal compression. Pivot to Williams algorithm-to-lower-bound track if only standard width-based tractability remains. No weekly audit due; no breakthrough.

# Iteration 005 — 2026-12-02

L-009 (informal proof): F_n=AND_i(x_i OR y_i) has full Walsh support 4^n: one clause has normalized coefficients (3,-1,-1,-1)/4 and disjoint products tensorize. To realize this as a boundary table, put the n clauses on one side and tautological clauses (v OR NOT v) for each variable on the other, so both coefficient spans are full and T=F_n. This is a specified cut, not optimal width. F-005 refutes universal polynomial exact Fourier sparsity, not factored or approximate representations.

E-005 actual Python FWHT tests n=1..8, all passed, support 4^n and DC coefficient 3^n. Reproduction:

```python
for n in range(1,9):
 a=[int(all((x>>(2*i)&3)!=0 for i in range(n))) for x in range(1<<(2*n))]
 b=a[:]; h=1
 while h<len(b):
  for i in range(0,len(b),2*h):
   for j in range(i,i+h):
    u,v=b[j],b[j+h]; b[j],b[j+h]=u+v,u-v
  h*=2
 assert all(b) and b[0]==3**n
```

L-010 (known reduction principle, informal proof): A uniform polynomial-time compiler of arbitrary 3CNF existential projections into a representation with polynomial-time evaluation would imply P=NP: use one free dummy bit t, add clause (t), existentially quantify every original variable, and evaluate at t=true. Conversely P=NP gives polynomial-time evaluation of any projection on supplied free assignment (representation can be original CNF plus quantified-variable list). Thus the proposed unrestricted efficient projection is equivalent to P=NP under this representation convention, not a solution. Compact syntax alone is insufficient.

LEAN-005 UNCOMPILED (logical reduction core, no complexity formalization):

```lean
import Mathlib
theorem dummy_projection {X : Type*} (F : X → Prop) :
    (∃ x, F x ∧ true = true) ↔ ∃ x, F x := by
  constructor
  · rintro ⟨x, hx, _⟩
    exact ⟨x, hx⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, hx, rfl⟩
#print axioms dummy_projection
```

INF-001: command -v lean/lake/elan unavailable; curl -IL --max-time 5 GitHub v4.19.0 release failed DNS (6). Prior proposed Lean/mathlib v4.19.0 pin and setup retained, no actual compiler/axiom output. No new library audit. L-008 recursive implementation deferred, not tested today.

Primary literature checked: Williams journal manuscript https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf (NEXP not in polynomial-size ACC); Vyas/Williams https://arxiv.org/abs/2001.07788 (#SAT speedups imply lower bounds for sparse symmetric compositions under stated circuit-class conditions). Neither implies P≠NP. Relativization and algebrization not overcome; no natural-proof useful general circuit property established. Frontier 006: pivot to algorithm-to-lower-bound track, investigate succinct circuit SAT and exact resource accounting of easy-witness/verification transfer; derive explicit obstruction to naive lowering of NEXP to NP, then seek a new circuit SAT algorithm for a precisely defined class closed under required operations. No novelty or breakthrough claimed. Cumulative reported checks 46899, zero Lean verified; no weekly audit due.

# Iteration 006 — 2026-12-03

L-011 (informal proof; standard self-reduction, quantitative obstruction): Assume P=NP. Fix a polynomial-time verifier V(x,w) with witness length m(n)≤n^a. Prefix extension language E={(x,p): ∃w extending p, |w|=m(|x|), V(x,w)} is NP, hence decidable in time O((n+m)^b) for some b depending on V. Greedily choose each next bit 0 if the prefix remains extendible, else 1; after an initial feasibility check this produces a witness in O((m+1)(n+m)^b) time. Thus for fixed x a witness-bit circuit exists of size O(T log T) under standard multitape time-to-circuit simulation (or O(m log m) by hardwiring the entire witness). Neither gives a uniform fixed exponent across all verifiers nor a bound sublinear in witness length. P=NP implies NP⊆P/poly, not NP⊆SIZE(n^k) for one fixed k by this argument.

L-012 (informal proof; resource-accounting lemma): Suppose an NTIME(T(n)) computation is encoded by a succinct CNF with M≤T(n)n^c clauses, index length ℓ=ceil(log₂ M), and a guessed witness circuit W. Suppose a violation circuit on ℓ bits can be constructed and the guessed description and all required checks outside the final SAT call cost B(n). A deterministic SAT algorithm running in O(2^ℓ/ℓ^q) on the resulting circuit gives nondeterministic verification time O(B(n)+T(n)n^c/(log₂ M)^q) when M≥2, with padding indices made harmless. For T=2^n and M=Θ(T n^c), this is O(B+T/n^(q−c)). For T=n^a and M=Θ(T n^c), the same guarantee is O(B+n^(a+c)/(log n)^q), which cannot establish a fixed polynomial exponent saving, and for c>0 does not even establish o(T). Even c=0 needs B sufficiently small and the precise hierarchy theorem's slack; no contradiction claimed. A stronger SAT bound 2^((1−δ)ℓ) would yield O(B+n^((a+c)(1−δ))) in the polynomial regime, requiring δ>c/(a+c) for an exponent saving and B=o(n^a) with sufficient slack. These are sufficient accounting conditions, not necessary conditions or a lower bound on actual SAT algorithms.

F-006: rejected naive transfer of NEXP hierarchy argument to NP by merely replacing exponential T with polynomial T. In addition to index overhead, guessing a witness circuit of size n^d costs at least its explicit description length on the standard model; the exponent d is not controlled by P=NP. No assumption that a succinct encoding or closure under violation-circuit construction is free. A lower bound against ACC does not separate P from NP. Primary literature checked: Williams, Nonuniform ACC Circuit Lower Bounds, https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf ; Murray and Williams, Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP, https://eccc.weizmann.ac.il/report/2017/188/ (fixed k hypothesis; witness exponent O(k^3); NQP lower bounds). This corrects the earlier overly narrow characterization of the transfer as only reaching NEXP. No novelty claimed.

LEAN-006 UNCOMPILED: prefix extension step, not a complexity theorem:

```lean
import Mathlib
theorem prefix_step {X : Type*} (V : Bool → X → Prop)
    (h : ∃ b x, V b x) (h0 : ¬ ∃ x, V false x) :
    ∃ x, V true x := by
  obtain ⟨b, x, hx⟩ := h
  cases b with
  | false => exact False.elim (h0 ⟨x, hx⟩)
  | true => exact ⟨x, hx⟩
#print axioms prefix_step
```

INF-001 actual environment: command -v lean lake elan no paths; ls ~/.elan /opt/lean* no paths; curl -IL --max-time 5 GitHub Lean v4.19.0 release failed DNS (6); apt-cache policy elan no output. Proposed Lean/mathlib v4.19.0 and setup retained from iteration 001; no executable or axiom output; no new dependency audit. No computational experiment executed this iteration; the resource inequalities are analytical. No independent review.

Barriers: no nonrelativizing or nonalgebrizing bridge established; prefix self-reduction relativizes when verifier and solver use same oracle. No constructive large useful general-circuit property established; natural proofs barrier not overcome. Frontier 007: audit all prior results and correct any overstatements; investigate a concrete polynomial-regime target using fixed-exponent easy witnesses, distinguish NP⊄SIZE(n^k) for each k from NP⊄P/poly, and explore whether a uniform exponent can be forced without circularity. Also investigate violation circuit SAT on affine-subspace predicates using L-005/L-008, with explicit closure and cost checks. Cumulative prior reported tests 46899; zero new tests, zero Lean-verified results. No breakthrough.

# Iteration 007 — 2026-12-04 — comprehensive audit

L-013 (informal proof; conditional, standard counting/PH collapse): Assuming P=NP, for every fixed integer k≥1 there exists a polynomial-time verifier V_k with unary inputs 1^n and unique accepting witnesses whose bit functions require >n^k bounded-fanin Boolean gates for all sufficiently large n. Let m=ceil((k+2)log₂ n), N=2^m, s=n^k. Circuits on m inputs with ≤s gates over a fixed finite fan-in-2 basis have at most 2^{O(s log(s+m))} descriptions (including output selection); since N≥n^{k+2}, fewer than 2^N truth tables are represented. Define H(n,t) to mean t is an N-bit truth table not computed by any such circuit. H is coNP: guess a circuit and compare all N entries in polynomial time (k fixed). Under P=NP, H is P and the prefix extension predicate ∃t extending p with H(n,t) is NP hence P. Greedily construct the lexicographically first hard table t_n in polynomial time in n, and define V_k(1^n,w) to accept exactly w=t_n; for finitely many small n use all-zero table. Thus P=NP itself implies no universal fixed exponent for witness circuit size across all polynomial verifiers (indeed even allowing verifier-specific multiplicative constants by choosing k+1). This is not a contradiction: verifier exponent depends on k. Also L_k on strings of length n can encode an m-bit index in the first m bits, require remaining bits zero, and output t_n[index]; L_k∈P under P=NP and restriction of any n-input circuit to zero padding gives an m-input circuit, hence L_k∉SIZE(n^k) by choosing hardness threshold n^{k+1}. Consistent with Kannan 1982 fixed-exponent lower bounds for Σ₂∩Π₂ and PH collapse. F-007 refuted conditional shortcut: P=NP forces a common witness/circuit exponent. It actually implies the opposite for unrestricted verifiers. No novelty claim. Strongest gap: no single fixed polynomial-time verifier can use unbounded k in this construction because N and verification exponent grow with k; diagonalizing across k would require a uniform polynomial bound independent of k, which is precisely absent.
L-014 (informal proof; affine verification closure limitation): For a fan-in-two Boolean circuit on ℓ input bits with g gates, introduce one variable per gate. Each gate's local consistency can be encoded by forbidding at most eight assignments to its two inputs and output, i.e. each forbidden pattern is an affine subspace of codimension ≤3. Add output=1. Each input has exactly one extension to gate variables, so #SAT preserved. L-005 yields O(2^{O(g)} poly(L)), L-006 yields O(2^r poly(L)) with r≤ℓ+g, not an improvement over 2^ℓ poly(L). L-008 only improves when supplied decomposition has sufficiently small width. Counterexample to automatic low width: encode a circuit containing all pairwise AND gates on ℓ inputs, then OR their outputs in a tree; group gate-consistency clauses for AND gates crossing a balanced input partition into two groups by gate index so both groups contain coefficient vectors for every input (e.g. partition edges of complete graph into two spanning connected subgraphs for ℓ≥4, use cycles/path and complement for ℓ≥5). Each AND gate's standard three clauses includes each input coefficient; both spans contain ℓ independent input vectors, hence this specified cut has width ≥ℓ. Does not show optimal width large or SAT hard. No unrestricted circuit SAT speedup established.
Audit L-001–L-012: L-001/002 ordered residual functions not general SAT lower bounds; L-002 grouped maximum 2^n for n≥2, n=1 maximum 2; interleaved maximum 3 only n≥2. L-003/004 affine rank and projection correct under stated consistency; F-002 output-value count tautological, not complexity. L-005/006 inclusion-exclusion and rank bounds valid, no novelty, exponential in worst case. L-007/008 gluing and boundary containment checked algebraically; L-008 supplied decomposition only, not implemented. L-009 full Fourier support correct, specified cut only, no lower bound for factored representations. L-010 efficient projection equivalence depends on permissive representation convention; not progress toward proof. L-011 prefix search assumes polynomial verifier and prescribed witness length; polynomial witness circuits may simply hardwire bits, no compression. L-012 accounting upper bound only, not a necessary runtime bound; actual SAT cost must include circuit size, construction, hierarchy slack. F-001–F-006 retained as narrow refutations; F-006 is failure of argument, not impossibility theorem. Prior reported experiments 46899 checks, not rerun today; zero new computational tests. Lean drafts 001–006 uncompiled, 004 tautological, 003/005/006 elementary logic, none proves computational claims. L-001/002/003/004/005/006/007/008/009/010/011/012/013/014 informal only. No independent novelty or proof review.
LEAN-007 UNCOMPILED (logical uniqueness-to-hardness bridge, not complexity formalization):

```lean
import Mathlib
theorem unique_hard_witness {W : Type*} (V Small : W → Prop)
    (w : W) (hw : V w) (hu : ∀ u, V u → u = w)
    (hh : ¬ Small w) : ¬ ∃ u, V u ∧ Small u := by
  rintro ⟨u, hv, hs⟩
  have he : u = w := hu u hv
  exact hh (he ▸ hs)
#print axioms unique_hard_witness
```

INF-001 actual check today: command -v lean/lake/elan missing; curl -IL --max-time 5 https://github.com/leanprover/lean4/releases/download/v4.19.0/lean-4.19.0-linux.tar.zst failed DNS (6); /opt listing no Lean, /root/.elan absent. No compilation or axiom output. Proposed pin and setup retained from iteration 001; no new library source audit. Primary literature checked today: Kannan (1982) https://dspace.mit.edu/bitstream/1721.1/149016/1/MIT-LCS-TM-205.pdf ; Fortnow/Santhanam/Williams https://people.csail.mit.edu/rrw/circuit.pdf ; Murray/Williams https://eccc.weizmann.ac.il/report/2017/188/ . Fixed-exponent hypothesis is stronger than P=NP and incompatible with P=NP by L-013/Kannan. Relativization: conditional hard-table construction uses ordinary circuit descriptions and PH collapse; relativized analog needs explicit oracle circuit encoding and evaluation; no nonrelativizing separation established. Natural proofs: hard-table predicate is coNP in table length, under P=NP constructive, but usefulness only fixed size threshold, not against all polynomial-size circuits in input-bit length as a single uniform property established here; no barrier evasion claimed. Algebrization not overcome.
Frontier 008: retire universal fixed-exponent compression route and explicit Fourier sparsity; retain L-008 as restricted algorithm only. Prioritize single-verifier uniformity and meta-complexity: investigate whether a polynomial-time reduction from a succinct hard-table construction to MCSP or a promise gap can avoid explicitly writing n^{k} bits, without assuming circuit hardness or P=NP consequences stronger than justified. Compare against Chen/McKay/Murray/Williams 2019 ECCC TR19-075. Secondary target: seek SAT speedup for precisely defined circuit class with closure and actual cost in ℓ,g, rather than treating gate CNF as affine. No breakthrough; 14 informal results, 7 rejected directions, zero machine-verified or independently validated original results.