#!/usr/bin/env python
"""
Script per addestrare i modelli e salvarli correttamente
Usa run_model.py come base e aggiunge il salvataggio
"""

import os
import sys
import torch
from pathlib import Path

# Setup path
ROOT_DIR = Path(__file__).resolve().parents[2]
MMREC_SRC = ROOT_DIR / 'src'
os.chdir(MMREC_SRC)
sys.path.insert(0, str(MMREC_SRC))

from utils.quick_start import quick_start

def train_and_save(model_name, dataset_name):
    """
    Addestra un modello usando quick_start e salva i weights
    """
    print("\n" + "="*80)
    print(f"ADDESTRAMENTO {model_name} su {dataset_name}")
    print("="*80)
    
    config_dict = {
        'gpu_id': 0,
    }
    
    # Train using quick_start
    # This function trains the model but doesn't return the model object directly
    quick_start(model=model_name, dataset=dataset_name, config_dict=config_dict, save_model=True)
    
    # Create saved directory
    os.makedirs('../saved', exist_ok=True)
    
    print(f"\n✓ {model_name} completato!")

if __name__ == '__main__':
    print("\n" + "="*80)
    print("ADDESTRAMENTO E SALVATAGGIO MODELLI")
    print("="*80)
    
    # Train BPR
    train_and_save('BPR', 'sports_subset')
    
    print("\n" + "-"*80 + "\n")
    
    # Train VBPR
    train_and_save('VBPR', 'sports_subset')
    
    print("\n" + "="*80)
    print("ADDESTRAMENTO COMPLETATO")
    print("="*80 + "\n")
