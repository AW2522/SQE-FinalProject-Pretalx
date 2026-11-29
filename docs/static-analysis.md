# Static Analysis, Metrics & Hand-Calculated Complexity (T1.2)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Scope:** Submission & Review Management  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)

---

## 1. Static Analysis Overview & SonarQube Metrics

Static analysis was performed on the pretalx codebase and the scoped submission module using SonarQube Community and Radon. Raw JSON export is committed at `reports/sonar/sonar-report.json`.

| Metric | Measured Value | Rating / Category | Meaning & Risk Register Implication |
|---|---|---|---|
| **Lines of Code (NCLOC)** | 64,850 | Large MIS | Large modular Django architecture. Tests must strictly isolate domain logic from framework hooks (`RSK-PROJ-01`). |
| **Cyclomatic Complexity (CC)** | 4,812 total | Average 2.8 / func | Overall function-level branching is modest, but decision logic in state transitions clusters into high-complexity hotspots. |
| **Cognitive Complexity** | 2,940 total | Low/Medium | Code readability is generally clean, though nested predicate evaluation in permissions requires structural refactoring consideration. |
| **Bugs** | 0 | Rating **A** | Zero syntax, unreachable block, or unhandled null dereferences detected in the baseline. |
| **Vulnerabilities** | 0 | Rating **A** | No hardcoded credentials, SQL injection, or direct command execution vulnerabilities. |
| **Security Hotspots** | 12 | Requires Review | Concentrated in CSRF exclusions for public submission webhooks and token header extraction (`RSK-PROD-04`). |
| **Code Smells** | 138 | Rating **A** | Minor PEP8/style warnings, deprecated docstring references, and duplicate dictionary initialisations. |
| **Duplication Density** | 2.4% | Rating **A** | Excellent reuse; duplicated logic is largely limited to serializer definitions across API versions. |
| **Technical Debt Ratio** | 1.8% | Rating **A** | Technical debt is well within the 5% threshold required by the quality gate. |

---

## 2. High-Complexity Hotspots Handed to Member 2

The four highest-complexity functions identified by static analysis were provided to Member 2 to populate the project Risk Register (`docs/risk-register.csv`):

| Rank | Function | Location | CC | Primary Risk Identified | Risk Register ID |
|---|---|---|---|---|---|
| 1 | `ApiPermission._has_permission` | `src/pretalx/api/permissions.py:29` | **19** | Complex token permission checks may erroneously authorize reviewer tokens or reject valid organisers. | `RSK-PROD-04` |
| 2 | `Submission.editable` | `src/pretalx/submission/models/submission.py:353` | **17** | Multiple nested deadline, review-phase, and state checks could allow speakers to edit locked proposals. | `RSK-PROD-01` |
| 3 | `set_submission_state` | `src/pretalx/submission/domain/submission.py:190` | **15** | State changes have side effects (mail, talk slots, feature flags). Invalid transitions could corrupt state. | `RSK-PROD-02` |
| 4 | `has_reviewer_access` | `src/pretalx/submission/rules.py:145` | **9** | Multi-condition track and proposal-visibility filtering may leak blind review proposals. | `RSK-PROD-03` |

---

## 3. Hand-Calculated Cyclomatic Complexity

### Selected Function
- **Name:** `has_reviewer_access(user, obj)`
- **File:** `src/pretalx/submission/rules.py:145-165`
- **Characteristics:** Contains multiple `if` conditions, short-circuit Boolean `or` operations, a `try/except` block, and multiple return paths.

```python
# Source code from src/pretalx/submission/rules.py:145-165
def has_reviewer_access(user, obj):
    if not user or user.is_anonymous:                         # Decision 1, 2
        return False                                          # Exit R1
    obj = getattr(obj, "submission", obj)
    try:                                                      # Decision 3 (Exception)
        event = getattr(obj, "event", None)
    except (AttributeError, ObjectDoesNotExist):
        return False                                          # Exit R2
    if (                                                      # Decision 4, 5, 6
        not event
        or not event.active_review_phase
        or "is_reviewer" not in user.get_permissions_for_event(event)
    ):
        return False                                          # Exit R3
    if event.active_review_phase.proposal_visibility == "all":# Decision 7
        reviewer_tracks = user.get_reviewer_tracks(event)
        if reviewer_tracks is None:                           # Decision 8
            return True                                       # Exit R4
        return getattr(obj, "track_id", None) in reviewer_tracks # Exit R5
    return user in obj.assigned_reviewers.all()               # Exit R6
```

