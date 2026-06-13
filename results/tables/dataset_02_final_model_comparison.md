# Dataset 02 Final Model Comparison

This table compares classical ML models, threshold-tuned models, BiLSTM, and MHSA-BiLSTM on the API-call sequence dataset.

| Model               |   Threshold |   Accuracy |   Balanced Accuracy |   Malware Recall |   Benign Recall / Specificity |    FPR |    FNR |    MCC |   ROC-AUC |   Latency/sample (ms) | Notes                                         |
|:--------------------|------------:|-----------:|--------------------:|-----------------:|------------------------------:|-------:|-------:|-------:|----------:|----------------------:|:----------------------------------------------|
| MHSA-BiLSTM         |        0.5  |     0.9809 |              0.9511 |           0.9824 |                        0.9198 | 0.0802 | 0.0176 | 0.715  |    0.9892 |                1.0092 | Proposed attention-enhanced temporal baseline |
| BiLSTM              |        0.5  |     0.969  |              0.8999 |           0.9726 |                        0.8272 | 0.1728 | 0.0274 | 0.5849 |    0.9667 |                0.1373 | Sequence deep learning baseline               |
| XGBoost Tuned       |        0.65 |     0.9847 |              0.8748 |           0.9903 |                        0.7593 | 0.2407 | 0.0097 | 0.7027 |    0.9768 |                       | Threshold tuned on validation set             |
| LightGBM Tuned      |        0.6  |     0.9877 |              0.8433 |           0.9952 |                        0.6914 | 0.3086 | 0.0048 | 0.7296 |    0.9697 |                       | Threshold tuned on validation set             |
| XGBoost             |        0.5  |     0.9872 |              0.843  |           0.9947 |                        0.6914 | 0.3086 | 0.0053 | 0.7218 |    0.9768 |                0.0116 | Default threshold baseline                    |
| LightGBM            |        0.5  |     0.9883 |              0.8406 |           0.9959 |                        0.6852 | 0.3148 | 0.0041 | 0.7392 |    0.9697 |                0.0136 | Default threshold baseline                    |
| Logistic Regression |        0.5  |     0.8728 |              0.8385 |           0.8746 |                        0.8025 | 0.1975 | 0.1254 | 0.3005 |    0.9069 |                0.0029 | Default threshold baseline                    |
| Random Forest       |        0.5  |     0.9847 |              0.7334 |           0.9977 |                        0.4691 | 0.5309 | 0.0023 | 0.6194 |    0.9826 |                0.0273 | Default threshold baseline                    |

## Key Finding

The MHSA-BiLSTM achieved the best balanced accuracy and the lowest false positive rate, indicating that multi-head self-attention improved the model's ability to distinguish benign API-call sequences from malware sequences.
