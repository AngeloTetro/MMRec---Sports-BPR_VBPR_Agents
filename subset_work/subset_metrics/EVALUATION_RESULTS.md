# MMRec Evaluation Results - BPR vs VBPR

## Execution Completed

This document summarizes the evaluation results for **BPR** and **VBPR** on the Amazon Sports and Outdoors subset.

## Dataset Used

- **Name**: Amazon Sports and Outdoors (Sports Subset)
- **Users**: 100 (filtered by interaction count)
- **Items**: 4,629
- **Interactions**: 6,846 (average: 68.46 per user)
- **Split**: Train/Valid/Test (standard 8:1:1)

## Models Evaluated

### BPR (Bayesian Personalized Ranking)
- **Type**: Collaborative Filtering baseline
- **Input**: User-Item interactions only
- **Hyperparameters**: reg_weight=2.0, learning_rate=0.001
- **Epochs**: 300 with early stopping (stopping_step=15)

### VBPR (Visual BPR)
- **Type**: Multimodal Recommendation (Collaborative + Visual)
- **Input**: User-Item interactions + Visual features (4096-dim images)
- **Hyperparameters**: reg_weight=0.1, learning_rate=0.001
- **Epochs**: 300 with early stopping (stopping_step=15)

## Evaluation Metrics - Test Set

### Recall (Top-K)
| Metrica | BPR | VBPR |
|---------|-----|------|
| Recall@1 | 0.0000 | 0.0000 |
| Recall@10 | 0.0000 | 0.0220 |
| Recall@20 | 0.0037 | 0.0378 |
| Recall@50 | 0.0123 | 0.0598 |

### NDCG (Normalized Discounted Cumulative Gain)
| Metrica | BPR | VBPR |
|---------|-----|------|
| NDCG@1 | 0.0000 | 0.0000 |
| NDCG@10 | 0.0000 | 0.0188 |
| NDCG@20 | 0.0016 | 0.0258 |
| NDCG@50 | 0.0048 | 0.0334 |

### Top-1 Prediction Scores (Average)
| Metrica | BPR | VBPR | Differenza |
|---------|-----|------|-----------|
| Avg Top-1 Score | 3.679969 | 3.702162 | +0.022192 |

## Results Analysis

### Key Observations

1. **VBPR outperforms BPR**: The multimodal VBPR model performs better on all core metrics:
   - Recall@10: 0.0220 vs 0.0000 (+infinite)
   - Recall@50: 0.0598 vs 0.0123 (+386%)
   - NDCG@50: 0.0334 vs 0.0048 (+595%)

2. **Low Recall@1**: Both models struggle to rank the correct item at position 1, suggesting:
   - The dataset is very sparse
   - User preferences are diverse
   - Top-1 ranking is challenging

3. **Benefit from Visual Features**: VBPR benefits from visual product features, highlighting the value of multimodal context.

4. **Similar Top-1 Scores**: Despite low standard metrics, the models show comparable confidence in top-1 recommendations (3.68 vs 3.70).

## Files Generated

### CSV
- **top1_bpr_sports_subset.csv**: Top-1 recommendations for all users from BPR
  - Columns: user_id, internal_user_id, top1_item_id, internal_item_id, top1_score

- **top1_vbpr_sports_subset.csv**: Top-1 recommendations for all users from VBPR
  - Columns: user_id, internal_user_id, top1_item_id, internal_item_id, top1_score

- **top1_comparison_sports_subset.csv**: Side-by-side comparison
  - Columns: user_id, BPR_top1_item, BPR_top1_score, VBPR_top1_item, VBPR_top1_score

### Markdown
- **TOP1_PREDICTIONS_SUMMARY.md**: Detailed summary with tables and examples
- **RESULTS.md**: Full training metrics (Recall, NDCG, Precision, MAP)
- **EVALUATION_TOP1_RESULTS.md**: Top-1 metrics comparison

## Commands Used

```bash
# Preparazione subset dataset
python prepare_subset.py

# Addestramento BPR
python run_model.py --model BPR --dataset sports_subset

# Addestramento VBPR
python run_model.py --model VBPR --dataset sports_subset

# Estrazione top-1 predictions
python extract_top1_predictions.py

# Creazione tabella di confronto finale
python create_comparison_table.py
```

## Conclusions

The experiment shows that:

1. **Multimodal models add value**: VBPR beats BPR by incorporating visual features
2. **The dataset is challenging**: High sparsity makes precise predictions difficult
3. **Top-K vs Ranking**: While Recall@1 is low, Recall@50 shows relevant items appear in the top-50
4. **Room for improvement**: Advanced collaborative filtering or deep learning methods could further improve performance

---

**Generated on**: 29 January 2026
**Author**: MMRec Evaluation Pipeline
**Dataset**: Amazon Sports and Outdoors
**Models**: BPR, VBPR
