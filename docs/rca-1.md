# Root Cause Analysis 1: State Machine Transition Bypass (T3.6)

**Defect ID:** `WKN-API-01` / Issue #15  
**Severity:** Medium | **Priority:** P2  
**Linked Risk:** `PR-02` (Critical, Score: 20) | **Requirement:** `REQ-06`  
**Owner:** Khurram Naveed (Member 3)

---

## 1. Problem Statement

During API boundary testing, it was discovered that calling `POST /api/events/sqe-conf/submissions/<code>/confirm/` with an organiser token on a proposal in the `rejected` state succeeds (HTTP 200) and mutates the proposal directly to `confirmed`. In contrast, the user interface prohibits this transition because `can_be_confirmed` (`src/pretalx/submission/rules.py:76`) strictly requires `state == SubmissionStates.ACCEPTED`.

---

## 2. 5 Whys Analysis

1. **Why was a rejected submission allowed to transition directly to confirmed?**  
   *Because the API view action called the domain transition method `set_submission_state` directly without validating whether the proposal was in an eligible predecessor state.*
2. **Why didn't `set_submission_state` reject the invalid predecessor state?**  
   *Because `set_submission_state` (`domain/submission.py:190`) acts as an internal state executor that clears flags, updates talk slots, and logs actions, but does not maintain an internal state transition lookup table.*
3. **Why was state transition eligibility only checked in the UI rules?**  
   *Because the developers assumed that API consumers would be privileged organisers who only execute valid business actions.*
4. **Why was there a separation between UI predicate guards and API view logic?**  
   *Because pretalx uses the `django-rules` library for view-level permissions and template tag checks, while Django REST Framework viewsets rely on custom permission classes (`ApiPermission`) that check token scopes rather than state-dependent business rules.*
5. **Why wasn't an automated API transition test written during upstream development?**  
   *Because upstream test suites focused on positive happy-path transitions (`submitted -> accepted -> confirmed`) and lacked exhaustive negative state transition matrix testing.*

---

## 3. Fishbone (Ishikawa) Diagram

```mermaid
flowchart LR
    subgraph Architecture
        A1[Rules in django-rules separated from DRF]
        A2[Domain method lacks state lookup table]
    end
    subgraph Verification
        V1[Missing negative state matrix tests]
        V2[Only happy-path API tested upstream]
    end
    subgraph Implementation
        I1[_set_state calls domain directly]
        I2[Assumption that API caller is trusted]
    end
    subgraph Process
        P1[Incomplete specification for API states]
        P2[No requirement for unified guard check]
    end

    A1 --> Problem([Defect: API State Transition Bypass])
    A2 --> Problem
    V1 --> Problem
    V2 --> Problem
    I1 --> Problem
    I2 --> Problem
    P1 --> Problem
    P2 --> Problem
```

---

## 4. Corrective and Preventive Actions

### Corrective Action (Immediate)
- Update `SubmissionViewSet._set_state` in `src/pretalx/api/views/submission.py` to evaluate the corresponding `rules` predicate (e.g. `can_be_confirmed`, `can_be_withdrawn`) before calling `set_submission_state`.
- If the predicate fails, return `HTTP 400 Bad Request` with `{"error": "Submission cannot transition from {current_state} to {target_state}."}`.

### Preventive Action (Long-Term)
- Implement an explicit state transition matrix (Finite State Machine dictionary) directly on the `Submission` model (`ALLOWED_TRANSITIONS = { 'submitted': ['accepted', 'rejected', 'canceled', 'withdrawn'], ... }`).
- Enforce automated state transition test suites (`test_state_transitions.py`) in CI quality gates on all new API endpoints.
