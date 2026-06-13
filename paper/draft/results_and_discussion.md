\## Results and Discussion



\### 1. Experimental Overview



This section presents the experimental results obtained from the proposed FIBF-oriented ransomware/malware detection implementation. The experiments were conducted in two stages. First, a static Portable Executable (PE) feature dataset was used to establish a classical machine learning baseline. Second, a dynamic API-call sequence dataset was used to evaluate temporal behavioral detection using classical machine learning, threshold-tuned models, BiLSTM, and the proposed attention-enhanced MHSA-BiLSTM model.



The main objective of these experiments was to validate whether temporal behavioral patterns provide stronger detection capability than static feature-based classification and whether multi-head self-attention can improve the detection balance between malware recall and benign specificity.



\### 2. Dataset 01: Static PE Feature Baseline



Dataset 01 contained static PE-level features extracted from executable files. The dataset included 62,485 samples with 18 columns, including executable metadata such as `Machine`, `DebugSize`, `DebugRVA`, `MajorOSVersion`, `NumberOfSections`, `DllCharacteristics`, `ResourceSize`, and `BitcoinAddresses`.



The label column was `Benign`, where benign samples were mapped to class 0 and ransomware/malicious samples were mapped to class 1 for model training.



Several classical machine learning models were trained and evaluated, including Logistic Regression, Random Forest, XGBoost, and LightGBM. Among these models, Random Forest, XGBoost, and LightGBM achieved very high classification performance. Random Forest achieved the best F1-score, while XGBoost and LightGBM showed almost comparable results.



The best static PE baseline results were as follows:



| Model         | Accuracy | Precision | Recall | F1-score | ROC-AUC |    FPR |    FNR |

| ------------- | -------: | --------: | -----: | -------: | ------: | -----: | -----: |

| Random Forest |   0.9971 |    0.9964 | 0.9985 |   0.9975 |  0.9995 | 0.0047 | 0.0015 |

| XGBoost       |   0.9966 |    0.9966 | 0.9974 |   0.9970 |  0.9997 | 0.0044 | 0.0026 |

| LightGBM      |   0.9970 |    0.9968 | 0.9979 |   0.9974 |  0.9996 | 0.0042 | 0.0021 |



These results show that static PE metadata contains strong discriminative information for malicious executable classification. However, static PE features alone do not represent real-time behavioral activity such as file enumeration, API-call ordering, staging behavior, encryption attempts, or exfiltration-related behavior. Therefore, Dataset 01 was treated as a baseline experiment rather than the final behavioral detection layer of the proposed FIBF framework.



\### 3. Static Feature Explainability Using Feature Importance and SHAP



To interpret the static PE baseline, feature importance and SHAP-based explanation were applied. The most influential features included `DllCharacteristics`, `ResourceSize`, `Machine`, `DebugSize`, `MajorOSVersion`, `IatVRA`, `MajorLinkerVersion`, and `NumberOfSections`.



The SHAP analysis showed that `DllCharacteristics` had the highest mean absolute contribution, followed by `ResourceSize`, `Machine`, and `DebugSize`. This indicates that PE structural properties strongly influenced model decisions.



Although the SHAP explanation improved transparency for the static classifier, the static feature setting does not fully capture ransomware behavior before encryption. Therefore, the next stage focused on dynamic API-call sequence modeling.



\### 4. Dataset 02: Dynamic API-Call Sequence Detection



Dataset 02 contained dynamic API-call sequences, where each sample consisted of 100 integer-encoded API-call tokens. After duplicate removal, the dataset contained 43,872 samples. The vocabulary size was 307, and each input sequence had a fixed length of 100.



The class distribution was highly imbalanced:



| Class   | Number of Samples |

| ------- | ----------------: |

| Malware |            42,797 |

| Benign  |             1,075 |



Because of this imbalance, accuracy alone was not considered sufficient. Balanced accuracy, malware recall, benign recall, false positive rate, false negative rate, ROC-AUC, and Matthews Correlation Coefficient were used for a more reliable evaluation.



\### 5. Classical Machine Learning Results on API Sequences



Classical models were first trained on the API-call sequence dataset by treating each API-call position as a numerical feature. Logistic Regression, Random Forest, XGBoost, and LightGBM were evaluated.



The results showed that tree-based models achieved high overall accuracy and malware recall. However, their benign recall and false positive behavior were weaker because the dataset was highly imbalanced. For example, Random Forest achieved very high malware recall but misclassified many benign samples as malware, leading to a high false positive rate.



The default XGBoost and LightGBM models achieved strong accuracy but still showed false positive rates above 30%. This indicates that high accuracy can be misleading in imbalanced malware detection datasets.



\### 6. Threshold Tuning Results



To reduce false positives, threshold tuning was applied to XGBoost and LightGBM. Instead of using the default 0.50 threshold, validation-based thresholds were selected.



