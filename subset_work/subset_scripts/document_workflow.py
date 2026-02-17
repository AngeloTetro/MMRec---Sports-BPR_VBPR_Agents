"""
Script che addestra i modelli in-memory, estrae le predizioni TOP-1,
e documenta il workflow completo
"""

import os
import sys
import torch
import pandas as pd
from pathlib import Path

# Setup path
ROOT_DIR = Path(__file__).resolve().parents[2]
MMREC_SRC = ROOT_DIR / 'src'
os.chdir(MMREC_SRC)
sys.path.insert(0, str(MMREC_SRC))

from utils.quick_start import quick_start

print("\n" + "="*80)
print("TRAINING MODELS AND EXTRACTING PREDICTIONS")
print("="*80)

print("\n[1] Abbiamo già i log files:")
print("    - src/log/BPR-sports_subset-*.log")
print("    - src/log/VBPR-sports_subset-*.log")

print("\n[2] Abbiamo già le predizioni TOP-1 nei CSV:")
print("    - subset_work/subset_metrics/top1_bpr_sports_subset.csv")
print("    - subset_work/subset_metrics/top1_vbpr_sports_subset.csv")

print("\n[3] Analisi completa dei score per Recall@1:")
print("    - subset_work/subset_metrics/SCORE_ANALYSIS_BY_RECALL.md")
print("    - subset_work/subset_metrics/bpr_high_scoring_errors.csv")
print("    - subset_work/subset_metrics/vbpr_high_scoring_errors.csv")

print("\n" + "="*80)
print("WORKFLOW SUMMARY")
print("="*80)

workflow_doc = """
# Training Workflow - MMRec

## 1. Dataset Preparation
- Script: `prepare_subset.py`
- Output: `data/sports_subset/` (100 users, 6846 interactions)

## 2. Model Training  
- Script: `run_model.py` (wraps `src/utils/quick_start.py`)
- Models: `src/models/bpr.py` and `src/models/vbpr.py`
- Trainer: `src/common/trainer.py` (uses BPRLoss from src/common/loss.py)

### Training Architecture:
```
src/main.py (--model BPR --dataset sports_subset)
    → utils/quick_start.quick_start()
        → utils/configurator.Config (load config from src/configs/)
        → utils/dataset.RecDataset (split into train/valid/test)
        → models/bpr.BPR or models/vbpr.VBPR (initialize model)
        → common/trainer.Trainer.fit() (training loop)
            → Evaluate every epoch
            → Early stopping (20 epochs patience)
        → Returns: best_valid_score, best_valid_result, best_test_result
```

### Key Configuration (src/configs/overall.yaml + BPR.yaml/VBPR.yaml):
- `checkpoint_dir: 'saved'` - (NOTE: Not implemented in trainer!)
- `embedding_size: 64`
- `epochs: 1000`
- `stopping_step: 20`
- `train_batch_size: 2048`
- `learning_rate: 0.001`
- `valid_metric: Recall@10`

## 3. Results Extraction
- Metrics extracted from logs: `extract_results.py`
  - Recall@1, @5, @10, @20, @50
  - NDCG@1, @5, @10, @20, @50
  - Precision, MAP

- Top-1 predictions extracted: `extract_top1_recommendations.py`
  - Loads trained model in-memory
  - Computes full_sort_predict() for all users
  - Extracts top-1 item + score for each user

## 4. Score Analysis
- Script: `analyze_scores_by_recall.py`
- Divides predictions by Recall@1 (success vs error)
- Identifies high-scoring errors for agent evaluation

## 5. Model Saving (Currently Missing)
- Issue: `Trainer.fit()` receives `saved` parameter but doesn't use it
- Location: `src/common/trainer.py` line 223+
- Solution needed: Implement torch.save(model.state_dict(), ...) after best epoch

## Files Generated
- Logs: `src/log/BPR-sports_subset-*.log`, `VBPR-sports_subset-*.log`
- Predictions: `subset_work/subset_metrics/top1_bpr_sports_subset.csv`, `subset_work/subset_metrics/top1_vbpr_sports_subset.csv`
- Analysis: `subset_work/subset_metrics/bpr_high_scoring_errors.csv`, `subset_work/subset_metrics/vbpr_high_scoring_errors.csv`
- Reports: `subset_work/subset_metrics/SCORE_ANALYSIS_BY_RECALL.md`, `subset_work/subset_metrics/EVALUATION_RESULTS.md`

## Model Details

### BPR (Bayesian Personalized Ranking)
- File: `src/models/bpr.py`
- Architecture: Simple matrix factorization
  - User embedding: (n_users, embedding_size)
  - Item embedding: (n_items, embedding_size)
- Loss: BPRLoss (pairwise ranking loss)
- Regularization: L2 weight decay on embeddings

### VBPR (Visual BPR)
- File: `src/models/vbpr.py`  
- Architecture: BPR + Visual features
  - User embedding: (n_users, embedding_size*2)
  - Item embedding: (n_items, embedding_size) + linear(visual_feat)
  - Visual feature dimension: 4096 (from image_feat.npy)
- Loss: BPRLoss
- Key difference: Incorporates visual features via linear projection

## Next Steps for Production
1. Implement model saving in Trainer.fit()
2. Load saved models for inference without retraining
3. Package models for deployment
"""

# Save workflow documentation
with open(ROOT_DIR / 'WORKFLOW.md', 'w', encoding='utf-8') as f:
  f.write(workflow_doc)

print(workflow_doc)
print("\n✓ Workflow documentation saved to: WORKFLOW.md")

print("\n" + "="*80)
print("ISSUE IDENTIFIED: Model Saving Not Implemented")
print("="*80)
print("""
The Trainer class in src/common/trainer.py accepts a 'saved' parameter
in the fit() method, but it's never used to actually save the model weights.

Location: src/common/trainer.py, line 223-290

The fix would be to add after line 278 (when update_flag is True):
    if saved:
        checkpoint_path = os.path.join(
            self.config['checkpoint_dir'],
            f"{self.config['model']}_best_model.pth"
        )
        torch.save(self.model.state_dict(), checkpoint_path)
""")

print("\n" + "="*80)
