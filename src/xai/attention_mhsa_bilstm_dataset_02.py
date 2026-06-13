from pathlib import Path
import json
import random
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import torch
import torch.nn as nn

from sklearn.metrics import confusion_matrix

warnings.filterwarnings("ignore")

# ------------------------------------------------------------
# Reproducibility
# ------------------------------------------------------------
SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data" / "processed" / "dataset_02_api_sequences"
MODEL_DIR = PROJECT_ROOT / "results" / "models"
TABLE_DIR = PROJECT_ROOT / "results" / "tables"
FIGURE_DIR = PROJECT_ROOT / "results" / "figures"

TABLE_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("FIBF Dataset 02 MHSA-BiLSTM Attention Explainability")
print("=" * 80)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Device: {device}")

# ------------------------------------------------------------
# Load data and metadata
# ------------------------------------------------------------
X_test = np.load(DATA_DIR / "X_test.npy")
y_test = np.load(DATA_DIR / "y_test.npy")

with open(DATA_DIR / "metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

vocab_size = int(metadata["vocab_size"])
sequence_length = int(metadata["sequence_length"])

print(f"Test shape: {X_test.shape}, {y_test.shape}")
print(f"Vocabulary size: {vocab_size}")
print(f"Sequence length: {sequence_length}")

# ------------------------------------------------------------
# Model definition must match training script
# ------------------------------------------------------------
class MHSABiLSTMClassifier(nn.Module):
    def __init__(
        self,
        vocab_size,
        embedding_dim=64,
        hidden_dim=64,
        num_lstm_layers=1,
        num_attention_heads=4,
        dropout=0.30,
        num_classes=2
    ):
        super().__init__()

        self.embedding = nn.Embedding(
            num_embeddings=vocab_size,
            embedding_dim=embedding_dim,
            padding_idx=0
        )

        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            num_layers=num_lstm_layers,
            batch_first=True,
            bidirectional=True
        )

        lstm_output_dim = hidden_dim * 2

        self.multihead_attention = nn.MultiheadAttention(
            embed_dim=lstm_output_dim,
            num_heads=num_attention_heads,
            dropout=dropout,
            batch_first=True
        )

        self.layer_norm = nn.LayerNorm(lstm_output_dim)
        self.dropout = nn.Dropout(dropout)

        classifier_input_dim = lstm_output_dim * 2

        self.classifier = nn.Sequential(
            nn.Linear(classifier_input_dim, 128),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(64, num_classes)
        )

    def forward(self, x, return_attention=False):
        embedded = self.embedding(x)
        lstm_out, _ = self.lstm(embedded)

        # Try to return per-head attention weights.
        try:
            attn_out, attn_weights = self.multihead_attention(
                lstm_out,
                lstm_out,
                lstm_out,
                need_weights=True,
                average_attn_weights=False
            )
        except TypeError:
            # Fallback for older PyTorch versions.
            attn_out, attn_weights = self.multihead_attention(
                lstm_out,
                lstm_out,
                lstm_out,
                need_weights=True
            )

        attn_out = self.layer_norm(attn_out + lstm_out)

        mean_pool = torch.mean(attn_out, dim=1)
        max_pool, _ = torch.max(attn_out, dim=1)

        pooled = torch.cat([mean_pool, max_pool], dim=1)
        pooled = self.dropout(pooled)

        logits = self.classifier(pooled)

        if return_attention:
            return logits, attn_weights

        return logits


# ------------------------------------------------------------
# Load trained model
# ------------------------------------------------------------
checkpoint_path = MODEL_DIR / "dataset_02_mhsa_bilstm_best.pt"

if not checkpoint_path.exists():
    raise FileNotFoundError(f"Model not found: {checkpoint_path}")

checkpoint = torch.load(checkpoint_path, map_location=device)

model = MHSABiLSTMClassifier(
    vocab_size=checkpoint["vocab_size"],
    embedding_dim=checkpoint["embedding_dim"],
    hidden_dim=checkpoint["hidden_dim"],
    num_lstm_layers=checkpoint["num_lstm_layers"],
    num_attention_heads=checkpoint["num_attention_heads"],
    dropout=checkpoint["dropout"],
    num_classes=2
).to(device)

model.load_state_dict(checkpoint["model_state_dict"])
model.eval()

print(f"Loaded model: {checkpoint_path}")
print(f"Best epoch: {checkpoint['best_epoch']}")
print(f"Best validation MCC: {checkpoint['best_val_mcc']:.4f}")

# ------------------------------------------------------------
# Predict all test samples
# ------------------------------------------------------------
print("\nPredicting test samples...")

X_tensor = torch.tensor(X_test, dtype=torch.long).to(device)

all_probs = []
all_preds = []

BATCH_SIZE = 512

with torch.no_grad():
    for start in range(0, len(X_test), BATCH_SIZE):
        end = start + BATCH_SIZE
        batch = X_tensor[start:end]

        logits = model(batch)
        probs = torch.softmax(logits, dim=1)[:, 1]
        preds = torch.argmax(logits, dim=1)

        all_probs.extend(probs.cpu().numpy())
        all_preds.extend(preds.cpu().numpy())

all_probs = np.array(all_probs)
all_preds = np.array(all_preds)

tn, fp, fn, tp = confusion_matrix(y_test, all_preds).ravel()

print("\nConfusion Matrix:")
print(f"TN benign correct: {tn}")
print(f"FP benign as malware: {fp}")
print(f"FN malware as benign: {fn}")
print(f"TP malware correct: {tp}")

# ------------------------------------------------------------
# Select representative samples
# ------------------------------------------------------------
samples = []

