\# Dataset 02 API Sequence Baseline Result Summary



\## Dataset



Dataset 02 is an API-call sequence dataset generated from dynamic malware analysis. Each sample contains a sequence of 100 integer-encoded API calls.



\## Dataset Shape



After preprocessing and duplicate removal:



\* Total samples: 43,872

\* Sequence length: 100

\* Feature columns: t\_0 to t\_99

\* Label column: malware



\## Label Mapping



\* malware = 1 means malware

\* malware = 0 means benign



\## Class Distribution



\* Malware: 42,797

\* Benign: 1,075



The dataset is highly imbalanced, with malware samples dominating the dataset.



\## Data Split



A stratified split was used:



\* Training samples: 30,710

\* Validation samples: 6,581

\* Test samples: 6,581



Test set class distribution:



\* Malware: 6,419

\* Benign: 162



\## Models Evaluated



1\. Logistic Regression

2\. Random Forest

3\. XGBoost

4\. LightGBM



\## Test Results



| Model               | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall / Specificity |    FPR |    FNR |    MCC |

| ------------------- | -------: | ----------------: | -------------: | --------------------------: | -----: | -----: | -----: |

| Logistic Regression |   0.8728 |            0.8385 |         0.8746 |                      0.8025 | 0.1975 | 0.1254 | 0.3005 |

| Random Forest       |   0.9847 |            0.7334 |         0.9977 |                      0.4691 | 0.5309 | 0.0023 | 0.6194 |

| XGBoost             |   0.9872 |            0.8430 |         0.9947 |                      0.6914 | 0.3086 | 0.0053 | 0.7218 |

| LightGBM            |   0.9883 |            0.8406 |         0.9959 |                      0.6852 | 0.3148 | 0.0041 | 0.7392 |



\## Best Performing Models



XGBoost and LightGBM achieved the strongest overall results.



XGBoost achieved the best balanced accuracy on the test set:



\* Balanced Accuracy: 0.8430

\* Malware Recall: 0.9947

\* Benign Recall / Specificity: 0.6914

\* FPR: 0.3086

\* FNR: 0.0053



LightGBM achieved the highest overall accuracy and MCC:



\* Accuracy: 0.9883

\* MCC: 0.7392

\* Malware Recall: 0.9959

\* FNR: 0.0041



\## Key Interpretation



The results show that API-call sequence features are highly effective for malware detection. Tree-based ensemble models achieved very high malware recall, meaning they successfully detected most malware samples.



However, the false positive rate is high because the benign class is very small. For example, XGBoost incorrectly classified 50 out of 162 benign samples as malware, producing a benign false positive rate of 30.86%.



Therefore, accuracy alone is not sufficient for this dataset. Balanced accuracy, benign recall, FPR, FNR, and MCC must be reported.



\## Research Significance



This experiment is more relevant to FIBF than the static PE-feature dataset because it uses dynamic API-call sequences. It supports the temporal behavior detection direction of the project.



The result suggests that API-call sequences contain strong behavioral signals for malware detection. This justifies the next step: training sequence-based deep learning models such as LSTM and MHSA-LSTM.



\## Limitation



The dataset is highly imbalanced, with far more malware samples than benign samples. This makes accuracy misleading and causes high benign false positives.



The dataset also contains general malware API-call sequences, not only ransomware-specific pre-encryption behavior. Therefore, it should be used as a behavioral malware sequence baseline, not as the final ransomware staging dataset.



\## Next Steps



1\. Tune model decision thresholds to reduce false positive rate.

2\. Train an LSTM sequence model using the API-call token sequence.

3\. Extend the LSTM model into MHSA-LSTM.

4\. Compare ML baselines with deep sequence models.

5\. Use attention or SHAP-style explanation for sequence behavior.



