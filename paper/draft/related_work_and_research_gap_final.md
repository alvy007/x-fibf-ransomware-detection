\## II. Related Work and Research Gap



\### A. Static Feature-Based Ransomware and Malware Detection



Static analysis is one of the earliest and most widely used approaches for malware and ransomware detection. In static analysis, executable files are inspected without execution, and features such as Portable Executable (PE) headers, import tables, section metadata, resource size, debug information, linker version, and DLL characteristics are extracted. These features are commonly used with classical machine-learning algorithms such as Logistic Regression, Random Forest, XGBoost, and LightGBM.



Static approaches offer several advantages. They are computationally efficient, relatively easy to deploy, and do not require executing suspicious binaries. This makes them suitable for early-stage screening and large-scale file classification. However, static analysis also has important limitations. Malware authors often use packing, obfuscation, polymorphism, and code transformation techniques to hide malicious structure. As a result, static features may fail to capture the actual runtime behavior of ransomware, especially when the malicious payload is hidden or activated only under specific conditions.



In this study, static PE feature-based detection is used as a baseline component rather than the final detection mechanism. The results show that static PE features can achieve strong classification performance on the selected dataset, but static analysis alone cannot explain runtime ransomware behaviors such as rapid file modification, extension-changing rename activity, staged file operations, or pre-encryption behavioral patterns.



\### B. Dynamic Analysis and API-Call Sequence-Based Detection



Dynamic analysis observes malware behavior during execution. Instead of relying only on executable structure, dynamic methods inspect runtime signals such as API calls, process activity, registry operations, file-system behavior, memory behavior, and network activity. For ransomware detection, dynamic analysis is particularly important because ransomware behavior is often expressed through sequential operations such as directory traversal, file opening, file modification, renaming, deletion, and encryption-oriented activity.



API-call sequence analysis has become an important dynamic malware-detection technique. API calls represent interactions between a program and the operating system. The temporal order of these calls can reveal behavior that is not visible from static metadata alone. Classical machine-learning models can be trained on API-call features, but when the sequence is flattened, temporal relationships between calls may be weakened or lost. Therefore, sequence-aware deep-learning models are more suitable for learning dynamic malware behavior from API-call traces.



The API-call dataset used in this study is highly imbalanced, containing far more malware samples than benign samples. This makes evaluation challenging because accuracy alone may hide poor benign recognition or high false positive behavior. Therefore, balanced accuracy, benign recall, malware recall, false positive rate, false negative rate, MCC, ROC-AUC, and PR-AUC are emphasized in this work.



\### C. Deep Learning for Temporal Malware Detection



Deep-learning models have been increasingly applied to malware and ransomware detection because they can learn complex nonlinear relationships from high-dimensional data. Recurrent neural networks, especially LSTM and BiLSTM models, are useful for sequence learning because they capture temporal dependencies across ordered events. In malware detection, this allows the model to learn behavioral patterns from API-call sequences rather than treating each feature independently.



A Bidirectional LSTM improves this process by learning both forward and backward temporal context. This is useful when malicious behavior depends not only on preceding calls but also on later sequence patterns. However, standard BiLSTM models may still compress sequence information into a limited representation and may not explicitly indicate which parts of the sequence contributed most to the decision.



To address this limitation, attention mechanisms have been introduced in malware detection models. Attention allows a model to assign different importance weights to different sequence positions. Multi-head self-attention further improves this capability by learning multiple attention patterns in parallel. This can help identify different temporal regions that may correspond to suspicious behavioral stages.



The proposed X-FIBF framework uses a Multi-Head Self-Attention Bidirectional LSTM model as the primary temporal detector. The model captures sequential API-call behavior while also providing attention-based interpretability.



\### D. Explainable AI in Malware and Ransomware Detection



Explainability is essential in cybersecurity because detection decisions often require analyst review, incident response, and risk justification. A black-box model that only outputs a malicious or benign label may not be sufficient for practical security operations. Security analysts need to understand why a sample was flagged, what behavioral evidence supported the decision, and whether the alert is likely to be a false positive or false negative.



Several explainability techniques have been explored in malware detection, including feature-importance analysis, SHAP, LIME, saliency methods, attention visualization, and gradient-based explanation methods. For static PE models, feature-importance and SHAP analysis can identify which executable metadata features influenced classification. For temporal deep-learning models, attention weights can highlight important API-call positions or suspicious sequence regions.