The selected thresholds were:



| Model    | Selected Threshold |

| -------- | -----------------: |

| XGBoost  |               0.65 |

| LightGBM |               0.60 |



The threshold-tuned XGBoost model achieved a better balance between malware detection and benign specificity. Its false positive rate was reduced compared with the default threshold, while malware recall remained high.



Threshold-tuned XGBoost achieved:



| Metric              |  Value |

| ------------------- | -----: |

| Accuracy            | 0.9847 |

| Balanced Accuracy   | 0.8748 |

| Malware Recall      | 0.9903 |

| Benign Recall       | 0.7593 |

| False Positive Rate | 0.2407 |

| False Negative Rate | 0.0097 |

| MCC                 | 0.7027 |

| ROC-AUC             | 0.9768 |



This confirms that threshold tuning is important in imbalanced malware detection because it allows the system to adjust the trade-off between false positives and false negatives.



\### 7. BiLSTM Temporal Sequence Learning



A Bidirectional LSTM model was then implemented to learn API-call order instead of treating each API-call position independently. The model consisted of an embedding layer, a BiLSTM layer, dropout, and a fully connected classifier. Weighted cross-entropy loss was used to address class imbalance.



The BiLSTM model achieved:



| Metric              |  Value |

| ------------------- | -----: |

| Accuracy            | 0.9690 |

| Balanced Accuracy   | 0.8999 |

| Malware Recall      | 0.9726 |

| Benign Recall       | 0.8272 |

| False Positive Rate | 0.1728 |

| False Negative Rate | 0.0274 |

| MCC                 | 0.5849 |

| ROC-AUC             | 0.9667 |



Compared with threshold-tuned XGBoost, the BiLSTM improved benign recall and reduced the false positive rate. However, it also produced a higher false negative rate, meaning it missed more malware samples than XGBoost. This shows a trade-off between improving benign recognition and maintaining maximum malware recall.



The result confirms that temporal API-call order provides useful behavioral information, but plain BiLSTM alone was not sufficient to achieve the best overall balance.



\### 8. Proposed MHSA-BiLSTM Temporal Model



To improve temporal representation learning, a Multi-Head Self-Attention Bidirectional LSTM model was implemented. The architecture consisted of:



1\. API-call token input

2\. Embedding layer

3\. Bidirectional LSTM layer

4\. Multi-head self-attention layer

5\. Residual connection and layer normalization

6\. Mean pooling and max pooling

7\. Fully connected classifier

8\. Softmax output layer



The MHSA-BiLSTM model achieved the strongest overall performance among all evaluated models.



| Metric              |     Value |

| ------------------- | --------: |

| Accuracy            |    0.9809 |

| Balanced Accuracy   |    0.9511 |

| Malware Recall      |    0.9824 |

| Benign Recall       |    0.9198 |

| False Positive Rate |    0.0802 |

| False Negative Rate |    0.0176 |

| MCC                 |    0.7150 |

| ROC-AUC             |    0.9892 |

| Latency per Sample  | 1.0092 ms |



The model correctly classified 6,306 malware samples and 149 benign samples in the test set. Only 13 benign samples were misclassified as malware, and 113 malware samples were misclassified as benign.



\### 9. Final Model Comparison



The final comparison across all Dataset 02 models is shown below.



| Model               | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall |    FPR |    FNR |    MCC | ROC-AUC |

| ------------------- | -------: | ----------------: | -------------: | ------------: | -----: | -----: | -----: | ------: |

| MHSA-BiLSTM         |   0.9809 |            0.9511 |         0.9824 |        0.9198 | 0.0802 | 0.0176 | 0.7150 |  0.9892 |

| BiLSTM              |   0.9690 |            0.8999 |         0.9726 |        0.8272 | 0.1728 | 0.0274 | 0.5849 |  0.9667 |

| XGBoost Tuned       |   0.9847 |            0.8748 |         0.9903 |        0.7593 | 0.2407 | 0.0097 | 0.7027 |  0.9768 |

| LightGBM Tuned      |   0.9877 |            0.8433 |         0.9952 |        0.6914 | 0.3086 | 0.0048 | 0.7296 |  0.9697 |

| XGBoost             |   0.9872 |            0.8430 |         0.9947 |        0.6914 | 0.3086 | 0.0053 | 0.7218 |  0.9768 |

| LightGBM            |   0.9883 |            0.8406 |         0.9959 |        0.6852 | 0.3148 | 0.0041 | 0.7392 |  0.9697 |

| Logistic Regression |   0.8728 |            0.8385 |         0.8746 |        0.8025 | 0.1975 | 0.1254 | 0.3005 |  0.9069 |

