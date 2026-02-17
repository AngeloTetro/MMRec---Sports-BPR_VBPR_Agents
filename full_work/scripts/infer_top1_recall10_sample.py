"""
Infer top-1 items for users on the full Sports dataset, and attach Recall@10.
Creates four CSVs per model:
- {model}_best_50.csv (Recall@10=1, highest top1 score)
- {model}_worst_50.csv (Recall@10=0, lowest top1 score)
Also writes full per-user table to {model}_top1_with_recall10.csv
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Dict, Any

import torch
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
MMREC_SRC = ROOT_DIR / "src"
FULL_WORK_DIR = ROOT_DIR / "full_work"
METRICS_DIR = FULL_WORK_DIR / "metrics"
MODELS_DIR = FULL_WORK_DIR / "models"

os.makedirs(METRICS_DIR, exist_ok=True)

os.chdir(MMREC_SRC)
sys.path.insert(0, str(MMREC_SRC))

from utils.configurator import Config
from utils.dataset import RecDataset
from utils.dataloader import TrainDataLoader, EvalDataLoader
from utils.utils import init_seed, get_model


def _load_mapping(csv_path: Path, internal_col: str, original_col: str) -> Dict[int, Any]:
    if not csv_path.exists():
        return {}
    df = pd.read_csv(csv_path)
    if internal_col not in df.columns or original_col not in df.columns:
        return {}
    return dict(zip(df[internal_col].astype(int), df[original_col]))


def _compute_user_table(model, test_data: EvalDataLoader) -> pd.DataFrame:
    model.eval()

    # Build eval items dict for Recall@10
    eval_users = test_data.get_eval_users().cpu().numpy().tolist()
    eval_items = test_data.get_eval_items()
    user_to_eval_items = {int(u): set(map(int, items)) for u, items in zip(eval_users, eval_items)}

    rows = []
    with torch.no_grad():
        for batched_data in test_data:
            scores = model.full_sort_predict(batched_data)
            masked_items = batched_data[1]
            scores[masked_items[0], masked_items[1]] = -1e10

            topk_scores, topk_indices = torch.topk(scores, 10, dim=-1)

            batch_users = batched_data[0].cpu().numpy().tolist()
            top1_items = topk_indices[:, 0].cpu().numpy().tolist()
            top1_scores = topk_scores[:, 0].cpu().numpy().tolist()
            top10_items = topk_indices.cpu().numpy().tolist()

            for u, top1_item, top1_score, top10 in zip(batch_users, top1_items, top1_scores, top10_items):
                recall10 = 1 if any(item in user_to_eval_items.get(int(u), set()) for item in top10) else 0
                rows.append({
                    "internal_user_id": int(u),
                    "internal_item_id": int(top1_item),
                    "top1_score": float(top1_score),
                    "recall@10": recall10,
                })

    return pd.DataFrame(rows)


def run_for_model(model_name: str, dataset_name: str, checkpoint_name: str | None = None) -> None:
    config_dict = {
        "gpu_id": 0,
        "metrics": ["Recall", "NDCG"],
        "topk": [1, 10, 20, 50],
    }

    config = Config(model_name, dataset_name, config_dict)
    dataset = RecDataset(config)
    train_dataset, valid_dataset, test_dataset = dataset.split()

    train_data = TrainDataLoader(config, train_dataset, batch_size=config["train_batch_size"], shuffle=False)
    test_data = EvalDataLoader(config, test_dataset, additional_dataset=train_dataset, batch_size=config["eval_batch_size"])

    seed_value = config["seed"]
    if isinstance(seed_value, (list, tuple)) and seed_value:
        seed_value = seed_value[0]
    init_seed(seed_value)
    model = get_model(config["model"])(config, train_data).to(config["device"])

    if checkpoint_name is None:
        checkpoint_name = f"{model_name}_{dataset_name}_best_model.pth"
    checkpoint_path = (MMREC_SRC / config["checkpoint_dir"] / checkpoint_name)
    if not checkpoint_path.exists():
        raise FileNotFoundError(f"Checkpoint not found: {checkpoint_path}")
    model.load_state_dict(torch.load(checkpoint_path, map_location=config["device"]))

    df = _compute_user_table(model, test_data)

    # Load optional mappings to original IDs
    u_map = _load_mapping(ROOT_DIR / "data" / dataset_name / "u_id_mapping.csv", "user_id:token", "original_id")
    i_map = _load_mapping(ROOT_DIR / "data" / dataset_name / "i_id_mapping.csv", "item_id:token", "original_id")
    if u_map:
        df.insert(0, "user_id", df["internal_user_id"].map(u_map))
    if i_map:
        df.insert(2, "top1_item_id", df["internal_item_id"].map(i_map))

    full_path = METRICS_DIR / f"{model_name.lower()}_top1_with_recall10.csv"
    df.to_csv(full_path, index=False)
    print(f"✓ Saved: {full_path}")

    # Best (Recall@10 = 1) with highest top1 score
    best_df = df[df["recall@10"] == 1].sort_values("top1_score", ascending=False).head(50)
    best_path = METRICS_DIR / f"{model_name.lower()}_best_50.csv"
    best_df.to_csv(best_path, index=False)
    print(f"✓ Saved: {best_path} ({len(best_df)} rows)")

    # Worst (Recall@10 = 0) with lowest top1 score
    worst_df = df[df["recall@10"] == 0].sort_values("top1_score", ascending=True).head(50)
    worst_path = METRICS_DIR / f"{model_name.lower()}_worst_50.csv"
    worst_df.to_csv(worst_path, index=False)
    print(f"✓ Saved: {worst_path} ({len(worst_df)} rows)")


if __name__ == "__main__":
    run_for_model("BPR", "sports", checkpoint_name="BPR_sports_best_reg0p1.pth")
    run_for_model("VBPR", "sports", checkpoint_name="VBPR_sports_best_reg2p0.pth")
