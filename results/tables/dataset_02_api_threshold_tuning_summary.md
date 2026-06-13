\# Dataset 02 API Sequence Threshold Tuning Summary



\## Purpose



This experiment was conducted to tune the malware classification threshold for API-call sequence-based malware detection. The dataset is highly imbalanced, with 42,797 malware samples and only 1,075 benign samples after duplicate removal. Therefore, using the default probability threshold of 0.50 may not provide the best trade-off between malware detection and benign false positives.



\## Dataset



\* Dataset: API-call sequence dataset

\* Sequence length: 100 API-call tokens

\* Total samples after duplicate removal: 43,872

\* Malware samples: 42,797

\* Benign samples: 1,075

\* Test malware samples: 6,419

\* Test benign samples: 162



\## Threshold Tuning Method



Two strong baseline models were selected for threshold tuning:



1\. XGBoost

2\. LightGBM



Different probability thresholds from 0.10 to 0.90 were evaluated. The threshold selection rule was:



1\. Keep malware recall greater than or equal to 0.99.

2\. Minimize false positive rate.

3\. Maximize MCC.

4\. Maximize balanced accuracy.



\## Selected Thresholds



| Model    | Selected Threshold |

| -------- | -----------------: |

| XGBoost  |               0.65 |

| LightGBM |               0.60 |



\## Test Results at Selected Thresholds



| Model    | Threshold | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall / Specificity |    FPR |    FNR |    MCC |

| -------- | --------: | -------: | ----------------: | -------------: | --------------------------: | -----: | -----: | -----: |

| XGBoost  |      0.65 |   0.9847 |            0.8748 |         0.9903 |                      0.7593 | 0.2407 | 0.0097 | 0.7027 |

| LightGBM |      0.60 |   0.9877 |            0.8433 |         0.9952 |                      0.6914 | 0.3086 | 0.0048 | 0.7296 |



\## Interpretation



Threshold tuning improved the practical behavior of the XGBoost model. Compared with the default 0.50 threshold, the tuned XGBoost threshold of 0.65 reduced the benign false positive rate and improved benign recall while keeping malware recall above 99%.



This is important because ransomware and malware detection systems must not only detect malicious behavior but also avoid excessive false alarms. A high false positive rate can reduce the usability of a real-world security system.



\## Best Threshold-Tuned Model



The best practical threshold-tuned model is XGBoost with threshold 0.65.



Reasons:



\* Malware recall remains high at 0.9903.

\* Benign recall improves to 0.7593.

\* False positive rate decreases to 0.2407.

\* Balanced accuracy improves to 0.8748.



Although LightGBM achieved slightly higher overall accuracy, XGBoost provided a better balance between malware detection and false positive reduction.



\## Research Significance



This experiment shows that threshold tuning is important for imbalanced malware detection datasets. It also supports the FIBF design idea that response decisions should not be based only on raw model output. Instead, the decision layer should consider risk score, confidence, uncertainty, and operational cost.



In FIBF, this idea can be extended into a cost-sensitive DQN response layer where different risk levels trigger different actions:



\* allow,

\* alert,

\* isolate,

\* kill or quarantine.



\## Limitation



Threshold tuning improves the ML baseline, but it does not fully solve the dataset imbalance problem. The benign class remains very small, and false positives are still significant. More benign samples and realistic benign workload diversity are needed for stronger real-world evaluation.



\## Next Step



The next step is to train a sequence-based LSTM model using the API-call token sequences. Unlike classical ML models, LSTM can learn temporal patterns directly from the API-call order.



