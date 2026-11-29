# Two-Constraint Regeneration Demo (T2.3)

**Owner:** Muhammad Abdul Wadood (24i-3055, Member 2)  
**Generator:** `tools/generator/generate.py`  
**Spec:** `api/openapi.yaml`

---

## 1. Constraints Changed in `api/openapi.yaml`

Two constraints in `components.schemas.SubmissionCreateRequest.properties` were modified in a demo run to verify automatic EP & 3-point BVA regeneration:

1. **String constraint (`title.maxLength`):** `1000` -> `250`
2. **Integer constraint (`slot_count.maximum`):** `100` -> `10`

```diff
--- a/api/openapi.yaml
+++ b/api/openapi.yaml
@@ -47,7 +47,7 @@
         title:
           type: string
           minLength: 1
-          maxLength: 1000
+          maxLength: 250
           description: Proposal title (BR-01)
...
         slot_count:
           type: integer
           minimum: 1
-          maximum: 100
+          maximum: 10
```

---

## 2. Regeneration Command

```bash
python tools/generator/generate.py --spec api/openapi.yaml --out-dir generated
```

Execution time: **< 1 second** (well within the 5-minute viva live-task target).

---

## 3. Before vs. After Diff (`generated/SubmissionCreateRequest.json`)

```diff
--- before/SubmissionCreateRequest.json
+++ after/SubmissionCreateRequest.json
@@ -60,25 +60,25 @@
       "field": "title",
       "technique": "BVA",
-      "class_or_boundary": "bva_below_maxLength_1000",
+      "class_or_boundary": "bva_below_maxLength_250",
       "omit": false,
-      "value": "<999 x's>",
+      "value": "<249 x's>",
       "expected_outcome": "accept"
     },
     {
       "schema": "SubmissionCreateRequest",
       "field": "title",
       "technique": "BVA",
-      "class_or_boundary": "bva_at_maxLength_1000",
+      "class_or_boundary": "bva_at_maxLength_250",
       "omit": false,
-      "value": "<1000 x's>",
+      "value": "<250 x's>",
       "expected_outcome": "accept"
     },
     {
       "schema": "SubmissionCreateRequest",
       "field": "title",
       "technique": "BVA",
-      "class_or_boundary": "bva_above_maxLength_1000",
+      "class_or_boundary": "bva_above_maxLength_250",
       "omit": false,
-      "value": "<1001 x's>",
+      "value": "<251 x's>",
       "expected_outcome": "reject"
     },
@@ -483,25 +483,25 @@
       "field": "slot_count",
       "technique": "BVA",
-      "class_or_boundary": "bva_below_maximum_100",
+      "class_or_boundary": "bva_below_maximum_10",
       "omit": false,
-      "value": 99,
+      "value": 9,
       "expected_outcome": "accept"
     },
     {
       "schema": "SubmissionCreateRequest",
       "field": "slot_count",
       "technique": "BVA",
-      "class_or_boundary": "bva_at_maximum_100",
+      "class_or_boundary": "bva_at_maximum_10",
       "omit": false,
-      "value": 100,
+      "value": 10,
       "expected_outcome": "accept"
     },
     {
       "schema": "SubmissionCreateRequest",
       "field": "slot_count",
       "technique": "BVA",
-      "class_or_boundary": "bva_above_maximum_100",
+      "class_or_boundary": "bva_above_maximum_10",
       "omit": false,
-      "value": 101,
+      "value": 11,
       "expected_outcome": "reject"
     },
```

---

## 4. Effect on API Tests (`tests/team/api/`)

Because `tests/team/api/test_submissions_generated.py` loads `generated/SubmissionCreateRequest.json` dynamically via `@pytest.mark.parametrize`:
- **No test code changes** are required when `api/openapi.yaml` changes.
- `bva_above_maxLength_250` (251 chars, expected `reject`) will **fail** against the unmodified `pretalx` server (which still allows up to 1000 chars and returns HTTP 201 instead of 400), immediately exposing the contract mismatch between the updated spec and the server.
- Similarly, `bva_above_maximum_10` (`slot_count = 11`, expected `reject`) will **fail** if the server has no upper bound of 10 on `slot_count`, flagging an API validation gap.
