# Score Analysis by Recall@1

## Executive Summary

| Metric | BPR | VBPR |
|--------|-----|------|
| **Recall@1** | 0.0% | 3.0% |
| **Avg Score (Successes)** | nan | 3.646221 |
| **Avg Score (Errors)** | 3.679969 | 3.703892 |
| **Difference** | nan | -0.057670 |

## Interpretation

### 1. Logical Consistency Check

If **Avg Score (Successes) > Avg Score (Errors)**, the model is logically consistent:
- It assigns **higher scores** when it gets top-1 right
- It assigns **lower scores** when it gets top-1 wrong

This validates that the model scoring is aligned with ground truth.

**BPR**: N/A
(diff: nan)

**VBPR**: ✗ INCONSISTENT
(diff: -0.057670)

### 2. Success Cases (Recall@1 = 1)

When the model is correct, which scores does it assign?

**BPR - Successes**: 0 cases
- No successes

**VBPR - Successes**: 3 cases
- Avg score: 3.646221
- Range: 3.485411 - 3.883987
- Std dev: 0.210136

### 3. Error Cases (Recall@1 = 0)

When the model is wrong, which scores does it assign?

**BPR - Errors**: 100 cases
- Avg score: 3.679969
- Range: 3.168916 - 5.046826
- Std dev: 0.340269

**VBPR - Errors**: 97 cases
- Avg score: 3.703892
- Range: 3.183468 - 4.864017
- Std dev: 0.326528

### 4. Interesting Cases: High-Score Errors

These are cases where the model assigns a **high score but misses** top-1.
These items can be **valid alternatives**, even if not present in the training set.

**BPR**: 25 high-score errors (top 25%, score > 3.9373)
- Avg score: 4.154900
- Score range: 3.945414 - 5.046826
- Candidates for agent review
- **File**: `bpr_high_scoring_errors.csv`

**VBPR**: 24 high-score errors (top 25%, score > 3.8668)
- Avg score: 4.142332
- Score range: 3.876427 - 4.864017
- Candidates for agent review
- **File**: `vbpr_high_scoring_errors.csv`

## Next Steps

1. **Logic Validation**: Verify that the models are consistent (successes > errors)
2. **Agent Review**: For the high-score errors, ask:
   - Is the predicted item still compatible or interesting for the user?
   - Why is the score high if the item was not observed?
3. **Insight**: If the agent validates these errors, the model is likely
   identifying good alternatives not present in the training set

## Files Generated

- `bpr_scores_with_recall.csv` - BPR predictions with Recall@1 column
- `vbpr_scores_with_recall.csv` - VBPR predictions with Recall@1 column
- `bpr_high_scoring_errors.csv` - Interesting BPR errors (high score)
- `vbpr_high_scoring_errors.csv` - Interesting VBPR errors (high score)

