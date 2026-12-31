---
id: contracts.formal-invariants
domain: contracts
depends_on: [operations.service]
produces: [safety predicates, progress and replay obligations]
---
# Inductive model

Represent state S as a finite map of typed aggregates, effective histories, signed snapshots, source claims, liabilities, monetary facts, audit sequences, authorization intervals, delivery operations and payment allocations. Init has authorized bootstrap identity and no financial effects. Step takes a legal command, provider observation, time advance, projection rebuild, rejection or replay. Effects crossing the transaction boundary are separate inputs. Prove Init ⇒ I and for each action I(S) ∧ Step(S,a,S′) ⇒ I(S′). Economic observations compare after removing transport-only metadata.

| Predicate | Proof target |
|---|---|
| Scope | Every economic reference has the same workspace and legal employer. Every disclosure has a valid subject, scope, data category and grant at read time |
| Temporal consistency | Each single-valued active business term has exactly one effective revision at a covered instant for a given historical observation cutoff |
| Time partition | Normalized segment intersections are empty, union equals verified source duration, and splits conserve exact elapsed seconds. Paid premiums reference the same base segment separately |
| Source exclusivity | For each source and earning purpose at most one ordinary run holds a live reservation or consumed claim. Subsequent corrections reference original and delta |
| Leave | Balance equals folded posted accrual and adjustment less consumption and expiry. Active reservations subtract once. Every negative position has explicit authorization or a retrospective exception |
| Review | Each dispatch references exact approved material version, valid capability, eligible signer set and current destination. Automated dispatch additionally satisfies every mandate guard |
| Calculation | For each ordinary committed statement, net ≥ 0, net+T+D+G = W+R, and transfer distributions sum to net. No statement pays P or F as new cash |
| Payment | Per liability L and allocations, 0≤P, 0≤R and P+R≤L where P is net settled and R unresolved reserved principal. Conflicting external amounts remain in suspense |
| Ledger | Every journal balances exactly, every full reversal references one earlier journal with opposite legs, and one economic occurrence maps to at most one fact per role |
| Identity and replay | Each command key has at most one normalized body and receipt within scope. A duplicate provider fact cannot issue another native operation |
| Tax coverage | Every accrued statutory component has an agency, responsible party, effective version and obligation. Submission alone cannot satisfy acceptance or payment |
| History | Supersession preserves prior data and references. A current correction may alter effective totals but never the previously issued register |

### Lemmas and counterexamples

For amount A and n positive weights, residual r=abs(A)−sum floor(abs(A)wᵢ/W) is an integer in [0,n). One unit to each of r largest remainders terminates and preserves sum. Sign restoration is antisymmetric. Distinct immutable IDs give deterministic tie order. For leave rate p/q, the invariant after k uncapped inputs is q×granted+r=p×sum eligible seconds+initial remainder with 0≤r<q. Add denied and capped units to the granted side when recorded.

For one liability, reserve x changes (P,R) by (0,+x), confirmed payment (+x,−x), definitive no-effect (0,−x), return (−x,0). Guard x by remaining coverage or original allocation. Corrections decreasing L below P+R create separate recovery or unresolved cases. A timeout is the identity on (P,R). A counterexample that releases on timeout then retries must violate source exclusivity under delayed success.

For a finite roster and fixed generations, every completed worker validation reduces unvisited rows. Every policy evaluation terminates by decreasing remaining nodes in a finite acyclic graph. Calendar generation is bounded by the requested horizon. Under fair workers, eventually available source lookup and a finite set of provider facts, processing converges to the occurrence set or an explicit investigation when evidence conflicts. Human approval, bank success and legal outcomes are outside the liveness claim. Prove reachability of an escalation or repair action from every nonterminal state. Do not claim unconditional payment or provider exactly-once behavior.
