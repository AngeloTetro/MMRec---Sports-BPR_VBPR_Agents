#!/usr/bin/env python
"""Wrapper script per eseguire MMRec da qualsiasi directory"""

import os
import sys
import subprocess
from pathlib import Path

# Cambia directory nella cartella src (risolto dalla root del repo)
ROOT_DIR = Path(__file__).resolve().parents[2]
MMREC_SRC = ROOT_DIR / 'src'
os.chdir(MMREC_SRC)

# Esegui main.py con gli argomenti passati
sys.path.insert(0, str(MMREC_SRC))

# Importa e esegui
from utils.quick_start import quick_start

config_dict = {
    'gpu_id': 0,
}

# Estrai model e dataset dagli argomenti
model = 'BPR'
dataset = 'sports_subset'

for i, arg in enumerate(sys.argv[1:]):
    if arg == '-m' or arg == '--model':
        model = sys.argv[i + 2]
    elif arg == '-d' or arg == '--dataset':
        dataset = sys.argv[i + 2]

print(f"Model: {model}, Dataset: {dataset}")

quick_start(model=model, dataset=dataset, config_dict=config_dict, save_model=True)
