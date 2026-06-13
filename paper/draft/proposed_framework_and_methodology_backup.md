\## Proposed Framework and Methodology



\### 1. Overview of the Proposed FIBF Framework



This study proposes an explainable behavioral malware detection framework inspired by File Integrity Behavioral Fingerprinting (FIBF). The objective of the framework is to identify malicious behavioral patterns using both static executable characteristics and dynamic API-call sequence behavior. The proposed implementation focuses on validating whether temporal behavior modeling can improve malware detection performance and provide interpretable decision evidence.



The framework consists of four major components:



1\. Static PE-feature baseline analysis

2\. Dynamic API-call sequence preprocessing

3\. Temporal detection using BiLSTM and MHSA-BiLSTM

4\. Attention-based explainability for model interpretation



The experimental implementation was designed to evaluate the transition from traditional static malware classification toward sequence-aware behavioral detection.



\### 2. Static PE Feature Baseline



The first stage used a static Portable Executable feature dataset to establish a baseline classification performance. Static features included executable metadata such as section information, DLL characteristics, resource size, image version, linker version, and import-related information.



The purpose of this stage was not to represent complete ransomware behavior, but to establish how well conventional machine learning models can classify malicious executables using structural PE metadata.



The following models were evaluated:



\* Logistic Regression

\* Random Forest

\* XGBoost

\* LightGBM



Feature importance and SHAP analysis were applied to interpret the static model decisions. This helped identify which PE-level attributes contributed most strongly to classification.



\### 3. Dynamic API-Call Sequence Modeling



The second stage focused on dynamic API-call sequence data. Each sample was represented as a fixed-length sequence of 100 integer-encoded API-call tokens. Unlike the static PE dataset, this dataset preserved temporal ordering, making it suitable for behavioral sequence learning.



The dynamic sequence dataset was highly imbalanced, with substantially more malware samples than benign samples. Therefore, accuracy alone was not treated as the main evaluation metric. Instead, the study used balanced accuracy, malware recall, benign recall, false positive rate, false negative rate, ROC-AUC, and Matthews Correlation Coefficient.



\### 4. Classical Machine Learning Baselines on API Sequences



Before applying deep learning, classical machine learning models were trained on the API-call sequence dataset. Each API-call position was treated as a numerical input feature.



The evaluated models were:



\* Logistic Regression

\* Random Forest

\* XGBoost

\* LightGBM



These models provided an important baseline for comparing whether temporal neural models can improve behavioral detection. Threshold tuning was also applied to XGBoost and LightGBM to reduce false positives and improve the balance between malware recall and benign specificity.



\### 5. BiLSTM Temporal Detection Model



A Bidirectional Long Short-Term Memory model was implemented to learn sequential API-call behavior. The BiLSTM model processed the API-call sequence in both forward and backward directions, allowing it to capture contextual dependencies across the sequence.



The BiLSTM architecture included:



1\. API-token input layer

2\. Embedding layer

3\. Bidirectional LSTM layer

4\. Dropout regularization

5\. Fully connected classification layer

6\. Softmax output layer



Weighted cross-entropy loss was used to address class imbalance. The best model was selected based on validation MCC rather than accuracy, because MCC is more reliable for imbalanced classification.



\### 6. MHSA-BiLSTM Temporal Detection Model



To improve the temporal detection layer, a Multi-Head Self-Attention Bidirectional LSTM model was implemented. The MHSA-BiLSTM model extends the BiLSTM by adding a multi-head self-attention layer after the BiLSTM output.



The architecture included:



1\. API-call token sequence input

2\. Embedding layer

3\. Bidirectional LSTM layer

4\. Multi-head self-attention layer

5\. Residual connection and layer normalization

6\. Mean pooling and max pooling

7\. Fully connected classifier

8\. Softmax output layer



The multi-head self-attention mechanism allows the model to focus on multiple important positions within the API-call sequence. This is important because malicious behavior may not appear in only one fixed position. Instead, suspicious behavior can occur at different parts of the sequence.



\### 7. Attention-Based Explainability



To support model transparency, attention weights were extracted from the trained MHSA-BiLSTM model. The attention weights were used to identify which API-call positions influenced the model decision.



Four representative test cases were analyzed:



1\. Correctly classified malware sample

2\. Correctly classified benign sample

3\. False positive sample

4\. False negative sample



For each sample, attention line plots and attention heatmaps were generated. These visualizations helped explain why the model classified a sample as malware or benign.



The attention analysis showed that the model focused on specific API-call positions and repeated token patterns. It also helped explain misclassification cases by showing when benign samples contained malware-like attention patterns or when malware samples contained benign-like attention patterns.



\### 8. Evaluation Metrics



Because the dataset was highly imbalanced, multiple evaluation metrics were used:



\* Accuracy

\* Balanced accuracy

\* Malware precision

\* Malware recall

\* Benign recall / specificity

\* False positive rate

\* False negative rate

\* F1-score

\* ROC-AUC

\* Matthews Correlation Coefficient

\* Latency per sample



Balanced accuracy, FPR, FNR, and MCC were emphasized because they better reflect performance under class imbalance.



\### 9. Implementation Environment



The implementation was conducted using Python on a Windows-based system. The main libraries included:



\* NumPy

\* Pandas

\* Scikit-learn

\* XGBoost

\* LightGBM

\* PyTorch

\* Matplotlib

\* SHAP



All experiments were executed in a Conda environment. Deep learning models were trained on CPU due to local hardware limitations.



\### 10. Methodological Significance



The methodology validates an important direction for FIBF-style behavioral detection. The results show that temporal sequence modeling provides stronger balanced detection performance than treating API-call positions as independent numerical features.



The MHSA-BiLSTM model further improves the temporal detection layer by using attention to identify important API-call positions. This makes the model both more effective and more interpretable.



\### 11. Scope and Limitation



The current implementation should be interpreted as a behavioral malware detection prototype rather than a complete ransomware-only detection system. The API-call dataset contains general malware samples and does not exclusively represent ransomware pre-encryption behavior.



However, the methodology provides a strong foundation for future ransomware-specific extension. With ransomware-specific sandbox logs, the same framework can be extended to detect pre-encryption staging, file enumeration, encryption preparation, registry modification, and exfiltration-related behavior.



\### 12. Summary



The proposed framework combines static baseline classification, dynamic API-call sequence modeling, attention-enhanced temporal detection, and attention-based explainability. The methodology demonstrates that MHSA-BiLSTM can serve as a strong temporal behavioral detection module for the FIBF framework.