# Correct malware with highest malware probability
correct_malware_indices = np.where((y_test == 1) & (all_preds == 1))[0]
if len(correct_malware_indices) > 0:
    idx = correct_malware_indices[np.argmax(all_probs[correct_malware_indices])]
    samples.append(("correct_malware_high_confidence", idx))

# Correct benign with lowest malware probability
correct_benign_indices = np.where((y_test == 0) & (all_preds == 0))[0]
if len(correct_benign_indices) > 0:
    idx = correct_benign_indices[np.argmin(all_probs[correct_benign_indices])]
    samples.append(("correct_benign_high_confidence", idx))

# False positive, benign predicted as malware
false_positive_indices = np.where((y_test == 0) & (all_preds == 1))[0]
if len(false_positive_indices) > 0:
    idx = false_positive_indices[np.argmax(all_probs[false_positive_indices])]
    samples.append(("false_positive_benign_as_malware", idx))

# False negative, malware predicted as benign
false_negative_indices = np.where((y_test == 1) & (all_preds == 0))[0]
if len(false_negative_indices) > 0:
    idx = false_negative_indices[np.argmin(all_probs[false_negative_indices])]
    samples.append(("false_negative_malware_as_benign", idx))

print("\nSelected samples:")
for sample_name, idx in samples:
    print(
        f"{sample_name}: index={idx}, "
        f"true={y_test[idx]}, pred={all_preds[idx]}, "
        f"malware_prob={all_probs[idx]:.4f}"
    )

# ------------------------------------------------------------
# Function to extract and save attention
# ------------------------------------------------------------
all_attention_rows = []

for sample_name, idx in samples:
    sequence = X_test[idx]
    true_label = int(y_test[idx])
    pred_label = int(all_preds[idx])
    malware_probability = float(all_probs[idx])

    x_single = torch.tensor(sequence, dtype=torch.long).unsqueeze(0).to(device)

    with torch.no_grad():
        logits, attn_weights = model(x_single, return_attention=True)

    # Expected shape with average_attn_weights=False:
    # [batch, heads, target_len, source_len]
    # Fallback shape:
    # [batch, target_len, source_len]
    attn_np = attn_weights.detach().cpu().numpy()

    if attn_np.ndim == 4:
        # Remove batch dimension, average heads
        attn_matrix = attn_np[0].mean(axis=0)
    elif attn_np.ndim == 3:
        attn_matrix = attn_np[0]
    else:
        raise ValueError(f"Unexpected attention shape: {attn_np.shape}")

    # Importance of each source position:
    # average attention received across all query positions
    position_importance = attn_matrix.mean(axis=0)

    # Normalize for easier interpretation
    if position_importance.max() > 0:
        normalized_importance = position_importance / position_importance.max()
    else:
        normalized_importance = position_importance

    attention_df = pd.DataFrame({
        "sample_name": sample_name,
        "test_index": idx,
        "position": list(range(sequence_length)),
        "api_token_id": sequence,
        "attention_importance": position_importance,
        "normalized_attention_importance": normalized_importance,
        "true_label": true_label,
        "predicted_label": pred_label,
        "malware_probability": malware_probability
    })

    all_attention_rows.append(attention_df)

    csv_path = TABLE_DIR / f"dataset_02_attention_{sample_name}.csv"
    attention_df.to_csv(csv_path, index=False)

    # Top 10 positions
    top_positions = attention_df.sort_values(
        "attention_importance",
        ascending=False
    ).head(10)

    print(f"\nTop attention positions for {sample_name}:")
    print(top_positions[[
        "position",
        "api_token_id",
        "attention_importance",
        "normalized_attention_importance"
    ]].round(6).to_string(index=False))

    # --------------------------------------------------------
    # Plot 1: attention importance line plot
    # --------------------------------------------------------
    plt.figure(figsize=(12, 5))
    plt.plot(attention_df["position"], attention_df["normalized_attention_importance"], marker="o", markersize=3)
    plt.xlabel("API-call position in sequence")
    plt.ylabel("Normalized attention importance")
    plt.title(
        f"Attention Importance - {sample_name}\n"
        f"True={true_label}, Pred={pred_label}, Malware Prob={malware_probability:.4f}"
    )
    plt.tight_layout()

    line_path = FIGURE_DIR / f"dataset_02_attention_line_{sample_name}.png"
    plt.savefig(line_path, dpi=300)
    plt.close()

    # --------------------------------------------------------
    # Plot 2: attention matrix heatmap
    # --------------------------------------------------------
    plt.figure(figsize=(8, 7))
    plt.imshow(attn_matrix, aspect="auto")
    plt.xlabel("Source API-call position")
    plt.ylabel("Query API-call position")
    plt.title(f"Attention Matrix - {sample_name}")
    plt.colorbar(label="Attention weight")
    plt.tight_layout()

    heatmap_path = FIGURE_DIR / f"dataset_02_attention_heatmap_{sample_name}.png"
    plt.savefig(heatmap_path, dpi=300)
    plt.close()

    print(f"Saved CSV: {csv_path}")
    print(f"Saved line plot: {line_path}")
    print(f"Saved heatmap: {heatmap_path}")

# ------------------------------------------------------------
# Save combined attention table
# ------------------------------------------------------------
if all_attention_rows:
    combined_df = pd.concat(all_attention_rows, ignore_index=True)
    combined_path = TABLE_DIR / "dataset_02_attention_combined_samples.csv"
    combined_df.to_csv(combined_path, index=False)
    print(f"\nSaved combined attention table: {combined_path}")

print("\nAttention explainability completed successfully.")