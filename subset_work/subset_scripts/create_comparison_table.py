"""
Script per creare la tabella di confronto finale dai CSV generati
"""

import pandas as pd
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
METRICS_DIR = ROOT_DIR / 'subset_work' / 'subset_metrics'
os.makedirs(METRICS_DIR, exist_ok=True)

print("=" * 80)
print("CREAZIONE TABELLA FINALE DI CONFRONTO")
print("=" * 80)

# Carica i dati BPR e VBPR
print("\n[1] Caricamento dati BPR e VBPR...")

bpr_data = pd.read_csv(METRICS_DIR / 'top1_bpr_sports_subset.csv')
vbpr_data = pd.read_csv(METRICS_DIR / 'top1_vbpr_sports_subset.csv')

print(f"    BPR: {len(bpr_data)} utenti")
print(f"    VBPR: {len(vbpr_data)} utenti")

# Crea la tabella di confronto
print("\n[2] Creazione tabella di confronto...")

# Rename columns per distinguere i modelli
bpr_compare = bpr_data[['user_id', 'top1_item_id', 'top1_score']].copy()
bpr_compare.columns = ['user_id', 'BPR_top1_item', 'BPR_top1_score']

vbpr_compare = vbpr_data[['user_id', 'top1_item_id', 'top1_score']].copy()
vbpr_compare.columns = ['user_id', 'VBPR_top1_item', 'VBPR_top1_score']

# Merge on user_id
comparison = bpr_compare.merge(vbpr_compare, on='user_id', how='inner')

# Calcola statistiche
bpr_avg_score = bpr_compare['BPR_top1_score'].mean()
vbpr_avg_score = vbpr_compare['VBPR_top1_score'].mean()

print(f"\n[3] Statistiche:")
print(f"    BPR - Top-1 Avg Score: {bpr_avg_score:.6f}")
print(f"    VBPR - Top-1 Avg Score: {vbpr_avg_score:.6f}")
print(f"    Differenza (VBPR - BPR): {vbpr_avg_score - bpr_avg_score:.6f}")
print(f"    Utenti nel confronto: {len(comparison)}")

# Salva tabella di confronto
print("\n[4] Salvataggio file...")

comparison_path = METRICS_DIR / 'top1_comparison_sports_subset.csv'
comparison.to_csv(comparison_path, index=False)
print(f"    ✓ CSV: {comparison_path}")

# Crea markdown summary
summary_md = """# Top-1 Recommendations Comparison (BPR vs VBPR)

## Summary Statistics

| Metric | BPR | VBPR | Diff (VBPR-BPR) |
|--------|-----|------|-----------------|
| Top-1 Avg Score | {:.6f} | {:.6f} | {:.6f} |
| Utenti evaluati | {} | {} | - |

## Dataset Info

- **Dataset**: Amazon Sports and Outdoors (subset)
- **Users**: 100 (filtered by activity)
- **Items**: 4,629
- **Interactions**: 6,846
- **Model comparison**: Collaborative (BPR) vs Multimodal (VBPR with visual features)

## Interpretazione

- **BPR** (Bayesian Personalized Ranking): Modello baseline collaborativo
- **VBPR** (Visual BPR): Modello multimodale che incorpora caratteristiche visive

Uno score più alto nella top-1 recommendation indica che il modello è più "fiducioso" nella sua raccomandazione.

## Sample Predictions (prime 20 utenti)

{}

## Files Generated

- `subset_work/subset_metrics/top1_bpr_sports_subset.csv`: Top-1 predictions for all users from BPR
- `subset_work/subset_metrics/top1_vbpr_sports_subset.csv`: Top-1 predictions for all users from VBPR
- `subset_work/subset_metrics/top1_comparison_sports_subset.csv`: Side-by-side comparison
- `subset_work/subset_metrics/TOP1_PREDICTIONS_SUMMARY.md`: This summary document
"""

with open(METRICS_DIR / 'TOP1_PREDICTIONS_SUMMARY.md', 'w') as f:
    f.write(summary_md.format(
        bpr_avg_score,
        vbpr_avg_score,
        vbpr_avg_score - bpr_avg_score,
        len(comparison),
        len(comparison),
        comparison.head(20).to_markdown(index=False)
    ))

print(f"    ✓ Markdown: TOP1_PREDICTIONS_SUMMARY.md")

print("\n" + "=" * 80)
print("COMPLETATO!")
print("=" * 80)
print(f"\nTabella finale salvata in: subset_work/subset_metrics/top1_comparison_sports_subset.csv")
print(f"Anteprima (prime 5 righe):")
print(comparison.head())
