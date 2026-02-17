# BPR vs VBPR — Full dataset (sports)

**Date:** 2026-02-07

## Best configuration (single-run checkpoints)
- **BPR:** reg_weight=0.1, seed=999
- **VBPR:** reg_weight=2.0, seed=999

## Best Test metrics (higher is better)

| Metric | BPR | VBPR | Δ (VBPR − BPR) |
|---|---:|---:|---:|
| Recall@1 | 0.0085 | 0.0099 | +0.0014 |
| Recall@5 | 0.0286 | 0.0342 | +0.0056 |
| Recall@10 | 0.0441 | 0.0538 | +0.0097 |
| Recall@20 | 0.0659 | 0.0821 | +0.0162 |
| Recall@50 | 0.1109 | 0.1357 | +0.0248 |
| NDCG@1 | 0.0095 | 0.0109 | +0.0014 |
| NDCG@5 | 0.0191 | 0.0226 | +0.0035 |
| NDCG@10 | 0.0242 | 0.0291 | +0.0049 |
| NDCG@20 | 0.0299 | 0.0364 | +0.0065 |
| NDCG@50 | 0.0390 | 0.0473 | +0.0083 |
| Precision@1 | 0.0095 | 0.0109 | +0.0014 |
| Precision@5 | 0.0064 | 0.0076 | +0.0012 |
| Precision@10 | 0.0050 | 0.0060 | +0.0010 |
| Precision@20 | 0.0037 | 0.0046 | +0.0009 |
| Precision@50 | 0.0025 | 0.0031 | +0.0006 |
| MAP@1 | 0.0095 | 0.0109 | +0.0014 |
| MAP@5 | 0.0155 | 0.0182 | +0.0027 |
| MAP@10 | 0.0175 | 0.0207 | +0.0032 |
| MAP@20 | 0.0190 | 0.0227 | +0.0037 |
| MAP@50 | 0.0204 | 0.0244 | +0.0040 |

## Summary
- **VBPR outperforms BPR across all reported metrics** on the full sports dataset.
- Largest gains are in Recall@50 and Recall@20.

## Charts
- [full_work/metrics/bpr_vs_vbpr_recall_ndcg.png](full_work/metrics/bpr_vs_vbpr_recall_ndcg.png)
- [full_work/metrics/bpr_vs_vbpr_all_metrics.png](full_work/metrics/bpr_vs_vbpr_all_metrics.png)
- [full_work/metrics/top1_score_hist_bpr_vs_vbpr.png](full_work/metrics/top1_score_hist_bpr_vs_vbpr.png)

## Sources
- full_work/logs/BPR-sports-Feb-07-2026-00-39-03.log
- full_work/logs/VBPR-sports-Feb-07-2026-00-39-03.log
