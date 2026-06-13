\# Dataset 02 BiLSTM Result Summary



\## Purpose



This experiment evaluates a Bidirectional LSTM model on Dataset 02, an API-call sequence dataset. Unlike classical machine learning models that treat API-call token positions as independent numerical features, the BiLSTM model learns the sequential order of API calls.



\## Dataset



\* Dataset: API-call sequence dataset

\* Total samples after duplicate removal: 43,872

\* Sequence length: 100 API-call tokens

\* Vocabulary size: 307

\* Label column: malware



\## Label Mapping



\* malware = 1 means malware

\* malware = 0 means benign



\## Class Distribution



\* Malware: 42,797

\* Benign: 1,075



The dataset is highly imbalanced, so balanced accuracy, false positive rate, false negative rate, MCC, benign recall, and malware recall are more informative than accuracy alone.



\## Model Architecture



The model is a Bidirectional LSTM classifier with the following structure:



1\. Embedding layer

2\. Bidirectional LSTM layer

3\. Dropout

4\. Fully connected classifier

5\. Softmax output for benign/malware classification



\## Training Setup



\* Batch size: 256

\* Epochs: 8

\* Optimizer: Adam

\* Loss function: Weighted Cross-Entropy Loss

\* Best model selection criterion: Validation MCC

\* Best epoch: 7

\* Total training time: 132.47 seconds

\* Device: CPU



\## Test Results



| Metric                          |     Value |

| ------------------------------- | --------: |

| Accuracy                        |    0.9690 |

| Balanced Accuracy               |    0.8999 |

| Malware Precision               |    0.9955 |

| Malware Recall                  |    0.9726 |

| Malware F1-score                |    0.9839 |

| Benign Precision                |    0.4323 |

| Benign Recall / Specificity     |    0.8272 |

| Benign F1-score                 |    0.5678 |

| ROC-AUC                         |    0.9667 |

| False Positive Rate             |    0.1728 |

| False Negative Rate             |    0.0274 |

| MCC                             |    0.5849 |

| Correct Benign Predictions      |       134 |

| Benign Misclassified as Malware |        28 |

| Malware Misclassified as Benign |       176 |

| Correct Malware Predictions     |      6243 |

| Latency per Sample              | 0.1373 ms |



\## Comparison With Classical ML Baselines



The BiLSTM achieved a higher balanced accuracy than the threshold-tuned XGBoost baseline.



Threshold-tuned XGBoost:



\* Balanced Accuracy: 0.8748

\* Malware Recall: 0.9903

\* Benign Recall: 0.7593

\* False Positive Rate: 0.2407



BiLSTM:



\* Balanced Accuracy: 0.8999

\* Malware Recall: 0.9726

\* Benign Recall: 0.8272

\* False Positive Rate: 0.1728



\## Interpretation



The BiLSTM model improved benign recall and reduced the false positive rate compared with the tuned XGBoost model. This suggests that sequence-aware learning can better distinguish benign API-call sequences from malicious API-call sequences.



However, the BiLSTM produced a slightly higher false negative rate than XGBoost. It missed 176 malware samples, while the tuned XGBoost missed 62 malware samples. This shows a trade-off between reducing false positives and maintaining maximum malware recall.



\## Research Significance



This experiment supports the FIBF direction because it shows that temporal API-call order contains meaningful behavioral information. A sequence-based deep learning model can improve balanced detection performance compared with classical ML models.



This result justifies the next stage of the project: extending the BiLSTM into a Multi-Head Self-Attention LSTM model. Attention can help the model focus on the most informative API-call positions and may improve both malware recall and benign specificity.



\## Limitation



This dataset contains general malware API-call sequences, not only ransomware-specific pre-encryption behavior. Therefore, this experiment should be presented as a behavioral malware sequence baseline, not as the final ransomware staging detection experiment.



The dataset is also highly imbalanced, which affects benign precision and makes false positive analysis very important.



\## Next Step



The next step is to implement an attention-enhanced LSTM model. The goal is to improve temporal representation learning and create a stronger foundation for the FIBF temporal detection layer.



