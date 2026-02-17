"""
Analizza gli score divisi per Recall@1 - usando il file .inter originale
"""

import pandas as pd
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
METRICS_DIR = ROOT_DIR / 'subset_work' / 'subset_metrics'
os.makedirs(METRICS_DIR, exist_ok=True)

print("=" * 80)
print("ANALISI SCORE DIVISI PER RECALL@1")
print("=" * 80)

# [1] Carica i CSV con le predizioni
print("\n[1] Caricamento predizioni...")

bpr_pred = pd.read_csv(METRICS_DIR / 'top1_bpr_sports_subset.csv')
vbpr_pred = pd.read_csv(METRICS_DIR / 'top1_vbpr_sports_subset.csv')

print(f"    BPR predictions: {len(bpr_pred)}")
print(f"    VBPR predictions: {len(vbpr_pred)}")

# [2] Carica tutte le interazioni
print("\n[2] Caricamento interazioni...")

inter_file = ROOT_DIR / 'data' / 'sports_subset' / 'sports_subset.inter'
inter_df = pd.read_csv(inter_file, sep='\t')

print(f"    Colonne: {list(inter_df.columns)}")
print(f"    Total interazioni: {len(inter_df)}")

# Determina il campo user/item
user_field = [col for col in inter_df.columns if 'user' in col.lower()][0]
item_field = [col for col in inter_df.columns if 'item' in col.lower()][0]

print(f"    User field: {user_field}")
print(f"    Item field: {item_field}")

# [3] Calcolo Recall@1
print("\n[3] Calcolo Recall@1...")

# Crea mapping user -> items disponibili
user_items = inter_df.groupby(user_field)[item_field].apply(set).to_dict()

print(f"    Utenti unici: {len(user_items)}")

# Calcola Recall@1
bpr_pred['recall@1'] = bpr_pred.apply(
    lambda row: 1 if row['internal_item_id'] in user_items.get(row['internal_user_id'], set()) else 0,
    axis=1
)

vbpr_pred['recall@1'] = vbpr_pred.apply(
    lambda row: 1 if row['internal_item_id'] in user_items.get(row['internal_user_id'], set()) else 0,
    axis=1
)

bpr_recall1_pct = bpr_pred['recall@1'].mean() * 100
vbpr_recall1_pct = vbpr_pred['recall@1'].mean() * 100

print(f"    BPR Recall@1: {bpr_recall1_pct:.1f}% ({int(bpr_pred['recall@1'].sum())}/100)")
print(f"    VBPR Recall@1: {vbpr_recall1_pct:.1f}% ({int(vbpr_pred['recall@1'].sum())}/100)")

# [4] Analisi BPR
print("\n" + "=" * 80)
print("ANALISI SCORE - BPR")
print("=" * 80)

bpr_success = bpr_pred[bpr_pred['recall@1'] == 1]
bpr_errors = bpr_pred[bpr_pred['recall@1'] == 0]

print(f"\n✓ SUCCESSI (Recall@1 = 1) - {len(bpr_success)} casi")
if len(bpr_success) > 0:
    print(f"    Score medio: {bpr_success['top1_score'].mean():.6f}")
    print(f"    Score range: {bpr_success['top1_score'].min():.6f} - {bpr_success['top1_score'].max():.6f}")
    print(f"    Std dev: {bpr_success['top1_score'].std():.6f}")
else:
    print(f"    (Nessun successo)")

