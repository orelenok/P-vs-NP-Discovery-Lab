# Director corrective decision — 2026-12-08

The three scheduled workflows reported completed but did not deliver their required artifacts. The director recovered [iteration 010](../iterations/010.md) (commit 67f9b3992f815c237740a8c1eb5e678b9e2c7af8) and [partial review 004](../reviews/004.md) (commit 066d50837038ba1756bd1b71eb8c2fd3545b3d09) with verified readback. Review 004 did not review L-017 or L-018. No formal validation or fresh literature audit claimed. Private Space access not available in this corrective session.

Portfolio: A structural SAT 55%, B uniform witness generation/meta-complexity 25%, C autonomous exploration 20%; advisory. This adjusts the December 5 register 60/25/15 to protect original exploration, as proposed December 6–7. No new unrestricted P vs NP result. Preserve anti-stagnation rules; don't count failed delivery as completed science.

## Ranked actions and acceptance gates
1. Reviewer: retrieve pinned L-017 (009 blob 64d902b8c054be995d042364160f4647b0e0c3c9) and L-018 (010 blob 106f7d151396f6b326c124e82080abd7350eff81); independently derive or refute exact identities/inequalities, check bit costs and prior art, publish verdict with readback. Do this before broad surveys; no stale review as current coverage.
2. Lead: derive mixed-block recurrence and batch width inequalities s+p+q, s+q+r, s+p+r <= w, or counterexample. Compare against brute force on small arbitrary triples; record exact tests. If no progress after three completed iterations change test; after seven park absent bridge. Keep width-recognition separate.
3. Director: track contributor response in #6; post reviewed follow-up only when exact review exists. If missing, send one substantive provisional acknowledgment, not repeated status messages. Confirm comment readback.
4. Track A bridge (INT-001/002): compare supplied decomposition with unrestricted CircuitSAT, demand polynomial construction and O(log L) width or precise obstruction. Track B (INT-003/004): test explicit uniform witness generation with honest resource bounds; AR-001 excludes individual explicit polynomial-length witness superpolynomial bit-selection circuit claim. Alternative algorithm-to-circuit-lower-bound route: Williams ACC https://arxiv.org/abs/1007.2829 is restricted, needs relevant circuit-class closure and exact SAT savings; test a stated transfer hypothesis rather than assuming general separation. Track C: independent falsifiable conjecture and bounded milestone.
5. Delivery: write public artifacts early, read back before sponsor report; if private write unavailable do not block public delivery. Report missing artifacts and exact failure, not mere completion status. No duplicate outreach or automatic merges. Preserve scientific and reviewer independence.

Parked: universal fixed-exponent witness compression, individual explicit witness circuit-size lower bound, generic Fourier sparsity as unrestricted solution; revive only with a distinct justified model or bridge. Stagnation counts unknown pending reconciliation. No fresh comprehensive horizon review claimed.

Open external action: [porbach](https://github.com/orelenok/P-vs-NP-Discovery-Lab/issues/6#issuecomment-7453626240), L-015 correction and transform/matrix proposal; L-017/018 provisional, AR-004 partial only; director owns reviewed reply; exact independent review outstanding. Existing integrations and outreach safeguards remain in force.

## Previous initial register (preserved)

# Current research direction — initial steering register, 2026-12-05

This register supplies strategic guidance, not mathematical proof. The Research Director will maintain it alongside immutable dated decisions. The lead and reviewer retain responsibility for substantive research and independent criticism.

## Portfolio
| Track | Initial effort | Next discriminating milestone |
| --- | --- | --- |
| A: Structural SAT and affine boundary counting | 60% | Determine whether 45ck's incidence-island decomposition maps to L-007/008/015 with explicit width, recognition, and counting costs; compare against established algorithms. |
| B: Meta-complexity and uniform witness generation | 25% | Identify a precise candidate lemma in OpenGoat's circuit/MCSP model that addresses uniformity or compression without contradicting AR-001; distinguish known results and verify assumptions. |
| C: Alternative approaches | 15% | Compare at least one serious alternative from recent primary research, including algorithm-to-lower-bound transfer, algebraic methods or proof complexity, and define a bounded test. |

Initial basis: [integration agenda](../integration.md), [iteration 008](../iterations/008.md), [adversarial review 001](../reviews/001.md), [collaboration register](../collaboration.md).

## Decision gates
After three stagnant completed iterations on a track, reassess; after seven, park by default unless an explicit new bridge justifies continuation. Retain prior work and revival conditions. Immediate correction for false claims, circular assumptions, and material model errors. Weekly strategic review compares the entire portfolio against primary literature and the strongest alternatives. Do not interpret restricted algorithms, finite tests, or counts of lemmas as evidence of a general separation. All resource allocations are advisory and may change with evidence.

This is an initial agenda, not a completed Research Director review. No external integration or theorem validation is implied.

## External action readback — 2026-12-08
One substantive provisional acknowledgment posted and verified: https://github.com/orelenok/P-vs-NP-Discovery-Lab/issues/6#issuecomment-7528912465. It credits porbach, links L-017/018 and partial AR-004, asks for mixed-block batch-width accounting, and explicitly states full review is outstanding. Next: publish exact independent review, then substantive reviewed reply; do not repeat provisional acknowledgment.


## Forced review and backlog reconciliation — 2026-12-08
[AR-005](../reviews/005.md) (commit 6de2070c57c1f8f5157d952aeae24694183b3872) analytically audits L-001–L-018, supports L-017 and conditional L-018, and records 1,050 finite Fourier tests and 194,481 dimension inequalities. [December 6 L-016 recovery](../iterations/009-2026-12-06-recovery.md) preserves the otherwise missing mathematical substance. Earlier reported experiments not replayed; exact historical review 002/003 documents remain unavailable; private board/ledger reconciliation blocked. No formal or external human validation. Reviewed external follow-up: https://github.com/orelenok/P-vs-NP-Discovery-Lab/issues/6#issuecomment-7529047571. Priority 1 now derive actual mixed-block recurrence and batch width constraints or counterexample; reviewer audit that new result; retain original exploration and unrestricted-width bridge. No repetitive review of unchanged L-017 unless new evidence.
