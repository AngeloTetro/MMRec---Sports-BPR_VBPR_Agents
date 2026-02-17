"""
Train best single-run models for BPR and VBPR (sports) with fixed reg_weight
and save checkpoints with reg_weight in filename.
"""

from __future__ import annotations

import os
import sys
import shutil
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
SRC_DIR = ROOT_DIR / "src"
SAVED_DIR = SRC_DIR / "saved"
FULL_MODELS_DIR = ROOT_DIR / "full_work" / "models"

os.chdir(SRC_DIR)
sys.path.insert(0, str(SRC_DIR))

from utils.quick_start import quick_start


def _save_with_reg_name(model: str, dataset: str, reg_weight: float) -> None:
    src = SAVED_DIR / f"{model}_{dataset}_best_model.pth"
    reg_tag = str(reg_weight).replace(".", "p")
    dst_name = f"{model}_{dataset}_best_reg{reg_tag}.pth"
    dst_src = SAVED_DIR / dst_name
    dst_full = FULL_MODELS_DIR / dst_name
    if src.exists():
        shutil.copy2(src, dst_src)
        shutil.copy2(src, dst_full)


def train_best(model: str, dataset: str, reg_weight: float) -> None:
    config_dict = {
        "gpu_id": 0,
        "seed": [999],
        "hyper_parameters": [],  # only seed will be used
        "reg_weight": reg_weight,
    }
    quick_start(model=model, dataset=dataset, config_dict=config_dict, save_model=True)
    _save_with_reg_name(model, dataset, reg_weight)


if __name__ == "__main__":
    train_best("BPR", "sports", 0.1)
    train_best("VBPR", "sports", 2.0)