print(f"\n✗ ERRORI (Recall@1 = 0) - {len(bpr_errors)} casi")
if len(bpr_errors) > 0:
    print(f"    Score medio: {bpr_errors['top1_score'].mean():.6f}")
    print(f"    Score range: {bpr_errors['top1_score'].min():.6f} - {bpr_errors['top1_score'].max():.6f}")
    print(f"    Std dev: {bpr_errors['top1_score'].std():.6f}")
    
    # Errori con score alto (top 25%)
    if len(bpr_errors) > 0:
        threshold_75 = bpr_errors['top1_score'].quantile(0.75)
        high_score_errors = bpr_errors[bpr_errors['top1_score'] > threshold_75]
        
        if len(high_score_errors) > 0:
            print(f"\n    ⚠️  ERRORI CON SCORE ALTO (top 25%, score > {threshold_75:.4f}): {len(high_score_errors)} casi")
            print(f"        Score medio di questi errori: {high_score_errors['top1_score'].mean():.6f}")
            print(f"\n        Esempi di errori interessanti (da analizzare con l'agente):")
            for idx, row in high_score_errors.head(5).iterrows():
                print(f"          • User {row['user_id']}: predicted item {row['top1_item_id']}, score {row['top1_score']:.4f}")

# [5] Analisi VBPR
print("\n" + "=" * 80)
print("ANALISI SCORE - VBPR")
print("=" * 80)

vbpr_success = vbpr_pred[vbpr_pred['recall@1'] == 1]
vbpr_errors = vbpr_pred[vbpr_pred['recall@1'] == 0]

print(f"\n✓ SUCCESSI (Recall@1 = 1) - {len(vbpr_success)} casi")
if len(vbpr_success) > 0:
    print(f"    Score medio: {vbpr_success['top1_score'].mean():.6f}")
    print(f"    Score range: {vbpr_success['top1_score'].min():.6f} - {vbpr_success['top1_score'].max():.6f}")
    print(f"    Std dev: {vbpr_success['top1_score'].std():.6f}")
else:
    print(f"    (Nessun successo)")

print(f"\n✗ ERRORI (Recall@1 = 0) - {len(vbpr_errors)} casi")
if len(vbpr_errors) > 0:
    print(f"    Score medio: {vbpr_errors['top1_score'].mean():.6f}")
    print(f"    Score range: {vbpr_errors['top1_score'].min():.6f} - {vbpr_errors['top1_score'].max():.6f}")
    print(f"    Std dev: {vbpr_errors['top1_score'].std():.6f}")
    
    # Errori con score alto
    if len(vbpr_errors) > 0:
        threshold_75 = vbpr_errors['top1_score'].quantile(0.75)
        high_score_errors = vbpr_errors[vbpr_errors['top1_score'] > threshold_75]
        
        if len(high_score_errors) > 0:
            print(f"\n    ⚠️  ERRORI CON SCORE ALTO (top 25%, score > {threshold_75:.4f}): {len(high_score_errors)} casi")
            print(f"        Score medio di questi errori: {high_score_errors['top1_score'].mean():.6f}")
            print(f"\n        Esempi di errori interessanti (da analizzare con l'agente):")
            for idx, row in high_score_errors.head(5).iterrows():
                print(f"          • User {row['user_id']}: predicted item {row['top1_item_id']}, score {row['top1_score']:.4f}")

# [6] Salva i file per ulteriore analisi
print("\n" + "=" * 80)
print("SALVATAGGIO FILE")
print("=" * 80)

bpr_pred.to_csv(METRICS_DIR / 'bpr_scores_with_recall.csv', index=False)
vbpr_pred.to_csv(METRICS_DIR / 'vbpr_scores_with_recall.csv', index=False)

print(f"✓ subset_work/subset_metrics/bpr_scores_with_recall.csv")
print(f"✓ subset_work/subset_metrics/vbpr_scores_with_recall.csv")

# [7] Salva anche gli errori interessanti per l'agente
print("\n" + "=" * 80)
print("ESTRAZIONE ERRORI INTERESSANTI")
print("=" * 80)

# BPR high-scoring errors
if len(bpr_errors) > 0:
    threshold = bpr_errors['top1_score'].quantile(0.75)
    bpr_high_errors = bpr_errors[bpr_errors['top1_score'] > threshold][['user_id', 'top1_item_id', 'top1_score', 'recall@1']]
    bpr_high_errors.to_csv(METRICS_DIR / 'bpr_high_scoring_errors.csv', index=False)
    print(f"✓ subset_work/subset_metrics/bpr_high_scoring_errors.csv ({len(bpr_high_errors)} righe)")

