\## Methodology and Experimental Setup



\### 1. Overview of the Proposed X-FIBF Framework



This study proposes an explainable hybrid ransomware-detection framework named \*\*X-FIBF\*\*, which integrates static executable analysis, temporal API-call sequence learning, attention-based explainability, and safe file-integrity behavioral fingerprinting. The framework is designed to support early-stage ransomware behavior detection by combining machine-learning-based classification with interpretable behavioral evidence.



The complete methodology is organized into four major components:



1\. \*\*Static Portable Executable (PE) feature-based baseline detection\*\*

2\. \*\*Dynamic API-call sequence-based temporal malware detection\*\*

3\. \*\*Attention-based explainability for MHSA-BiLSTM decisions\*\*

4\. \*\*Safe File Integrity Behavioral Fingerprinting (FIBF) simulation and VM validation\*\*



The static PE module provides an initial feature-based benchmark, while the API-call sequence module captures temporal behavioral patterns. The MHSA-BiLSTM model is used as the primary temporal classifier because it combines bidirectional recurrent sequence modeling with multi-head self-attention. To improve transparency, attention-based XAI analysis is used to identify influential API-call positions associated with correct and incorrect predictions. Finally, a controlled FIBF simulation is implemented to validate file-system behavioral indicators such as burst modification, extension-changing rename operations, suspicious extension markers, and staging/deletion activity.



\---



\### 2. Dataset Preparation



\#### 2.1 Static PE Feature Dataset



The first dataset consists of Windows executable-level static PE features. The dataset contains 62,485 samples and 18 columns, including executable metadata such as machine type, debug size, image version, linker version, number of sections, DLL characteristics, resource size, and Bitcoin address indicators. The original label field was represented as `Benign`, where benign files were labeled as 1 and malicious/ransomware samples were labeled as 0. For model training, the target label was transformed as:



\[

\\text{target} = 1 - \\text{Benign}

]



Thus, the final binary classification task was defined as:



\* `0`: Benign

\* `1`: Malicious/Ransomware



The dataset contained no missing values and no duplicate records. The class distribution was 27,118 benign samples and 35,367 malicious/ransomware samples. The dataset was split into training, validation, and testing subsets, and the processed files were stored for reproducible evaluation.



\#### 2.2 API-Call Sequence Dataset



The second dataset contains dynamic API-call sequences generated from benign and malware samples. Each sample consists of a sequence of 100 API-call tokens. The dataset originally contained 43,876 rows and 102 columns, including a hash field, 100 temporal API-call positions, and a malware label. After duplicate removal, 43,872 samples remained.



The final class distribution was highly imbalanced:



\* Benign: 1,075 samples

\* Malware: 42,797 samples



The processed split was:



| Split      | Samples | Benign | Malware |

| ---------- | ------: | -----: | ------: |

| Training   |  30,710 |    752 |  29,958 |

| Validation |   6,581 |    161 |   6,420 |

| Test       |   6,581 |    162 |   6,419 |



The vocabulary size was 307, and the sequence length was fixed at 100. The dataset was stored in NumPy format for efficient deep-learning training.



\---



\### 3. Static Baseline Models



To establish a baseline for static executable-level detection, four classical machine-learning models were evaluated:



\* Logistic Regression

\* Random Forest

\* XGBoost

\* LightGBM



These models were trained using the processed PE feature dataset. Performance was evaluated using accuracy, precision, recall, F1-score, ROC-AUC, false positive rate, false negative rate, and inference latency. Feature importance and SHAP analysis were also conducted to identify the most influential PE-level indicators.



The strongest static baseline models achieved high classification performance, with tree-based models such as Random Forest, XGBoost, and LightGBM obtaining test accuracies above 99%. SHAP analysis showed that features such as `DllCharacteristics`, `ResourceSize`, `Machine`, `DebugSize`, `MajorOSVersion`, and `IatVRA` contributed strongly to the model decisions. However, since static features alone cannot fully represent runtime ransomware behavior, the static baseline was treated as a supporting benchmark rather than the final detection model.



