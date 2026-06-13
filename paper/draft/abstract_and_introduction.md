\# Abstract and Introduction



\## Abstract



Ransomware and malware attacks increasingly rely on evasive execution, staged behavioral activity, and rapid file-system manipulation, making early and reliable detection a critical security challenge. Traditional static detection methods can identify malicious executables using structural features, but they often fail to capture temporal behavioral patterns that appear during runtime execution. To address this limitation, this study presents an explainable behavioral malware detection framework inspired by File Integrity Behavioral Fingerprinting (FIBF). The proposed approach combines static Portable Executable (PE) feature analysis, dynamic API-call sequence modeling, attention-enhanced temporal learning, and explainability-based interpretation.



The implementation was evaluated in two experimental stages. First, a static PE-feature dataset was used to establish baseline performance using Logistic Regression, Random Forest, XGBoost, and LightGBM. Second, a dynamic API-call sequence dataset was used to evaluate behavioral sequence detection using classical machine learning models, threshold-tuned models, BiLSTM, and a Multi-Head Self-Attention Bidirectional LSTM (MHSA-BiLSTM). Since the API-call dataset was highly imbalanced, the evaluation emphasized balanced accuracy, malware recall, benign recall, false positive rate, false negative rate, ROC-AUC, and Matthews Correlation Coefficient instead of relying only on accuracy.



Experimental results show that the proposed MHSA-BiLSTM achieved the best overall balanced detection performance on the API-call sequence dataset, with 98.09% accuracy, 95.11% balanced accuracy, 98.24% malware recall, 91.98% benign recall, 8.02% false positive rate, 1.76% false negative rate, and 98.92% ROC-AUC. Attention-based explainability further demonstrated that the model focuses on specific API-call positions and repeated token patterns during classification, supporting interpretability and error analysis. Although the current dynamic dataset contains general malware behavior rather than ransomware-only pre-encryption traces, the results validate the effectiveness of attention-enhanced temporal modeling as a core detection layer for future ransomware-specific FIBF systems.



\*\*Keywords:\*\* Ransomware detection, malware detection, API-call sequence, BiLSTM, multi-head self-attention, explainable AI, behavioral fingerprinting, file integrity monitoring, cybersecurity.



\## 1. Introduction



Ransomware has become one of the most disruptive forms of cyberattack, affecting individuals, enterprises, healthcare systems, financial institutions, and government infrastructure. Unlike traditional malware that may focus only on persistence or data theft, ransomware commonly performs a sequence of malicious activities such as reconnaissance, file enumeration, privilege abuse, encryption preparation, network communication, and ransom-demand execution. Once encryption begins, recovery becomes difficult, expensive, and time-sensitive. Therefore, modern ransomware defense requires early detection before irreversible file encryption or large-scale data loss occurs.



Conventional malware detection techniques can be broadly categorized into signature-based, static-analysis-based, dynamic-analysis-based, and machine-learning-based approaches. Signature-based detection is efficient for known malware families but struggles against polymorphic, packed, or previously unseen variants. Static analysis can inspect executable structure without running the program, but it may be bypassed using obfuscation, packing, or code transformation. Dynamic analysis observes runtime behavior and is more suitable for detecting malicious activity patterns, but it requires effective feature extraction and temporal modeling to distinguish malicious behavior from legitimate high-frequency system activity.



Recent machine learning and deep learning approaches have improved malware classification by learning discriminative features from static metadata, opcode sequences, API calls, system logs, network behavior, and file-system activity. However, many existing approaches still suffer from several limitations. First, high accuracy is often reported on imbalanced datasets, while false positive rate, benign recall, and false negative rate are not sufficiently emphasized. Second, many methods classify samples after observing complete behavior, rather than focusing on early or pre-encryption-stage detection. Third, several deep learning models lack explainability, making it difficult for security analysts to understand why a sample was classified as malicious. Finally, many systems do not combine behavioral detection with interpretable evidence that can support real-world incident response.



To address these issues, this study develops an implementation-oriented framework inspired by File Integrity Behavioral Fingerprinting (FIBF). The broader idea of FIBF is to identify suspicious behavioral patterns by monitoring integrity-sensitive and temporally meaningful system activities. In the current implementation, the framework is validated through two major experimental layers: static PE-feature classification and dynamic API-call sequence modeling. The static layer establishes baseline classification performance, while the dynamic layer evaluates whether temporal API-call behavior can improve malware detection under severe class imbalance.



The proposed temporal detection module is based on a Multi-Head Self-Attention Bidirectional LSTM model. A standard BiLSTM can learn sequential dependencies by processing API-call sequences in both forward and backward directions. However, not all API-call positions contribute equally to classification. Malicious behavior may appear at different positions in a sequence, and some repeated API-call patterns may carry stronger discriminative value than others. Therefore, the proposed MHSA-BiLSTM model adds a multi-head self-attention layer after the BiLSTM output. This allows the model to focus on multiple informative positions within the API-call sequence and improve the balance between malware detection and benign recognition.



Explainability is another important component of this work. Deep learning models are often criticized for operating as black boxes, especially in cybersecurity contexts where analysts need evidence to trust automated decisions. To improve interpretability, attention weights were extracted from the trained MHSA-BiLSTM model. Attention line plots and heatmaps were generated for correctly classified malware, correctly classified benign samples, false positives, and false negatives. This enabled analysis of which API-call positions influenced model decisions and why certain samples were misclassified.



The main contributions of this study are as follows:



1\. A structured FIBF-inspired behavioral malware detection framework is implemented using both static PE features and dynamic API-call sequences.



2\. Classical machine learning baselines, threshold-tuned models, BiLSTM, and MHSA-BiLSTM are evaluated under a consistent experimental setting.



3\. The proposed MHSA-BiLSTM model achieves the strongest balanced performance on the dynamic API-call sequence dataset, reducing false positives while maintaining high malware recall.



4\. Attention-based explainability is applied to interpret model decisions, analyze high-confidence predictions, and investigate false positive and false negative cases.



5\. The study provides an implementation-ready foundation for future ransomware-specific pre-encryption staging and exfiltration detection using behavioral sequence modeling.



The remainder of this paper is organized as follows. Section 2 reviews related work on ransomware detection, behavioral malware analysis, reinforcement learning-based response, and explainable AI. Section 3 presents the proposed FIBF-inspired framework and methodology. Section 4 describes the experimental setup, datasets, preprocessing steps, and evaluation metrics. Section 5 presents the results and discussion, including static baselines, dynamic API-call sequence models, MHSA-BiLSTM performance, and attention-based explainability. Section 6 discusses limitations and future work. Finally, Section 7 concludes the study.