# VBPR high-scoring errors
if len(vbpr_errors) > 0:
    threshold = vbpr_errors['top1_score'].quantile(0.75)
    vbpr_high_errors = vbpr_errors[vbpr_errors['top1_score'] > threshold][['user_id', 'top1_item_id', 'top1_score', 'recall@1']]
    vbpr_high_errors.to_csv(METRICS_DIR / 'vbpr_high_scoring_errors.csv', index=False)
    print(f"✓ subset_work/subset_metrics/vbpr_high_scoring_errors.csv ({len(vbpr_high_errors)} righe)")

# [8] Crea report markdown
print("\n" + "=" * 80)
print("GENERAZIONE REPORT")
print("=" * 80)

report = f"""# Analisi Score Divisi per Recall@1

## Sommario Esecutivo

| Metrica | BPR | VBPR |
|---------|-----|------|
| **Recall@1** | {bpr_recall1_pct:.1f}% | {vbpr_recall1_pct:.1f}% |
| **Score Medio (Successi)** | {bpr_success['top1_score'].mean():.6f} | {vbpr_success['top1_score'].mean():.6f} |
| **Score Medio (Errori)** | {bpr_errors['top1_score'].mean():.6f} | {vbpr_errors['top1_score'].mean():.6f} |
| **Differenza** | {(bpr_success['top1_score'].mean() - bpr_errors['top1_score'].mean()):.6f} | {(vbpr_success['top1_score'].mean() - vbpr_errors['top1_score'].mean()):.6f} |

## Interpretazione

### 1. Coerenza Logica del Modello

Se **Score Medio (Successi) > Score Medio (Errori)**, il modello è logicamente coerente:
- Dà score **più alti** quando azzecca il top-1
- Dà score **più bassi** quando sbaglia

Questo valida che il ragionamento interno del modello è coerente con la ground truth.

**BPR**: {("✓ COERENTE" if len(bpr_success) > 0 and len(bpr_errors) > 0 and bpr_success['top1_score'].mean() > bpr_errors['top1_score'].mean() else "✗ INCOERENTE" if len(bpr_success) > 0 and len(bpr_errors) > 0 else "N/A")} 
(diff: {(bpr_success['top1_score'].mean() - bpr_errors['top1_score'].mean()):.6f})

**VBPR**: {("✓ COERENTE" if len(vbpr_success) > 0 and len(vbpr_errors) > 0 and vbpr_success['top1_score'].mean() > vbpr_errors['top1_score'].mean() else "✗ INCOERENTE" if len(vbpr_success) > 0 and len(vbpr_errors) > 0 else "N/A")}
(diff: {(vbpr_success['top1_score'].mean() - vbpr_errors['top1_score'].mean()):.6f})

### 2. Casi di Successo (Recall@1 = 1)

Quando il modello azzecca, quali score assegna?

**BPR - Successi**: {len(bpr_success)} casi
"""

if len(bpr_success) > 0:
    report += f"""- Score medio: {bpr_success['top1_score'].mean():.6f}
- Range: {bpr_success['top1_score'].min():.6f} - {bpr_success['top1_score'].max():.6f}
- Std dev: {bpr_success['top1_score'].std():.6f}
"""
else:
    report += "- Nessun successo\n"

report += f"""
**VBPR - Successi**: {len(vbpr_success)} casi
"""

if len(vbpr_success) > 0:
    report += f"""- Score medio: {vbpr_success['top1_score'].mean():.6f}
- Range: {vbpr_success['top1_score'].min():.6f} - {vbpr_success['top1_score'].max():.6f}
- Std dev: {vbpr_success['top1_score'].std():.6f}
"""
else:
    report += "- Nessun successo\n"