\---



\### 4. API-Call Sequence Baseline Models



For the dynamic API-call sequence dataset, classical machine-learning baselines were first trained using flattened API-token sequences. The evaluated models included Logistic Regression, Random Forest, XGBoost, and LightGBM.



Because the dataset was highly imbalanced, accuracy alone was not considered sufficient. Therefore, the following metrics were emphasized:



\* Balanced accuracy

\* Malware recall

\* Benign recall/specificity

\* False positive rate

\* False negative rate

\* Matthews correlation coefficient

\* ROC-AUC



Initial baseline results showed that tree-based models achieved high accuracy but produced a trade-off between malware recall and benign specificity. Threshold tuning was applied to XGBoost and LightGBM to improve the balance between false positives and false negatives. Although the classical baselines provided strong performance, they did not explicitly model sequential temporal dependencies between API calls. Therefore, deep temporal models were developed.



\---



\### 5. BiLSTM-Based Temporal Modeling



A Bidirectional Long Short-Term Memory network was implemented to capture sequential dependencies in API-call behavior. Each API-call token was first passed through an embedding layer, followed by a bidirectional LSTM. The bidirectional design allowed the model to learn both forward and backward contextual dependencies across the API-call sequence.



The BiLSTM model improved temporal representation compared with classical flattened baselines. It achieved strong malware recall and reduced false negatives, demonstrating the importance of sequence-aware learning for dynamic malware behavior detection. However, the BiLSTM model did not explicitly identify which temporal regions of the API-call sequence contributed most to the decision. To address this limitation, a multi-head self-attention enhanced BiLSTM model was implemented.



\---



\### 6. MHSA-BiLSTM Model



The primary temporal detection model used in this study is a \*\*Multi-Head Self-Attention Bidirectional LSTM (MHSA-BiLSTM)\*\*. The model architecture consists of the following components:



1\. \*\*Embedding Layer\*\*

&#x20;  API-call tokens are converted into dense vector representations.



2\. \*\*Bidirectional LSTM Layer\*\*

&#x20;  The BiLSTM captures temporal dependencies from both past and future API-call contexts.



3\. \*\*Multi-Head Self-Attention Layer\*\*

&#x20;  The attention layer allows the model to focus on multiple temporal regions of the API-call sequence simultaneously.



4\. \*\*Residual Connection and Layer Normalization\*\*

&#x20;  The attention output is combined with the BiLSTM output to stabilize representation learning.



5\. \*\*Mean-Max Pooling\*\*

&#x20;  Both average temporal behavior and high-activation behavioral patterns are captured using mean and max pooling.



6\. \*\*Fully Connected Classifier\*\*

&#x20;  The pooled representation is passed through dense layers with dropout regularization for binary classification.



The best Colab-trained MHSA-BiLSTM model used an embedding dimension of 128, a hidden dimension of 128, 8 attention heads, and dropout of 0.30. The model was trained on a Tesla T4 GPU and selected using validation performance.



On the test set, the final MHSA-BiLSTM model achieved:



| Metric                      |     Value |

| --------------------------- | --------: |

| Accuracy                    |    0.9828 |

| Balanced Accuracy           |    0.9521 |

| Malware Recall              |    0.9844 |

| Benign Recall / Specificity |    0.9198 |

| False Positive Rate         |    0.0802 |

| False Negative Rate         |    0.0156 |

| MCC                         |    0.7343 |

| ROC-AUC                     |    0.9922 |

| PR-AUC                      |    0.9998 |

| Latency per Sample          | 0.0768 ms |



These results indicate that the MHSA-BiLSTM model provides strong temporal malware detection capability while maintaining low false-negative behavior.



\---



\### 7. Attention-Based Explainability



To improve interpretability, attention-based explainability was applied to the MHSA-BiLSTM model. Attention weights were extracted and visualized for representative test samples, including:



\* Correctly classified malware samples

