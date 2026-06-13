\# P04 Notes: Ransomware Detection Using Machine Learning: A Review, Research Limitations and Future Directions



\## 1. Basic Information



\* Paper ID: P04

\* Title: Ransomware Detection Using Machine Learning: A Review, Research Limitations and Future Directions

\* Authors: Jamil Ispahany, Rafiqul Islam, Zahidul Islam, M. Arif Khan

\* Year: 2024

\* Venue: IEEE Access

\* Volume/Pages: Vol. 12, pp. 68785-68813

\* DOI: 10.1109/ACCESS.2024.3397921

\* Paper type: Review article

\* Research domain: Ransomware detection, machine learning, deep learning, early detection, practical deployment



\## 2. Main Objective



The paper reviews existing ransomware detection research that uses machine learning and deep learning. It focuses not only on detection performance but also on detection approaches, system design, limitations, and future research directions.



The paper is useful for FIBF because it emphasizes that many previous ransomware detection studies report good results but still lack practical real-world applicability, especially in early detection, real-time detection, and deployable system design.



\## 3. Main Problem Discussed



Ransomware attacks are increasing in both frequency and impact. Traditional security systems are not sufficient because ransomware variants evolve, evade static signatures, and can cause serious financial and operational loss. Machine learning has become a popular solution, but the paper argues that many ML-based studies still remain limited from a practical deployment perspective.



The key problem is not only how to classify ransomware accurately, but how to design detection systems that can work in realistic environments, detect early, reduce false alarms, and respond before severe damage occurs.



\## 4. Detection Approaches Discussed



The paper reviews ransomware detection systems from a machine learning perspective. Common approaches include:



\### 4.1 Static Analysis



Static analysis extracts features from files without executing them. Examples include binary metadata, opcode sequences, strings, permissions, and file headers.



Strength:



\* Safer because malware does not need to execute.

\* Fast for known malware-like patterns.



Limitation:



\* Weak against obfuscation, packing, polymorphism, and metamorphism.



\### 4.2 Dynamic Analysis



Dynamic analysis executes samples in a controlled environment and observes runtime behavior.



Common behaviors:



\* file modification,

\* registry changes,

\* API calls,

\* process behavior,

\* encryption behavior,

\* network activity.



Strength:



\* Better against obfuscated ransomware.

\* Captures real behavior.



Limitation:



\* Requires sandbox or monitored environment.

\* Malware may detect sandbox and hide behavior.



\### 4.3 Hybrid Analysis



Hybrid analysis combines static and dynamic features.



Strength:



\* More complete representation.

\* Can improve robustness.



Limitation:



\* Higher computational cost.

\* More complex implementation.



\### 4.4 Machine Learning Classification



The paper discusses the use of ML classifiers such as:



\* Decision Tree,

\* Random Forest,

\* Support Vector Machine,

\* Naive Bayes,

\* K-Nearest Neighbor,

\* Logistic Regression,

\* Gradient Boosting,

\* XGBoost,

\* ensemble learning.



\### 4.5 Deep Learning



Deep learning approaches include:



\* CNN,

\* RNN,

\* LSTM,

\* GRU,

\* Autoencoder,

\* hybrid deep learning models.



Deep learning can capture complex patterns but requires more data, more computation, and careful validation.



\## 5. Common Features Used in ML-Based Ransomware Detection



The review highlights that feature selection and feature engineering are central to ML-based ransomware detection.



Important feature categories include:



\### File System Features



\* file creation,

\* file deletion,

\* file rename,

\* file write frequency,

\* file extension changes,

\* mass file access,

\* file modification burst.



\### Entropy Features



\* file entropy,

\* entropy increase after write,

\* high-entropy encrypted output,

\* entropy change rate.



\### API Call Features



\* file I/O API calls,

\* cryptographic API calls,

\* registry API calls,

\* memory API calls,

\* process API calls.



\### Registry Features



\* autorun key modification,

\* persistence-related registry changes,

\* recovery-disabling registry changes.



\### Process and Resource Features



\* CPU usage,

\* memory usage,

\* process creation,

\* child process behavior,

\* system resource spikes.



\### Network Features



\* outbound connections,

\* unusual upload traffic,

\* command-and-control communication,

\* unknown IP/domain communication.



\## 6. Datasets and Practical Issues



The paper notes that ransomware detection studies commonly suffer from dataset-related issues:



1\. Small datasets.

2\. Old ransomware families.

3\. Lack of benign diversity.

4\. Unrealistic laboratory settings.

5\. Unclear preprocessing details.

6\. Lack of standard benchmarks.