report += f"""
### 3. Casi di Errore (Recall@1 = 0)

Quando il modello sbaglia, quali score assegna?

**BPR - Errori**: {len(bpr_errors)} casi
"""

if len(bpr_errors) > 0:
    report += f"""- Score medio: {bpr_errors['top1_score'].mean():.6f}
- Range: {bpr_errors['top1_score'].min():.6f} - {bpr_errors['top1_score'].max():.6f}
- Std dev: {bpr_errors['top1_score'].std():.6f}
"""

report += f"""
**VBPR - Errori**: {len(vbpr_errors)} casi
"""

if len(vbpr_errors) > 0:
    report += f"""- Score medio: {vbpr_errors['top1_score'].mean():.6f}
- Range: {vbpr_errors['top1_score'].min():.6f} - {vbpr_errors['top1_score'].max():.6f}
- Std dev: {vbpr_errors['top1_score'].std():.6f}
"""

report += """
### 4. Casi Interessanti: Errori con Score Alto ⚠️

Questi sono i casi dove il modello dà uno **score alto MA sbaglia** il top-1.
Questi item possono essere **valide alternative** compatibili anche se non aquistati nel training set.

"""

# Aggiungi dettagli errori BPR
if len(bpr_errors) > 0:
    threshold = bpr_errors['top1_score'].quantile(0.75)
    high_errors = bpr_errors[bpr_errors['top1_score'] > threshold]
    if len(high_errors) > 0:
        report += f"""**BPR**: {len(high_errors)} errori con score alto (top 25%, score > {threshold:.4f})
    - Score medio di questi errori: {high_errors['top1_score'].mean():.6f}
    - Score range: {high_errors['top1_score'].min():.6f} - {high_errors['top1_score'].max():.6f}
    - Questi sono candidati interessanti per valutazione con agente
    - **File**: `subset_work/subset_metrics/bpr_high_scoring_errors.csv`

"""

# Aggiungi dettagli errori VBPR
if len(vbpr_errors) > 0:
    threshold = vbpr_errors['top1_score'].quantile(0.75)
    high_errors = vbpr_errors[vbpr_errors['top1_score'] > threshold]
    if len(high_errors) > 0:
        report += f"""**VBPR**: {len(high_errors)} errori con score alto (top 25%, score > {threshold:.4f})
    - Score medio di questi errori: {high_errors['top1_score'].mean():.6f}
    - Score range: {high_errors['top1_score'].min():.6f} - {high_errors['top1_score'].max():.6f}
    - Questi sono candidati interessanti per valutazione con agente
    - **File**: `subset_work/subset_metrics/vbpr_high_scoring_errors.csv`

"""

report += """
## Prossimi Passi

1. **Validazione Logica**: Verificare che i modelli siano coerenti (successi > errori)
2. **Valutazione Agente**: Per gli "errori con score alto", chiedere all'agente:
   - L'item predetto è comunque compatibile/interessante per questo utente?
   - Perché lo score è alto se non è stato aquistato?
3. **Insight**: Se l'agente conferma la qualità di questi "errori", allora il modello 
   sta correttamente identificando alternative valide non presenti nel training set

## File Generati

- `subset_work/subset_metrics/bpr_scores_with_recall.csv` - Predizioni BPR con colonna Recall@1
- `subset_work/subset_metrics/vbpr_scores_with_recall.csv` - Predizioni VBPR con colonna Recall@1
- `subset_work/subset_metrics/bpr_high_scoring_errors.csv` - Errori interessanti di BPR (score alto)
- `subset_work/subset_metrics/vbpr_high_scoring_errors.csv` - Errori interessanti di VBPR (score alto)

"""

with open(METRICS_DIR / 'SCORE_ANALYSIS_BY_RECALL.md', 'w', encoding='utf-8') as f:
    f.write(report)

print(f"✓ subset_work/subset_metrics/SCORE_ANALYSIS_BY_RECALL.md")

print("\n" + "=" * 80)
print("COMPLETATO!")
print("=" * 80)
