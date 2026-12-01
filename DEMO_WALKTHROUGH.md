# ClaimSense Demo Walkthrough

---

## Scenario

Investigating claim:

```text
CLM1006
```

Customer:

```text
Sana Khan
```

Incident:

```text
Engine damage reported after driving through flooded road
```

---

## Step 1

Open application:

```text
http://127.0.0.1:8000
```

---

## Step 2

Select:

```text
CLM1006
```

from Claims table.

---

## Step 3

Run:

```text
Agent Investigation
```

---

## Step 4

Agent workflow executes:

1. Retrieve claim
2. Verify policy
3. Find missing documents
4. Search policy KB
5. Analyze incident
6. Financial review
7. Summary generation
8. Recommendation

---

## Step 5

Observe missing documents:

```text
Surveyor Report
Repair Estimate
```

---

## Step 6

Observe policy references:

```text
Water Damage
Hydrostatic Lock
Engine Protection
```

---

## Step 7

Observe recommendation:

```text
REQUEST_DOCUMENTS
```

No approval decision is made.

---

## Step 8

Investigator reviews findings.

---

## Step 9

Use Approval Section.

Options:

```text
Approve
Reject
Request Further Investigation
```

---

## Step 10

System requests confirmation before changing status.

---

## Result

Human investigator remains final decision maker.

ClaimSense provides:

- Structured analysis
- Risk indicators
- Policy retrieval
- Missing information detection
- Investigation guidance

while maintaining human review and approval controls.