\* Correctly classified benign samples

\* False positive samples

\* False negative samples



The XAI analysis generated both heatmap and line-plot visualizations. These visualizations showed which API-call positions contributed strongly to the model’s decision. The analysis revealed that correctly classified malware samples concentrated attention on repeated malware-associated token regions, while benign samples showed different attention distributions. False positives occurred when benign samples exhibited malware-like token patterns, and false negatives occurred when malware samples showed attention patterns closer to benign-like behavior.



The attention analysis supports the explainability of the proposed model by showing that the classifier does not operate purely as a black-box model. Instead, it provides temporal evidence indicating which parts of the API-call sequence influenced the final prediction.



\---



\### 8. Ablation Study



An ablation study was conducted to evaluate the contribution of key model components. The following variants were compared:



1\. BiLSTM with mean pooling

2\. BiLSTM with mean-max pooling

3\. BiLSTM with single-head attention and mean-max pooling

4\. MHSA-BiLSTM with 4 attention heads

5\. MHSA-BiLSTM with 8 attention heads



The ablation study showed that mean-max pooling significantly improved sequence representation quality. The BiLSTM with mean-max pooling achieved strong performance with balanced accuracy of 0.9514 and MCC of 0.7834. The fully trained MHSA-BiLSTM model remained the final selected model because it provided strong balanced performance together with attention-based explainability.



\---



\### 9. Multi-Seed Stability Study



To verify that model performance was not dependent on a single random initialization, a multi-seed stability experiment was conducted using three random seeds: 42, 123, and 2026. The model remained stable across these seeds.



The average stability results were:



| Metric            |      Mean ± Std |

| ----------------- | --------------: |

| Accuracy          | 0.9829 ± 0.0048 |

| Balanced Accuracy | 0.9521 ± 0.0061 |

| Malware Recall    | 0.9845 ± 0.0053 |

| Benign Recall     | 0.9198 ± 0.0163 |

| FPR               | 0.0802 ± 0.0163 |

| FNR               | 0.0155 ± 0.0053 |

| MCC               | 0.7387 ± 0.0444 |

| ROC-AUC           | 0.9913 ± 0.0026 |



The narrow variation in balanced accuracy and ROC-AUC indicates that the model is not overly sensitive to initialization.



\---



\### 10. Advanced Evaluation and Calibration



Beyond standard classification metrics, the final MHSA-BiLSTM model was evaluated using advanced reliability metrics, including PR-AUC, Brier score, Expected Calibration Error, and confidence-based error analysis.



The advanced evaluation showed:



| Metric                     |  Value |

| -------------------------- | -----: |

| ROC-AUC                    | 0.9922 |

| PR-AUC                     | 0.9998 |

| Brier Score                | 0.0151 |

| Expected Calibration Error | 0.0212 |



The high PR-AUC is particularly important because the API-call dataset is highly imbalanced. The low Brier score and low calibration error indicate that the model’s probability estimates are reasonably calibrated. Confidence-based error analysis showed that correct predictions had higher mean confidence than incorrect predictions. However, some incorrect predictions still had relatively high confidence, suggesting that confidence alone should not be used as the only response trigger. This observation motivates the integration of FIBF behavioral risk scoring with model confidence in the proposed framework.



\---



\### 11. Safe File Integrity Behavioral Fingerprinting Simulation



To validate the FIBF component, a safe file-system behavior simulation was implemented. The objective was to emulate benign and ransomware-like file activities without using real ransomware, real encryption, exploit code, or destructive behavior.



The simulation monitored a controlled directory named `fibf\_watch\_folder`, containing two isolated subfolders:



\* `benign\_area`

\* `suspicious\_area`



A watchdog-based file monitor was implemented to record file-system events, including:



\* File creation

\* File modification

\* File deletion

\* File renaming/moving

\* File extension changes

\* File size changes

\* Watch area labels



