# Multiple Condition Coverage (MCC) & MC/DC Derivation (T1.3)

**System under test:** pretalx (`887525d8d3939172a4f3a52b3c8a48148608898a`, `baseline-v1`)  
**Scope:** Critical Business-Logic Decision Modules  
**Owner:** Jehangir Ahmed (24i-3143, Member 1)

---

## 1. Critical Module 1: `is_cfp_open`

- **Location:** `src/pretalx/submission/rules.py:51-53`
- **Source Code:**
  ```python
  @rules.predicate
  def is_cfp_open(user, obj):
      event = getattr(obj, "event", None)
      return event and event.is_public and event.cfp.is_open
  ```
- **Boolean Formulation:**
  $$\text{Decision } D = C_1 \land C_2 \land C_3$$
  - $C_1$: `event is not None`
  - $C_2$: `event.is_public == True`
  - $C_3$: `event.cfp.is_open == True`

---

### Full MCC (Multiple Condition Coverage) Truth Table ($2^3 = 8$ Combinations)

| Row # | $C_1$ (`event`) | $C_2$ (`is_public`) | $C_3$ (`cfp.is_open`) | Outcome $D$ | Test Method Mapping |
|---|:---:|:---:|:---:|:---:|---|
| **1** | **True** | **True** | **True** | **True** | `test_mcc_row_1_mcdc_baseline` |
| **2** | **True** | **True** | **False** | **False** | `test_mcc_row_2_mcdc_c3_pair` |
| **3** | **True** | **False** | **True** | **False** | `test_mcc_row_3_mcdc_c2_pair` |
| **4** | True | False | False | False | `test_mcc_row_4` |
| **5** | **False** | True | True | **False** | `test_mcc_row_5_mcdc_c1_pair` |
| **6** | False | True | False | False | Covered via short-circuit of $C_1$ |
| **7** | False | False | True | False | Covered via short-circuit of $C_1$ |
| **8** | False | False | False | False | Covered via short-circuit of $C_1$ |

---

### Derivation of MC/DC (Modified Condition / Decision Coverage) Independence Pairs

For $N = 3$ conditions, pure MC/DC requires a minimal set of $N + 1 = 4$ test cases where each condition is shown to independently flip the decision outcome while other conditions remain fixed.

#### 1. Independence Pair for Condition $C_1$ (`event` exists)
- **Selected Pair:** **(Row 1, Row 5)**
- **Verification:**
  - In Row 1: $C_1 = \text{True}, C_2 = \text{True}, C_3 = \text{True} \implies D = \text{True}$
  - In Row 5: $C_1 = \text{False}, C_2 = \text{True}, C_3 = \text{True} \implies D = \text{False}$
  - **Conclusion:** $C_2$ and $C_3$ are held constant (True); flipping $C_1$ from True to False independently flips outcome $D$ from True to False.

#### 2. Independence Pair for Condition $C_2$ (`is_public`)
- **Selected Pair:** **(Row 1, Row 3)**
- **Verification:**
  - In Row 1: $C_1 = \text{True}, C_2 = \text{True}, C_3 = \text{True} \implies D = \text{True}$
  - In Row 3: $C_1 = \text{True}, C_2 = \text{False}, C_3 = \text{True} \implies D = \text{False}$
  - **Conclusion:** $C_1$ and $C_3$ are held constant (True); flipping $C_2$ from True to False independently flips outcome $D$ from True to False.

#### 3. Independence Pair for Condition $C_3$ (`cfp.is_open`)
- **Selected Pair:** **(Row 1, Row 2)**
- **Verification:**
  - In Row 1: $C_1 = \text{True}, C_2 = \text{True}, C_3 = \text{True} \implies D = \text{True}$
  - In Row 2: $C_1 = \text{True}, C_2 = \text{True}, C_3 = \text{False} \implies D = \text{False}$
  - **Conclusion:** $C_1$ and $C_2$ are held constant (True); flipping $C_3$ from True to False independently flips outcome $D$ from True to False.

### Minimal MC/DC Test Suite
The union of independence pairs yields the minimal optimal set of $N+1 = 4$ tests:
$$\mathbf{T}_{\text{MCDC}} = \{\text{Row 1}, \text{Row 2}, \text{Row 3}, \text{Row 5}\}$$

---

## 2. Critical Module 2: `can_be_reviewed`

- **Location:** `src/pretalx/submission/rules.py:135-141`
- **Source Code:**
  ```python
  @rules.predicate
  def can_be_reviewed(user, obj):
      if not obj:
          return False
      obj = getattr(obj, "submission", obj)
      phase = obj.event.active_review_phase and obj.event.active_review_phase.can_review
      state = obj.state == SubmissionStates.SUBMITTED
      return bool(state and phase)
  ```
- **Boolean Formulation:**
  $$\text{Decision } D = A \land B \quad (\text{given } \text{obj} \neq \text{None})$$
  - Condition $A$: `obj.state == SubmissionStates.SUBMITTED`
  - Condition $B$: `obj.event.active_review_phase.can_review == True`

### Full MCC Truth Table ($2^2 = 4$ Combinations)

| Row # | Condition $A$ (State) | Condition $B$ (Phase) | Outcome $D$ | Test Method Mapping |
|---|:---:|:---:|:---:|---|
| **1** | **True** | **True** | **True** | `test_row_1_mcdc_baseline` |
| **2** | **True** | **False** | **False** | `test_row_2_mcdc_b_pair` |
| **3** | **False** | **True** | **False** | `test_row_3_mcdc_a_pair` |
| **4** | False | False | False | `test_row_4` |

### MC/DC Independence Pairs
- **For Condition $A$:** **(Row 1, Row 3)**  
  $B$ is True in both; flipping $A$ flips outcome $D$ from True to False.
- **For Condition $B$:** **(Row 1, Row 2)**  
  $A$ is True in both; flipping $B$ flips outcome $D$ from True to False.

### Minimal MC/DC Test Suite:
$$\mathbf{T}_{\text{MCDC}} = \{\text{Row 1}, \text{Row 2}, \text{Row 3}\} \quad (N+1 = 3\text{ tests})$$
All rows are implemented and verified in `tests/team/unit/test_critical_mcc_mcdc.py`.