| Random Forest       |   0.9847 |            0.7334 |         0.9977 |        0.4691 | 0.5309 | 0.0023 | 0.6194 |  0.9826 |



The MHSA-BiLSTM achieved the highest balanced accuracy and the lowest false positive rate. Although some classical ML models achieved slightly higher raw accuracy or malware recall, they performed poorly in benign recognition. This is an important observation because real-world ransomware defense systems must reduce false alarms while still detecting malicious behavior effectively.



\### 10. Attention-Based Explainability



To interpret the MHSA-BiLSTM model, attention weights were extracted from the multi-head self-attention layer. Four representative samples were selected:



1\. Correctly classified high-confidence malware sample

2\. Correctly classified high-confidence benign sample

3\. False positive sample

4\. False negative sample



For the correctly classified malware sample, the model assigned high attention to repeated occurrences of API token 65 across multiple positions. This suggests that the model identified a repeated API-call pattern as highly informative for malware classification.



For the correctly classified benign sample, the model focused strongly on positions around 70 to 75, especially tokens 208, 35, and 215. The model assigned a very low malware probability to this sample, showing that the attended sequence pattern was associated with benign behavior.



The false positive case showed that a benign sample was classified as malware because it contained attention patterns similar to the correctly detected malware sample. In particular, token 65 received high attention, which may explain why the model interpreted the sample as suspicious.



The false negative case showed that a malware sample was classified as benign because the attention distribution emphasized benign-like token patterns. This suggests that some malware samples may contain weak malicious indicators or API-call patterns that resemble benign behavior.



The attention analysis demonstrates that the MHSA-BiLSTM model provides interpretable evidence by highlighting important API-call positions. This supports the explainability component of the proposed FIBF framework.



\### 11. Discussion



The experimental results show that dynamic sequence modeling is more suitable for behavioral malware detection than treating API-call positions as independent static features. Classical models such as XGBoost and LightGBM achieved strong malware recall, but they produced relatively high false positive rates. This is problematic in practical security systems because excessive false alarms can reduce system usability.



The BiLSTM model improved the ability to recognize benign behavior by learning temporal patterns from API-call sequences. However, the plain BiLSTM still had limitations in balancing malware recall and benign specificity.



The MHSA-BiLSTM model provided the best overall trade-off. Multi-head self-attention allowed the model to focus on informative API-call positions across the sequence, improving benign recognition while maintaining high malware recall. This resulted in the best balanced accuracy and the lowest false positive rate among the evaluated models.



These results support the core hypothesis of the FIBF framework: temporal behavioral patterns are important for detecting malicious activity, and attention-enhanced sequence learning can improve both detection performance and interpretability.



\### 12. Practical Implications



The reduction in false positives is especially important for real-world ransomware defense. A system that detects malware but frequently flags benign programs can cause alert fatigue and operational disruption. The MHSA-BiLSTM model reduced the false positive rate to 8.02%, which is a significant improvement over the classical ML baselines.



The model also maintained a high malware recall of 98.24%, meaning it still detected most malware samples. This balance between high detection and low false alarm rate makes the attention-enhanced temporal model suitable as a core detection layer in the proposed FIBF system.



The attention visualization further increases practical value by allowing analysts to inspect which API-call positions influenced a decision. This can support incident analysis, false positive investigation, and model transparency.



\### 13. Limitations



Despite the strong results, several limitations remain.



First, Dataset 02 contains general malware API-call sequences, not ransomware-only pre-encryption behavior. Therefore, the results should be interpreted as behavioral malware detection evidence rather than final ransomware-specific staging detection evidence.



Second, the API calls are represented as integer token IDs. Without direct mapping from token IDs to actual API names, the behavioral interpretation remains limited. Future work should include API-name mapping to connect attention peaks with meaningful system actions such as file creation, registry modification, process injection, network communication, or encryption-related behavior.



Third, attention visualization provides useful interpretability but should not be treated as complete causal explanation. Additional explainability methods such as SHAP, Integrated Gradients, or rule-based behavioral mapping should be added in future work.



Fourth, the experiments were performed on CPU due to hardware limitations. Although the latency was still practical, larger-scale training and hyperparameter optimization should be conducted using GPU-based platforms such as Google Colab or Kaggle.



\### 14. Summary



The experimental results demonstrate that the proposed attention-enhanced temporal modeling approach provides strong detection performance on dynamic API-call sequence data. The MHSA-BiLSTM model achieved the highest balanced accuracy, the strongest benign recall, and the lowest false positive rate among the evaluated models.



The attention-based explainability analysis further showed that the model focuses on specific API-call positions during classification. This supports the use of MHSA-BiLSTM as the temporal behavioral detection module in the FIBF framework.



Overall, the results validate the direction of the proposed framework and provide a strong foundation for extending the system toward ransomware-specific pre-encryption staging and exfiltration detection.



