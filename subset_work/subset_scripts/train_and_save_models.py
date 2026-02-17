"""
Script per riaddestrare BPR e VBPR con salvataggio corretto dei model files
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

from utils.configurator import Config
from utils.dataset import RecDataset
from utils.dataloader import TrainDataLoader, EvalDataLoader
from utils.logger import init_logger
from utils.utils import init_seed, get_model, get_trainer
from logging import getLogger

def train_and_save_model(model_name, dataset_name, config_dict=None):
    """
    Addestra un modello e lo salva correttamente
    """
    if config_dict is None:
        config_dict = {'gpu_id': 0}
    
    print("\n" + "="*80)
    print(f"ADDESTRAMENTO {model_name} su {dataset_name}")
    print("="*80)
    
    # Setup config
    config = Config(model_name, dataset_name, config_dict)
    init_logger(config)
    logger = getLogger()
    
    # Load dataset
    dataset = RecDataset(config)
    train_dataset, valid_dataset, test_dataset = dataset.split()
    
    # Setup dataloaders
    train_data = TrainDataLoader(config, train_dataset, batch_size=config['train_batch_size'], shuffle=True)
    valid_data = EvalDataLoader(config, valid_dataset, additional_dataset=train_dataset, batch_size=config['eval_batch_size'])
    test_data = EvalDataLoader(config, test_dataset, additional_dataset=train_dataset, batch_size=config['eval_batch_size'])
    
    # Initialize model
    init_seed(config['seed'])
    model = get_model(config['model'])(config, train_data).to(config['device'])
    logger.info(model)
    
    # Initialize trainer
    trainer = get_trainer()(config, model)
    
    # Train model
    best_valid_score, best_valid_result, best_test_result = trainer.fit(
        train_data, 
        valid_data=valid_data, 
        test_data=test_data, 
        saved=False,  # We'll save manually
        verbose=True
    )
    
    # Create saved directory if not exists
    os.makedirs('saved', exist_ok=True)
    
    # Save model
    model_filename = f"saved/{model_name}_{dataset_name}_model.pth"
    torch.save(model.state_dict(), model_filename)
    print(f"\n✓ Modello salvato: {model_filename}")
    
    # Save config
    config_filename = f"saved/{model_name}_{dataset_name}_config.pth"
    torch.save(config, config_filename)
    print(f"✓ Config salvata: {config_filename}")
    
    # Save results
    results = {
        'valid_score': best_valid_score,
        'valid_result': best_valid_result,
        'test_result': best_test_result
    }
    results_filename = f"saved/{model_name}_{dataset_name}_results.pth"
    torch.save(results, results_filename)
    print(f"✓ Risultati salvati: {results_filename}")
    
    return model, config, results

if __name__ == '__main__':
    print("\n" + "="*80)
    print("SALVATAGGIO MODELLI BPR E VBPR CON WEIGHTS")
    print("="*80)
    
    config_dict = {
        'gpu_id': 0,
    }
    
    # Train and save BPR
    bpr_model, bpr_config, bpr_results = train_and_save_model('BPR', 'sports_subset', config_dict)
    
    print("\n" + "-"*80)
    
    # Train and save VBPR
    vbpr_model, vbpr_config, vbpr_results = train_and_save_model('VBPR', 'sports_subset', config_dict)
    
    print("\n" + "="*80)
    print("COMPLETATO - MODELLI SALVATI")
    print("="*80)
