# Methodology Visual Explanation

Generated at: 2026-06-13T15:41:56

## Created Figures

1. `x_fibf_methodology_flow.png`
2. `x_fibf_explainable_decision_tree.png`

## Figure 1: Proposed X-FIBF Methodology Flow

This figure summarizes the complete methodological pipeline of the X-FIBF framework. It shows three parallel input branches:

- Static PE feature analysis
- Dynamic API-call sequence modeling
- Safe file-integrity behavioral fingerprinting simulation

The figure explains how static baselines, temporal deep-learning models, attention-based explainability, and FIBF behavioral validation are combined into a unified explainable decision layer.

## Figure 2: Explainable X-FIBF Decision Logic

This figure presents the conceptual decision tree of the proposed framework. The decision process combines:

- MHSA-BiLSTM malware probability
- Attention-based temporal evidence
- FIBF window-level behavioral risk score
- File-system evidence such as burst modification, rename activity, suspicious extensions, and deletion/staging behavior

The final decision is grouped into three interpretable states:

1. Benign / low risk
2. Suspicious / medium risk
3. High risk requiring response policy

## Safety Note

The FIBF component was validated using harmless dummy file operations in controlled host and Ubuntu VM environments. No real ransomware, encryption payload, exploit code, or destructive behavior was executed.

## Paper Usage

Suggested figure captions:

- Fig. 1. Proposed X-FIBF methodology integrating static PE analysis, temporal API-call learning, explainability, and safe file-integrity behavioral fingerprinting.
- Fig. 2. Explainable decision logic of the X-FIBF framework combining model confidence, attention evidence, and FIBF behavioral risk scoring.