The benign simulator generated normal user-like behavior, such as slow document creation, occasional modification, limited renaming, and temporary file deletion. The suspicious simulator generated harmless ransomware-like behavioral patterns, including rapid file creation, burst modification, extension-changing rename operations, suspicious extension markers, marker-note creation, and temporary staging-file deletion.



The collected raw events were converted into 5-second window-level behavioral features, including:



\* Total events

\* Created file count

\* Modified file count

\* Moved/renamed file count

\* Deleted file count

\* Event rate per second

\* Unique files touched

\* Extension-change count

\* Suspicious extension count

\* Marker note count

\* Temporary file count

\* Average path depth

\* Filename entropy

\* File-size statistics



A rule-based FIBF risk score was then computed from these interpretable behavioral features. The initial threshold of 0.35 successfully detected suspicious windows but produced one benign false positive. Threshold tuning selected 0.55, which separated benign and suspicious windows in the controlled pilot simulation.



\---



\### 12. VM-Based FIBF Validation



To validate reproducibility in an isolated environment, the FIBF simulation was repeated inside an Ubuntu VirtualBox virtual machine. The same safe dummy scripts were used, and no real ransomware or malicious payload was executed.



The VM experiment confirmed that the FIBF pipeline can be executed in an isolated environment. The VM captured a larger number of modified file events compared with the host environment, which is expected because file-system event reporting can vary across operating systems and virtualization layers. However, despite event-count differences, the FIBF risk score consistently assigned the highest risk to suspicious activity windows.



In both the host and VM environments, the tuned threshold of 0.55 successfully separated benign and suspicious windows in the controlled simulation. This result supports the reproducibility of the proposed FIBF feature design under a safe and isolated validation setup.



\---



\### 13. Experimental Environment



The experiments were conducted in both local and cloud environments.



\#### Local Environment



The local environment was used for data preprocessing, classical machine-learning baselines, FIBF simulation, and VM validation preparation. The local setup included:



\* Operating system: Windows

\* Python environment: Conda environment named `fibf`

\* Main libraries: NumPy, Pandas, Scikit-learn, XGBoost, LightGBM, PyTorch, SHAP, Matplotlib, Watchdog

\* Project directory: `D:\\FIBF\_Ransomware\_Project`



\#### Google Colab Environment



Google Colab was used for GPU-based deep-learning experiments. The Colab environment used:



\* GPU: Tesla T4

\* Framework: PyTorch

\* Main experiments: MHSA-BiLSTM training, ablation study, multi-seed stability, advanced evaluation, and calibration analysis



\#### Virtual Machine Environment



The VM validation was conducted using:



\* Virtualization platform: VirtualBox

\* Guest operating system: Ubuntu

\* Python virtual environment

\* Safe FIBF simulation package

\* Isolated controlled folder for file monitoring



\---



\### 14. Safety and Ethical Considerations



All experiments were conducted under safe and controlled conditions. No real ransomware samples were executed. No real encryption, destructive payload, exploit, or malicious binary was used in the FIBF simulation or VM validation. The suspicious activity simulator only performed harmless dummy file operations inside isolated project folders.



The purpose of the FIBF simulation was not to reproduce real ransomware behavior destructively, but to validate whether file-integrity behavioral signals such as burst modification, extension-changing rename operations, and suspicious file markers can be captured and transformed into interpretable detection features. This approach ensured that the research remained safe, reproducible, and ethically controlled.



\---



\### 15. Summary



The methodology demonstrates a complete hybrid ransomware-detection pipeline. Static PE baselines established initial benchmark performance, while API-call sequence learning provided dynamic temporal detection. The MHSA-BiLSTM model achieved strong detection performance and was further supported by attention-based explainability, ablation analysis, multi-seed stability testing, and calibration evaluation. The FIBF module added a safe behavioral validation layer, and the VM-based validation demonstrated that the feature-extraction pipeline can operate reproducibly in an isolated environment.



Together, these components form the proposed X-FIBF framework for explainable temporal ransomware detection and safe file-integrity behavioral fingerprinting.



