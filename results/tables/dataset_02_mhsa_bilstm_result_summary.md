\# Dataset 02 MHSA-BiLSTM Result Summary



\## Purpose



This experiment evaluates a Multi-Head Self-Attention Bidirectional LSTM model on Dataset 02, an API-call sequence dataset. The purpose was to test whether attention-enhanced temporal modeling can improve malware detection from ordered API-call sequences.



\## Dataset



\* Dataset: API-call sequence dataset

\* Total samples after duplicate removal: 43,872

\* Sequence length: 100 API-call tokens

\* Vocabulary size: 307

\* Label column: malware



\## Label Mapping



\* malware = 1 means malware

\* malware = 0 means benign



\## Model Architecture



The MHSA-BiLSTM model uses the following architecture:



1\. API-call token input

2\. Embedding layer

3\. Bidirectional LSTM layer

4\. Multi-Head Self-Attention layer

5\. Residual connection and layer normalization

6\. Mean pooling and max pooling

7\. Fully connected classifier

8\. Softmax output for benign/malware classification



\## Training Setup



\* Batch size: 256

\* Epochs: 8

\* Optimizer: Adam

\* Loss function: Weighted Cross-Entropy Loss

\* Attention heads: 4

\* Best model selection criterion: Validation MCC

\* Best epoch: 8

\* Device: CPU

\* Total training time: 759.79 seconds



\## Test Results



| Metric                          |     Value |

| ------------------------------- | --------: |

| Accuracy                        |    0.9809 |

| Balanced Accuracy               |    0.9511 |

| Malware Precision               |    0.9979 |

| Malware Recall                  |    0.9824 |

| Malware F1-score                |    0.9901 |

| Benign Precision                |    0.5687 |

| Benign Recall / Specificity     |    0.9198 |

| Benign F1-score                 |    0.7028 |

| ROC-AUC                         |    0.9892 |

| False Positive Rate             |    0.0802 |

| False Negative Rate             |    0.0176 |

| MCC                             |    0.7150 |

| Correct Benign Predictions      |       149 |

| Benign Misclassified as Malware |        13 |

| Malware Misclassified as Benign |       113 |

| Correct Malware Predictions     |      6306 |

| Latency per Sample              | 1.0092 ms |



\## Comparison With Previous Models



| Model         | Balanced Accuracy | Malware Recall | Benign Recall / Specificity |    FPR |    FNR |    MCC |

| ------------- | ----------------: | -------------: | --------------------------: | -----: | -----: | -----: |

| Tuned XGBoost |            0.8748 |         0.9903 |                      0.7593 | 0.2407 | 0.0097 | 0.7027 |

| BiLSTM        |            0.8999 |         0.9726 |                      0.8272 | 0.1728 | 0.0274 | 0.5849 |

| MHSA-BiLSTM   |            0.9511 |         0.9824 |                      0.9198 | 0.0802 | 0.0176 | 0.7150 |



\## Interpretation



The MHSA-BiLSTM model achieved the best balanced accuracy and the lowest false positive rate among the evaluated temporal and classical baselines. Compared with the standard BiLSTM, the attention-enhanced model improved benign recall from 0.8272 to 0.9198 and reduced false positive rate from 0.1728 to 0.0802.



This result suggests that multi-head self-attention helps the model focus on more informative API-call positions within the sequence. As a result, the model can better distinguish benign API-call behavior from malicious API-call behavior.



\## Research Significance



This result strongly supports the proposed FIBF temporal detection layer. The experiment shows that attention-enhanced sequence modeling can improve detection quality on API-call behavior data, especially under severe class imbalance.



The result also supports the use of MHSA-LSTM as a stronger temporal model than a plain BiLSTM baseline.



\## Practical Meaning



The MHSA-BiLSTM model reduced benign false alarms while maintaining high malware recall. This is important for real-world ransomware or malware defense because excessive false positives can make a security system impractical.



The model achieved:



\* high malware recall,

\* high benign specificity,

\* low false positive rate,

\* high ROC-AUC,

\* strong balanced accuracy.



\## Limitation



The dataset contains general malware API-call sequences, not ransomware-specific pre-encryption behavior. Therefore, this result should be described as a behavioral malware sequence baseline and as supporting evidence for the FIBF temporal detection module.



Additionally, the MHSA-BiLSTM model has higher prediction latency than classical ML baselines. However, the latency per sample is still around 1 ms, which remains practical for many detection settings.



\## Next Step



The next step is to create a combined comparison table across all Dataset 02 models:



1\. Logistic Regression

2\. Random Forest

3\. XGBoost

4\. LightGBM

5\. Tuned XGBoost

6\. Tuned LightGBM

7\. BiLSTM

8\. MHSA-BiLSTM



This comparison table will be used directly in the Results section of the paper.



