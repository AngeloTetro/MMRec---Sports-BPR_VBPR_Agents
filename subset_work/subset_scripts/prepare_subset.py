"""
Script per preparare un subset del dataset Amazon Sports and Outdoors
- Seleziona 50-100 utenti con almeno 5-10 interazioni
- Salva il subset in una nuova cartella
"""

import pandas as pd
import numpy as np
import os
import shutil
from pathlib import Path

# Paths (sempre relativi alla root del repo)
ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT_DIR / 'data' / 'sports'
SUBSET_PATH = ROOT_DIR / 'data' / 'sports_subset'

# Crea la cartella per il subset se non esiste
os.makedirs(SUBSET_PATH, exist_ok=True)

print("=" * 60)
print("PREPARAZIONE DATASET SUBSET")
print("=" * 60)

# 1. Carica il file delle interazioni
print("\n[1] Caricamento dataset sports.inter...")
df = pd.read_csv(DATA_PATH / 'sports.inter', sep='\t')
print(f"    Shape originale: {df.shape}")
print(f"    Colonne: {df.columns.tolist()}")
print(f"    Primi dati:\n{df.head()}")

# 2. Conta interazioni per utente
print("\n[2] Analisi interazioni per utente...")
user_counts = df['userID'].value_counts()
print(f"    Numero totale utenti: {len(user_counts)}")
print(f"    Media interazioni per utente: {user_counts.mean():.2f}")
print(f"    Min/Max interazioni: {user_counts.min()} / {user_counts.max()}")
print(f"    Distribuzione:\n{user_counts.describe()}")

# 3. Filtra utenti con almeno 5-10 interazioni
min_interactions = 5
users_filtered = user_counts[user_counts >= min_interactions].index.tolist()
print(f"\n[3] Filtraggio utenti con almeno {min_interactions} interazioni...")
print(f"    Utenti che soddisfano il criterio: {len(users_filtered)}")

# 4. Seleziona 50-100 utenti
# Se abbiamo più di 100, prendiamo i top 100 (più attivi)
# Se ne abbiamo meno, prendiamo tutti
if len(users_filtered) > 100:
    users_subset = user_counts[user_counts >= min_interactions].nlargest(100).index.tolist()
    print(f"\n[4] Selezione top 100 utenti (più attivi)...")
else:
    users_subset = users_filtered[:min(len(users_filtered), 100)]
    print(f"\n[4] Utilizzo di {len(users_subset)} utenti disponibili...")

print(f"    Utenti selezionati: {len(users_subset)}")
print(f"    Min/Max interazioni negli utenti selezionati: {user_counts[users_subset].min()} / {user_counts[users_subset].max()}")

# 5. Filtra il dataframe
df_subset = df[df['userID'].isin(users_subset)].copy()
print(f"\n[5] Filtraggio dati...")
print(f"    Shape subset: {df_subset.shape}")
print(f"    Numero utenti: {df_subset['userID'].nunique()}")
print(f"    Numero item: {df_subset['itemID'].nunique()}")

# 6. Ricrea i mapping per user e item
print(f"\n[6] Creazione mapping ID...")
user_mapping = {old_id: new_id for new_id, old_id in enumerate(sorted(df_subset['userID'].unique()))}
item_mapping = {old_id: new_id for new_id, old_id in enumerate(sorted(df_subset['itemID'].unique()))}

# Applica i mapping
df_subset['userID'] = df_subset['userID'].map(user_mapping)
df_subset['itemID'] = df_subset['itemID'].map(item_mapping)

print(f"    Utenti mappati: {len(user_mapping)}")
print(f"    Item mappati: {len(item_mapping)}")

# Salva il file delle interazioni
output_inter_file = SUBSET_PATH / 'sports_subset.inter'
df_subset.to_csv(output_inter_file, sep='\t', index=False)
print(f"    Salvato: {output_inter_file}")

# 7. Carica e filtra le feature visive
print(f"\n[7] Filtraggio feature visive...")
image_feat = np.load(DATA_PATH / 'image_feat.npy')
print(f"    Shape immagini originale: {image_feat.shape}")

# Carica i mapping originali per trovare gli item originali
orig_item_ids = df_subset['itemID'].values  # questi sono già i nuovi ID
# Ricrea i mapping inversi per recuperare gli ID originali
user_reverse_mapping = {v: k for k, v in user_mapping.items()}
item_reverse_mapping = {v: k for k, v in item_mapping.items()}

# Ottieni i vecchi ID degli item selezionati
df_with_old_ids = df[df['userID'].isin(users_subset)].copy()
old_item_ids = sorted(df_with_old_ids['itemID'].unique())

# Filtra le immagini
image_feat_subset = image_feat[old_item_ids]
print(f"    Shape immagini subset: {image_feat_subset.shape}")
np.save(SUBSET_PATH / 'image_feat.npy', image_feat_subset)

# 8. Carica e filtra le feature testuali
print(f"\n[8] Filtraggio feature testuali...")
text_feat = np.load(DATA_PATH / 'text_feat.npy')
print(f"    Shape testo originale: {text_feat.shape}")
text_feat_subset = text_feat[old_item_ids]
print(f"    Shape testo subset: {text_feat_subset.shape}")
np.save(SUBSET_PATH / 'text_feat.npy', text_feat_subset)

# 9. Crea i mapping CSV
print(f"\n[9] Creazione mapping CSV...")

# User mapping
u_mapping_df = pd.DataFrame({
    'user_id:token': list(user_mapping.values()),
    'original_id': list(user_mapping.keys())
})
u_mapping_df.to_csv(SUBSET_PATH / 'u_id_mapping.csv', index=False)

# Item mapping
i_mapping_df = pd.DataFrame({
    'item_id:token': list(range(len(item_mapping))),
    'original_id': old_item_ids
})
i_mapping_df.to_csv(SUBSET_PATH / 'i_id_mapping.csv', index=False)

print(f"    User mapping: {SUBSET_PATH / 'u_id_mapping.csv'}")
print(f"    Item mapping: {SUBSET_PATH / 'i_id_mapping.csv'}")

# 10. Statistiche finali
print(f"\n[10] STATISTICHE FINALI SUBSET")
print(f"    Utenti: {df_subset['userID'].nunique()}")
print(f"    Item: {df_subset['itemID'].nunique()}")
print(f"    Interazioni totali: {len(df_subset)}")
print(f"    Sparsità: {(1 - len(df_subset) / (df_subset['userID'].nunique() * df_subset['itemID'].nunique())) * 100:.2f}%")
print(f"    Interazioni per utente (media): {len(df_subset) / df_subset['userID'].nunique():.2f}")

print("\n" + "=" * 60)
print("✓ Subset preparato con successo!")
print("=" * 60)
print(f"\nFile creati in: {SUBSET_PATH}/")
print(f"  - sports_subset.inter")
print(f"  - image_feat.npy")
print(f"  - text_feat.npy")
print(f"  - u_id_mapping.csv")
print(f"  - i_id_mapping.csv")
