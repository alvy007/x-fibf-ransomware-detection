\# Dataset 01 Baseline Result Summary



\## Dataset



Dataset 01 is a static Windows PE feature dataset collected from Kaggle. It contains 62,485 samples and 18 columns. After removing identifier columns and the original label column, 14 numerical PE features were used for training.



\## Label Mapping



Original column:

\- Benign = 1 means benign

\- Benign = 0 means ransomware/malicious



Converted target:

\- target = 0 means benign

\- target = 1 means ransomware/malicious



\## Class Distribution



\- Ransomware/Malicious: 35,367

\- Benign: 27,118



\## Data Split



\- Training: 70%

\- Validation: 15%

\- Test: 15%



The split was stratified to preserve the class ratio.



\## Models Evaluated



1\. Logistic Regression

2\. Random Forest

3\. XGBoost

4\. LightGBM



\## Best Test Results



Random Forest achieved the highest test F1-score.



| Model | Accuracy | Precision | Recall | F1-score | ROC-AUC | FPR | FNR | Latency/sample |

|---|---:|---:|---:|---:|---:|---:|---:|---:|

| Logistic Regression | 0.8954 | 0.9200 | 0.8929 | 0.9063 | 0.9402 | 0.1013 | 0.1071 | 0.0004 ms |

| Random Forest | 0.9971 | 0.9964 | 0.9985 | 0.9975 | 0.9995 | 0.0047 | 0.0015 | 0.0125 ms |

| XGBoost | 0.9966 | 0.9966 | 0.9974 | 0.9970 | 0.9997 | 0.0044 | 0.0026 | 0.0026 ms |

| LightGBM | 0.9970 | 0.9968 | 0.9979 | 0.9974 | 0.9996 | 0.0042 | 0.0021 | 0.0056 ms |



\## Interpretation



The results show that tree-based ensemble models perform very strongly on static PE features. Random Forest achieved the best F1-score, while LightGBM and XGBoost also achieved nearly identical performance with lower prediction latency.



Logistic Regression performed significantly worse, indicating that the dataset contains nonlinear feature relationships that are better captured by tree-based models.



\## Research Use



This experiment will be used as a baseline static-feature ransomware classification result. It is not the final FIBF contribution because FIBF focuses on behavioral fingerprinting, temporal staging detection, exfiltration awareness, reinforcement learning response, and explainability.



\## Limitation



This dataset contains static PE features, not live behavioral logs. Therefore, it cannot directly evaluate pre-encryption detection, time-to-detection, or exfiltration blocking. Those metrics require dynamic behavioral or sequence-based datasets in the next phase.