In this work, explainability is addressed in two ways. First, SHAP-based analysis is used for static PE feature interpretation. Second, attention-based visualization is used for the MHSA-BiLSTM model to examine correct malware predictions, correct benign predictions, false positives, and false negatives. This dual explainability design helps connect model decisions with interpretable evidence.



\### E. Behavioral Fingerprinting and File Integrity Monitoring



Ransomware is strongly associated with abnormal file-system behavior. Common ransomware-like indicators include rapid file modifications, repeated file opening and writing, extension-changing rename operations, creation of ransom-note-like marker files, deletion of temporary or original files, and high event-rate bursts. File Integrity Monitoring can capture such behavioral indicators by observing changes to files and directories over time.



Behavioral fingerprinting focuses on summarizing these runtime patterns into measurable features. Instead of depending only on a single file event, behavioral fingerprinting aggregates multiple signals across a time window. This can include event rate, number of modified files, number of renamed files, extension-change count, suspicious extension count, deletion count, path depth, filename entropy, and file-size statistics.



The proposed FIBF module follows this idea by converting raw file-system events into interpretable window-level behavioral features. Unlike real malware execution, the FIBF validation in this study uses only safe dummy file operations. This allows behavioral feature extraction to be validated ethically and safely without executing ransomware or encryption payloads.



\### F. Reinforcement Learning and Adaptive Response



Recent ransomware defense research has also explored adaptive response mechanisms using reinforcement learning. In such systems, an agent may learn to select response actions such as continue monitoring, warn the user, isolate a process, block activity, or trigger backup. Reinforcement learning is useful because ransomware response involves trade-offs: aggressive blocking may reduce damage but increase false disruption, while passive monitoring may reduce false alarms but allow malicious activity to continue.



However, reinforcement-learning-based response systems require carefully designed state spaces, reward functions, safety constraints, and realistic simulation environments. In the current X-FIBF implementation, the response layer is not deployed as a full reinforcement-learning agent. Instead, the present work focuses on detection, explainability, calibration, and safe FIBF validation. A DQN-based response layer is therefore considered a future extension.



\### G. Research Gap



Based on the reviewed literature and experimental challenges, several research gaps can be identified.



First, many ransomware-detection studies rely heavily on either static features or dynamic features, but fewer studies combine static benchmarking, temporal API-call modeling, explainability, and file-integrity behavioral fingerprinting within one unified framework.



Second, deep-learning models often achieve strong detection performance but provide limited interpretability. In ransomware detection, this is problematic because security analysts need evidence explaining why a sample or behavior was considered suspicious.



Third, API-call sequence models are often evaluated primarily using accuracy, even when the dataset is highly imbalanced. This can lead to misleading conclusions because high accuracy may coexist with poor benign recall, high false positive rate, or weak calibration.



Fourth, ransomware behavioral validation is difficult to perform safely. Real ransomware execution can be dangerous and requires strict containment. Many academic projects cannot safely execute real ransomware samples. Therefore, there is a need for controlled and harmless simulation-based validation methods that can still capture interpretable ransomware-like behavioral indicators.



Fifth, many detection approaches do not explicitly connect model confidence with independent behavioral evidence. Confidence-based analysis in this study shows that some incorrect predictions can still have high confidence. This motivates a hybrid decision strategy that combines temporal model output with file-integrity behavioral risk indicators.



\### H. Positioning of the Proposed X-FIBF Framework



The proposed X-FIBF framework is designed to address these gaps. It integrates static PE feature-based baselines, dynamic API-call sequence learning, MHSA-BiLSTM temporal modeling, attention-based explainability, advanced evaluation, and safe file-integrity behavioral fingerprinting.



The framework contributes to ransomware detection research in four ways. First, it provides a complete evaluation pipeline that compares static baselines, classical dynamic baselines, BiLSTM, and MHSA-BiLSTM models. Second, it emphasizes security-relevant metrics such as balanced accuracy, false positive rate, false negative rate, MCC, PR-AUC, and calibration error. Third, it improves interpretability using SHAP for static features and attention visualization for temporal API-call sequences. Fourth, it introduces a safe FIBF validation layer that uses harmless dummy file operations in both host and Ubuntu VM environments.



Therefore, X-FIBF is positioned as an explainable and ethically safe hybrid framework for ransomware behavior analysis. It does not claim to solve all real-world ransomware detection challenges, but it provides a reproducible foundation for combining temporal malware detection with interpretable behavioral fingerprinting.



