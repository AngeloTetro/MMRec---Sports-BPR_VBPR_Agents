"""
Script per confrontare le raccomandazioni BPR e VBPR
Estrae in un CSV le coppie (user, item) dove entrambi i modelli suggeriscono lo stesso top-1 item
"""

import pandas as pd
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
METRICS_DIR = ROOT_DIR / 'subset_work' / 'subset_metrics'

print("=" * 70)
print("CONFRONTO RACCOMANDAZIONI BPR vs VBPR")
print("=" * 70)

# 1. Carica i file CSV
print("\n[1] Caricamento file CSV...")
bpr_df = pd.read_csv(METRICS_DIR / 'bpr_scores_with_recall.csv')
vbpr_df = pd.read_csv(METRICS_DIR / 'vbpr_scores_with_recall.csv')

print(f"    BPR: {len(bpr_df)} righe")
print(f"    VBPR: {len(vbpr_df)} righe")
print(f"    Colonne BPR: {bpr_df.columns.tolist()}")
print(f"    Colonne VBPR: {vbpr_df.columns.tolist()}")

# 2. Rinomina le colonne per chiarezza durante il merge
print("\n[2] Preparazione merge...")
bpr_df_renamed = bpr_df.rename(columns={
    'top1_item_id': 'bpr_top1_item_id',
    'internal_item_id': 'bpr_internal_item_id',
    'top1_score': 'bpr_top1_score',
    'recall@1': 'bpr_recall@1'
})

vbpr_df_renamed = vbpr_df.rename(columns={
    'top1_item_id': 'vbpr_top1_item_id',
    'internal_item_id': 'vbpr_internal_item_id',
    'top1_score': 'vbpr_top1_score',
    'recall@1': 'vbpr_recall@1'
})

# 3. Merge sui campi comuni (user_id e internal_user_id)
merged_df = pd.merge(
    bpr_df_renamed[['user_id', 'internal_user_id', 'bpr_top1_item_id', 'bpr_internal_item_id', 'bpr_top1_score', 'bpr_recall@1']],
    vbpr_df_renamed[['user_id', 'internal_user_id', 'vbpr_top1_item_id', 'vbpr_internal_item_id', 'vbpr_top1_score', 'vbpr_recall@1']],
    on=['user_id', 'internal_user_id'],
    how='inner'
)

print(f"    Merged: {len(merged_df)} righe")

# 4. Filtra dove BPR e VBPR consigliano lo stesso item
print("\n[3] Filtraggio raccomanmdazioni comuni...")
common_df = merged_df[merged_df['bpr_top1_item_id'] == merged_df['vbpr_top1_item_id']].copy()

print(f"    Raccomandazioni comuni: {len(common_df)}")
print(f"    Percentuale di accordo: {(len(common_df) / len(merged_df) * 100):.2f}%")

# 5. Rinomina la colonna item comune
common_df = common_df.rename(columns={
    'bpr_top1_item_id': 'common_top1_item_id'
})

# Riordina le colonne per leggibilità
output_df = common_df[[
    'user_id',
    'internal_user_id',
    'common_top1_item_id',
    'bpr_internal_item_id',
    'vbpr_internal_item_id',
    'bpr_top1_score',
    'vbpr_top1_score',
    'bpr_recall@1',
    'vbpr_recall@1'
]].copy()

# Rinomina la colonna dell'internal_item_id per chiarezza
output_df = output_df.rename(columns={
    'bpr_internal_item_id': 'common_internal_item_id'
})

# Rimuovi la duplicata
output_df = output_df.drop(columns=['vbpr_internal_item_id'])

# 6. Salva il CSV
output_file = METRICS_DIR / 'common_recommendations_bpr_vbpr.csv'
output_df.to_csv(output_file, index=False)

print(f"\n[4] Salvataggio risultati...")
print(f"    File: {output_file}")
print(f"    Righe: {len(output_df)}")

# 7. Statistiche
print(f"\n[5] STATISTICHE")
print(f"    Score BPR (media): {output_df['bpr_top1_score'].mean():.4f}")
print(f"    Score VBPR (media): {output_df['vbpr_top1_score'].mean():.4f}")
print(f"    Recall@1 BPR (successi): {output_df['bpr_recall@1'].sum()}")
print(f"    Recall@1 VBPR (successi): {output_df['vbpr_recall@1'].sum()}")

# Differenza di score
output_df['score_difference'] = output_df['vbpr_top1_score'] - output_df['bpr_top1_score']
print(f"\n    Differenza VBPR - BPR (media): {output_df['score_difference'].mean():.4f}")
print(f"    VBPR più alto in: {(output_df['score_difference'] > 0).sum()} casi")
print(f"    BPR più alto in: {(output_df['score_difference'] < 0).sum()} casi")
print(f"    Pari: {(output_df['score_difference'] == 0).sum()} casi")

print("\n" + "=" * 70)
print("✓ Analisi completata!")
print("=" * 70)

# Mostra prime righe
print("\nPrime 10 raccomandazioni comuni:")
print(output_df.head(10).to_string())