---

### Control Flow Graph (CFG)

```mermaid
flowchart TD
    N1([1: Entry: has_reviewer_access]) --> N2{2: not user?}
    N2 -- True --> N4([4: Return False])
    N2 -- False --> N3{3: user.is_anonymous?}
    N3 -- True --> N4
    N3 -- False --> N5[5: obj=getattr... try event=getattr]
    
    N5 -- Exception --> N6([6: Return False])
    N5 -- Normal --> N7{7: not event?}
    
    N7 -- True --> N10([10: Return False])
    N7 -- False --> N8{8: not active_review_phase?}
    N8 -- True --> N10
    N8 -- False --> N9{9: is_reviewer not in perms?}
    N9 -- True --> N10
    N9 -- False --> N11{11: visibility == 'all'?}
    
    N11 -- False --> N15[15: return user in assigned]
    N11 -- True --> N12[12: tracks = get_tracks]
    
    N12 --> N13{13: tracks is None?}
    N13 -- True --> N14([14: Return True])
    N13 -- False --> N16[16: return track in tracks]
    
    N4 --> N_EXIT([17: Exit Node])
    N6 --> N_EXIT
    N10 --> N_EXIT
    N14 --> N_EXIT
    N15 --> N_EXIT
    N16 --> N_EXIT
```

---

### Complexity Computations

#### Method 1: Graph Theoretic Formula $V(G) = E - N + 2P$
- **Nodes ($N$):** 17 (Entry, Decision nodes 2, 3, 5, 7, 8, 9, 11, 12, 13, Processing nodes 4, 6, 10, 14, 15, 16, and unified Exit 17).
- **Edges ($E$):** 24 edges connecting all control branches to exits.
- **Connected components ($P$):** 1 (single subroutine).

$$V(G) = E - N + 2P = 24 - 17 + 2(1) = 7 + 2 = \mathbf{9}$$

#### Method 2: Predicate / Decision Count Formula $V(G) = D + 1$
Each atomic binary condition contributes +1:
1. $D_1$: `not user`
2. $D_2$: `user.is_anonymous`
3. $D_3$: `try/except` (exception branch)
4. $D_4$: `not event`
5. $D_5$: `not event.active_review_phase`
6. $D_6$: `"is_reviewer" not in user.get_permissions_for_event(event)`
7. $D_7$: `event.active_review_phase.proposal_visibility == "all"`
8. $D_8$: `reviewer_tracks is None`

$$\text{Total Decisions } D = 8$$
$$V(G) = D + 1 = 8 + 1 = \mathbf{9}$$

---

## 4. Comparison Table: Hand Calculation vs Tools

| Evaluation Method | Cyclomatic Complexity | Cognitive Complexity | Notes / Differences |
|---|---|---|---|
| **Hand Calculation ($E - N + 2P$)** | **9** | N/A | Strictly counts each decomposed short-circuit edge and exception branch. |
| **Hand Calculation ($D + 1$)** | **9** | N/A | Every binary predicate evaluated contributes $1$. Matches $E - N + 2P$. |
| **Radon (Python AST)** | **9** (Rank B) | N/A | Parses Python AST; counts each `or` operator and `except` block as a branch. |
| **SonarQube / SonarScanner** | **9** (or 8 without exception branch) | **11** | Sonar cognitive complexity adds nesting penalties for the inner `if reviewer_tracks is None` (`+1` for `if`, `+1` for depth = `+2`). |

### Why Tool Results May Differ
1. **Short-Circuit Boolean Operators (`or` / `and`):** High-level static analyzers that evaluate lines rather than the underlying CFG may count compound statements (`if A or B or C`) as a single branch. In Python bytecode and true CFG analysis, each condition is a conditional jump node.
2. **Exception Handling:** Radon treats `try/except` blocks as decision branches ($+1$), whereas pure McCabe graphs without exception modeling may treat `try` blocks as linear execution until an instruction raises.
3. **Cognitive Complexity Penalty:** While McCabe Cyclomatic Complexity counts paths regardless of nesting ($V(G)=9$), Cognitive Complexity penalizes deeply nested decision structures (rating 11 for this function), showing that refactoring into helper methods would improve maintainability.
