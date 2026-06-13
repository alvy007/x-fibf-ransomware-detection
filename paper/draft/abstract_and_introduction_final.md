\# Abstract



Ransomware remains one of the most disruptive cyber threats because it combines stealthy execution, rapid file modification, encryption-oriented behavior, and financial extortion. Traditional ransomware detection methods often depend on static executable features or black-box machine-learning decisions, which limits their ability to explain temporal behavior and support safe behavioral validation. This study proposes \*\*X-FIBF\*\*, an explainable hybrid ransomware-detection framework that combines static Portable Executable (PE) analysis, dynamic API-call sequence modeling, multi-head self-attention based temporal learning, attention-based explainability, and safe File Integrity Behavioral Fingerprinting (FIBF). The proposed framework uses classical machine-learning models as static and dynamic baselines, while a Multi-Head Self-Attention Bidirectional LSTM (MHSA-BiLSTM) model is used as the primary temporal classifier for API-call sequences. The final MHSA-BiLSTM model achieved 0.9828 accuracy, 0.9521 balanced accuracy, 0.9844 malware recall, 0.9198 benign recall, 0.9922 ROC-AUC, 0.9998 PR-AUC, and 0.0156 false negative rate on the API-call test set. Attention-based analysis was used to interpret correct and incorrect predictions by highlighting influential API-call regions. In addition, a safe FIBF module was implemented using harmless dummy file-system activity to capture behavioral indicators such as burst modification, extension-changing rename activity, suspicious extension markers, and staging/deletion behavior. The FIBF pipeline was validated both on the host Windows environment and inside an isolated Ubuntu VirtualBox virtual machine, where the tuned threshold of 0.55 separated benign and suspicious activity windows in the controlled simulation. The results show that X-FIBF provides a reproducible, explainable, and ethically safe hybrid approach for ransomware behavior analysis and detection research.



\*\*Keywords—\*\* Ransomware detection, malware detection, API-call sequence, MHSA-BiLSTM, multi-head self-attention, explainable AI, file integrity monitoring, behavioral fingerprinting, FIBF.



\---



\# I. Introduction



Ransomware has become one of the most severe cybersecurity threats affecting individuals, enterprises, healthcare systems, educational institutions, and critical infrastructure. Unlike traditional malware that may focus on persistence, stealth, or data theft alone, ransomware directly targets data availability by modifying or encrypting victim files and demanding payment for recovery. Modern ransomware campaigns often include multiple stages, including initial execution, environment discovery, privilege abuse, file-system traversal, data staging, possible exfiltration, and encryption-oriented file modification. Because of this behavior, ransomware detection requires more than simple signature matching or static executable inspection.



Traditional ransomware detection approaches can be broadly divided into static analysis, dynamic analysis, and behavior-based monitoring. Static analysis examines executable-level features such as PE headers, section information, imports, resource metadata, and structural indicators. Static methods can be efficient and useful for early screening; however, they may fail when malware authors use packing, obfuscation, polymorphism, or code reuse. Dynamic analysis observes runtime behavior, including API-call sequences, file-system operations, registry activity, network communication, and process behavior. Dynamic methods can capture behavior more directly, but they often require careful sandboxing, safe execution design, and interpretable analysis.



Machine-learning and deep-learning methods have been widely explored for malware and ransomware detection. Classical models such as Random Forest, XGBoost, and LightGBM can perform well on structured static or dynamic features. However, flattened feature representations may fail to preserve temporal order in API-call sequences. Deep sequence models such as LSTM and BiLSTM are more suitable for temporal behavior because they can learn sequential dependencies. Nevertheless, deep-learning models are frequently criticized for limited interpretability, especially in security applications where analysts need to understand why an alert was produced.



Explainability is therefore essential for ransomware detection. In a real security setting, a detection system should not only predict whether a sample is malicious but should also provide supporting evidence. For temporal malware detection, this evidence may include important API-call positions, repeated suspicious token regions, or abnormal sequence patterns. For file-system behavior, the evidence may include rapid modification bursts, suspicious renaming, extension-changing behavior, file staging, or deletion activity. A hybrid system that combines prediction confidence with interpretable behavioral evidence can provide stronger support for analyst decision-making.



Another challenge in ransomware research is safe behavioral validation. Executing real ransomware is dangerous and requires strict containment. Many academic environments do not have access to professional malware sandboxes or safe malware-handling infrastructure. Therefore, a safe simulation-based behavioral validation layer can be valuable for studying ransomware-like file-system indicators without executing real malware. Such a simulation should not perform encryption, destructive operations, or exploit behavior. Instead, it should use harmless dummy file operations to validate whether file-integrity monitoring features can capture suspicious behavioral patterns.



To address these challenges, this study proposes \*\*X-FIBF\*\*, an explainable hybrid framework for ransomware and malware detection. The framework combines four main components. First, static PE feature-based machine-learning baselines are used to establish executable-level benchmark performance. Second, dynamic API-call sequence models are trained to capture temporal malware behavior. Third, a Multi-Head Self-Attention Bidirectional LSTM (MHSA-BiLSTM) model is used as the primary temporal detector, supported by attention-based explainability. Fourth, a safe File Integrity Behavioral Fingerprinting (FIBF) module is implemented to monitor harmless simulated file-system behavior and compute interpretable behavioral risk scores.



The main contributions of this study are as follows:



1\. A hybrid explainable ransomware-detection framework named X-FIBF is proposed, integrating static PE analysis, dynamic API-call sequence modeling, attention-based explainability, and file-integrity behavioral fingerprinting.



2\. A MHSA-BiLSTM temporal detection model is implemented for API-call sequence classification, achieving strong balanced accuracy, high malware recall, high PR-AUC, and low false negative rate.



3\. Attention-based explainability is used to analyze correct malware predictions, correct benign predictions, false positives, and false negatives by identifying influential API-call regions.



4\. Ablation, multi-seed stability, and advanced calibration experiments are conducted to evaluate model robustness, component contribution, probability reliability, and confidence-based error behavior.



5\. A safe FIBF simulation module is developed to capture interpretable file-system behavioral indicators such as event-rate bursts, repeated modifications, extension-changing rename operations, suspicious extension markers, and staging/deletion activity.



6\. The FIBF pipeline is validated both on the host Windows environment and inside an isolated Ubuntu VirtualBox virtual machine, demonstrating controlled reproducibility without executing real ransomware or destructive payloads.



The remainder of this paper is organized as follows. Section II reviews related work on ransomware detection, dynamic malware analysis, explainable AI, and behavioral fingerprinting. Section III presents the proposed X-FIBF methodology and experimental setup. Section IV discusses the experimental results, including baseline comparisons, MHSA-BiLSTM evaluation, ablation analysis, calibration, attention explainability, and FIBF host/VM validation. Section V presents the conclusion, limitations, and future research directions.



