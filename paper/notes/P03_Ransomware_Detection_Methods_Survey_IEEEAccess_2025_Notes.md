\# P03 Notes: A Survey of Ransomware Detection Methods



\## 1. Basic Information



\* Paper ID: P03

\* Title: A Survey of Ransomware Detection Methods

\* Year: 2025

\* Venue: IEEE Access

\* DOI: 10.1109/ACCESS.2025.3556187

\* Paper type: Survey article

\* Research domain: Ransomware detection, malware defense, cybersecurity, taxonomy, detection methods



\## 2. Main Objective



The main objective of this paper is to provide a systematic survey of ransomware detection methods. The paper reviews existing ransomware detection approaches, organizes them into major categories, compares their strengths and limitations, and identifies open research challenges for future ransomware defense systems.



For our FIBF project, this paper is important because it helps us understand the full research landscape before implementing our own system.



\## 3. Main Problem Discussed



Ransomware continues to evolve from simple encryption-based malware into more advanced and adaptive attacks. Modern ransomware may use polymorphism, evasion, stealth behavior, living-off-the-land techniques, and multi-stage attack chains. Traditional signature-based approaches are no longer enough because attackers can modify code structure and evade known signatures.



The survey highlights that effective ransomware detection requires more dynamic and intelligent approaches, especially behavior-based, machine learning-based, deep learning-based, and hybrid approaches.



\## 4. Detection Categories Discussed



The paper organizes ransomware detection methods into broad categories. These categories are useful for structuring our related work section.



\### 4.1 Signature-Based Detection



Signature-based detection identifies ransomware using known byte patterns, hashes, rules, or malware signatures. It is fast and computationally efficient but performs poorly against unknown, obfuscated, polymorphic, and zero-day ransomware.



\### 4.2 Behavior-Based Detection



Behavior-based detection monitors runtime activities such as file access, file modification, registry modification, process creation, encryption behavior, and network communication. This method is more suitable for unknown ransomware because ransomware behavior often remains similar even when code changes.



\### 4.3 Machine Learning-Based Detection



Machine learning approaches use extracted features from ransomware samples or runtime behavior and train classifiers such as Random Forest, SVM, Decision Tree, XGBoost, KNN, or ensemble models. These methods can improve generalization but depend heavily on dataset quality and feature engineering.



\### 4.4 Deep Learning-Based Detection



Deep learning approaches use models such as CNN, RNN, LSTM, GRU, autoencoders, and attention-based models. These methods can learn complex patterns from high-dimensional data, but they usually require larger datasets, more computation, and careful validation.



\### 4.5 Hybrid Detection



Hybrid methods combine static analysis, dynamic behavior, machine learning, deep learning, and sometimes rule-based methods. These systems can be more robust but may become complex and computationally expensive.



\## 5. Common Features Mentioned in Ransomware Detection



The survey is useful because it helps identify common feature types used in the field. These features can guide our implementation.



\### File System Features



\* file read count,

\* file write count,

\* file rename count,

\* file delete count,

\* file extension change,

\* file modification rate,

\* directory traversal behavior,

\* mass document access,

\* rapid modification of user files.



\### Entropy Features



\* file entropy,

\* entropy change before and after write,

\* high entropy output files,

\* encryption-like behavior.



\### API/System Call Features



\* file I/O API calls,

\* cryptographic API usage,

\* process manipulation API calls,

\* registry access API calls,

\* suspicious command execution.



\### Registry Features



\* registry key creation,

\* registry key modification,

\* persistence-related registry changes,

\* autorun entry manipulation.



\### Process and Resource Features



\* CPU spike,

\* memory usage,

\* process creation rate,

\* child process count,

\* unusual system resource consumption.



\### Network Features



\* outbound connection count,

\* command-and-control communication,

\* unusual upload traffic,

\* communication with unknown endpoints,

\* suspicious protocol or port usage.



\## 6. Datasets and Benchmarking Issues



The survey indicates that ransomware detection research often suffers from dataset limitations. Common problems include:



1\. Lack of standardized benchmark datasets.

2\. Small datasets used in many studies.

3\. Dataset imbalance between ransomware and benign samples.

4\. Lack of realistic enterprise behavior.

5\. Limited family-wise generalization testing.

6\. Insufficient evaluation on zero-day or unseen ransomware families.

7\. Incomplete reporting of dataset sources and preprocessing steps.



For FIBF, this means we must be careful. We should not only report high accuracy. We must clearly explain:



\* dataset source,

\* sample size,

\* feature extraction process,

\* train/test split,

\* family-wise testing if possible,

\* baseline comparison,

\* limitations.



\## 7. Common Evaluation Metrics



The survey shows that ransomware detection papers commonly use:



\* accuracy,

\* precision,

\* recall,

\* F1-score,

\* false positive rate,

\* false negative rate,

\* ROC-AUC,

\* detection time,

\* latency,

\* computational overhead.



For our FIBF work, we should go beyond these standard metrics and add ransomware-specific metrics:



\* Pre-Encryption Detection Rate,

\* Time-to-Detection,

\* Exfiltration Detection Rate,

\* Exfiltration Block Rate,

\* Decision Latency,

\* False Positive Rate under benign high-I/O workloads,

\* Family-wise generalization score.



\## 8. Strengths of the Survey



1\. It provides a broad overview of ransomware detection research.

2\. It categorizes the field into major detection approaches.

3\. It helps identify common datasets, features, and evaluation methods.

4\. It highlights limitations in existing research.

5\. It is useful for building a strong related work section.

6\. It provides justification for why a hybrid and proactive framework is needed.



\## 9. Limitations of the Survey



1\. It does not implement a new ransomware detection system.

2\. It mostly reviews existing methods rather than validating them experimentally.

3\. It does not solve the problem of standardized benchmarking.

4\. It does not provide a complete solution for pre-encryption exfiltration detection.

5\. It does not provide an explainable automated response framework.

6\. It does not deeply address agentic AI-based ransomware defense.

7\. It does not present a unified file integrity + temporal detection + DQN response architecture.



\## 10. Research Gaps Useful for FIBF



This survey strongly supports the need for FIBF because it shows that existing research is fragmented. The important gaps are:



\### Gap 1: Pre-Encryption Detection



Many models detect ransomware during or after encryption behavior appears. FIBF should focus on detecting suspicious staging behavior before encryption starts.



\### Gap 2: Exfiltration Detection



Modern ransomware uses dual extortion. Data may be stolen before encryption. Existing detection models often focus on encryption behavior and do not adequately detect exfiltration-like behavior.



\### Gap 3: Explainability



Many ML/DL models act as black boxes. Security analysts need to know why the system blocks a process. FIBF should provide SHAP and attention-based explanations.



\### Gap 4: Unified Multi-Layer Defense



Existing works usually focus on one layer: static analysis, dynamic behavior, ML classification, or deep learning. FIBF can contribute by combining file integrity monitoring, temporal staging detection, and DQN-based response.



\### Gap 5: Real-Time Response



Many papers report accuracy but do not evaluate response latency or real-time containment. FIBF should measure decision latency and action time.



\### Gap 6: Generalization



Models often perform well on known datasets but are not tested against unseen ransomware families. FIBF should include unseen-family or leave-one-family-out evaluation if dataset allows.



\## 11. How This Paper Helps Our FIBF Research



This paper helps FIBF in three major ways.



First, it provides the taxonomy we can use in the related work section. We can organize previous studies into signature-based, behavior-based, ML-based, DL-based, and hybrid approaches.



Second, it helps justify our novelty. Since existing approaches are fragmented, we can argue that a unified framework combining file integrity monitoring, behavioral fingerprinting, temporal detection, reinforcement learning, and explainability is needed.



Third, it gives us guidance for experiment design. We should not only report accuracy. We should report false positive rate, latency, generalization, and ransomware-stage-specific performance.



\## 12. Possible Use in Our Paper



\### Related Work Section



Use this survey to introduce the overall ransomware detection landscape and classify existing methods.



\### Gap Analysis Section



Use it to support the claim that current research still lacks unified, explainable, real-time, pre-encryption ransomware defense.



\### Methodology Section



Use the feature categories from the survey to justify our feature design:



\* file behavior,

\* entropy,

\* registry,

\* process,

\* network,

\* API/system behavior.



\### Evaluation Section



Use the survey’s benchmarking limitations to justify why our work includes:



\* baseline comparison,

\* latency measurement,

\* ablation study,

\* pre-encryption detection metrics,

\* exfiltration detection metrics.



\## 13. Key Takeaway



The key takeaway is that ransomware detection research has advanced from signature-based methods to behavior-based, machine learning, and deep learning approaches. However, the field still lacks a unified, explainable, real-time system that can detect ransomware before encryption and respond automatically. This gap directly motivates the FIBF framework.