7\. Limited evaluation on unseen ransomware families.

8\. Dataset imbalance.

9\. Limited real-time logs.

10\. Difficulty comparing results across papers.



For FIBF, this is important because we must clearly document our dataset, preprocessing, feature extraction, and evaluation protocol.



\## 7. Evaluation Metrics



The paper discusses common evaluation metrics such as:



\* accuracy,

\* precision,

\* recall,

\* F1-score,

\* false positive rate,

\* false negative rate,

\* detection time,

\* computational overhead.



For FIBF, standard metrics are not enough. We should add more practical metrics:



\* Pre-Encryption Detection Rate,

\* Time-to-Detection,

\* Exfiltration Detection Rate,

\* Exfiltration Block Rate,

\* Decision Latency,

\* False Positive Rate under benign high-I/O workloads,

\* Unseen-family generalization score.



\## 8. Strengths of the Paper



1\. It is a recent IEEE Access review paper.

2\. It focuses specifically on machine learning-based ransomware detection.

3\. It discusses detection approaches and system design, not only algorithms.

4\. It highlights research limitations and future directions.

5\. It supports our claim that practical real-world ransomware detection remains an open challenge.

6\. It is useful for building the motivation and literature review section of FIBF.

7\. It emphasizes the need for early and real-time detection.



\## 9. Limitations of the Paper



1\. It is a review paper, not an implementation paper.

2\. It does not propose a complete new detection architecture.

3\. It does not experimentally evaluate pre-encryption ransomware staging.

4\. It does not provide a unified solution combining file integrity, temporal behavior, RL response, and XAI.

5\. It does not solve the dataset standardization problem.

6\. It does not deeply address exfiltration-before-encryption detection.

7\. It does not provide implementation-level guidance for real-time containment.



\## 10. Research Gaps Useful for FIBF



This paper supports several gaps that FIBF can target.



\### Gap 1: Practical Real-World Deployment



Many existing ransomware detection models perform well in controlled datasets but are not evaluated in realistic operational settings.



\### Gap 2: Early Detection



Most detection systems focus on identifying ransomware after malicious behavior becomes obvious. FIBF should detect suspicious staging behavior before encryption starts.



\### Gap 3: Real-Time Detection



Many studies report accuracy but do not measure detection latency or response time. FIBF should evaluate decision latency and containment delay.



\### Gap 4: Feature-Level Robustness



Many systems rely heavily on a single type of feature, such as entropy or API calls. FIBF should combine file integrity, file behavior, entropy, process, registry, and network features.



\### Gap 5: Explainability



ML and DL models are often black boxes. FIBF should provide SHAP and attention-based explanations so analysts can understand automated decisions.



\### Gap 6: Generalization



Existing systems often lack strong testing against unseen ransomware families. FIBF should include family-wise or unseen-family evaluation if dataset allows.



\## 11. How This Paper Helps Our FIBF Research



This paper helps FIBF by validating our research direction. It shows that the field needs more practical, real-time, and early ransomware detection systems. It also helps us avoid weak research design by warning us about common problems such as small datasets, unclear preprocessing, unrealistic evaluation, and accuracy-only reporting.



FIBF can be positioned as a response to these limitations. Instead of only building another binary classifier, FIBF aims to build a layered framework that combines:



\* file integrity monitoring,

\* behavioral feature extraction,

\* temporal staging detection,

\* reinforcement learning-based response,

\* explainable decision support.



\## 12. Possible Use in Our Paper



\### Introduction



Use this paper to justify why ransomware detection remains difficult and why ML-based systems are still not fully practical.



\### Related Work



Use this paper to organize existing ML ransomware detection studies and discuss static, dynamic, hybrid, ML, and DL approaches.



\### Gap Analysis



Use this paper to support gaps in:



\* real-time detection,

\* early detection,

\* real-world deployment,

\* dataset limitations,

\* generalization,

\* explainability.



\### Methodology



Use its discussion of features to justify our feature categories:



\* file system,

\* entropy,

\* registry,

\* process,

\* network,

\* API/system behavior.



\### Evaluation



Use its limitations to justify our evaluation design:



\* baseline comparison,

\* latency,

\* false positive rate,

\* ablation,

\* unseen-family testing,

\* pre-encryption detection metrics.



\## 13. Key Takeaway



The key takeaway is that machine learning has improved ransomware detection, but the field still lacks practical, explainable, early, and real-time systems. FIBF should not be presented as just another ML classifier. It should be framed as a practical multi-layer defense framework designed to detect ransomware before encryption and support explainable automated response.



