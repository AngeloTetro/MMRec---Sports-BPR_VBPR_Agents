# Top-1 Recommendations Comparison (BPR vs VBPR)

## Summary Statistics

| Metric | BPR | VBPR | Diff (VBPR-BPR) |
|--------|-----|------|-----------------|
| Top-1 Avg Score | 3.679969 | 3.702162 | 0.022192 |
| Evaluated users | 100 | 100 | - |

## Dataset Info

- **Dataset**: Amazon Sports and Outdoors (subset)
- **Users**: 100 (filtered by activity)
- **Items**: 4,629
- **Interactions**: 6,846
- **Model comparison**: Collaborative (BPR) vs Multimodal (VBPR with visual features)

## Interpretation

- **BPR** (Bayesian Personalized Ranking): Collaborative baseline
- **VBPR** (Visual BPR): Multimodal model with visual features

A higher top-1 score indicates the model is more confident in its recommendation.

## Sample Predictions (first 20 users)

|   user_id |   BPR_top1_item |   BPR_top1_score |   VBPR_top1_item |   VBPR_top1_score |
|----------:|----------------:|-----------------:|-----------------:|------------------:|
|         5 |           11842 |          3.56803 |            15983 |           3.81813 |
|       129 |            5334 |          3.60952 |            15641 |           4.13669 |
|       133 |           17230 |          3.27263 |              934 |           3.59723 |
|       169 |           10260 |          4.27986 |             9217 |           3.55407 |
|       171 |            1193 |          3.68452 |             4069 |           3.74332 |
|       173 |           15983 |          3.75412 |             7430 |           3.61094 |
|       184 |           17669 |          4.02027 |             5593 |           3.85767 |
|       254 |           16870 |          3.62064 |            10746 |           4.29798 |
|       278 |           11713 |          3.69985 |            11876 |           4.20845 |
|       310 |           17739 |          3.32512 |             5511 |           3.65297 |
|       363 |            1445 |          3.16892 |            17956 |           3.411   |
|       421 |            3498 |          3.72994 |            11214 |           3.94037 |
|       422 |           15399 |          3.53479 |             9441 |           3.94541 |
|       476 |            3615 |          3.36676 |             7037 |           3.69146 |
|       483 |            6207 |          4.17058 |             3300 |           3.5673  |
|       484 |            3305 |          3.60382 |             8864 |           3.23715 |
|       501 |           13562 |          3.4999  |             5477 |           3.39783 |
|       571 |           10681 |          3.47722 |             1394 |           4.80488 |
|       592 |            3921 |          3.26067 |             8769 |           4.10163 |
|       622 |           15769 |          3.76279 |             8093 |           3.99945 |

## Files Generated

- `top1_bpr_sports_subset.csv`: Top-1 predictions for all users from BPR
- `top1_vbpr_sports_subset.csv`: Top-1 predictions for all users from VBPR
- `top1_comparison_sports_subset.csv`: Side-by-side comparison
- `TOP1_PREDICTIONS_SUMMARY.md`: This summary document
