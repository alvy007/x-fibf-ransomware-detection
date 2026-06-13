\# P05 Notes: Ransomware Detection Using the Dynamic Analysis and Machine Learning



\## 1. Basic Information



\* Paper ID: P05

\* Title: Ransomware Detection Using the Dynamic Analysis and Machine Learning: A Survey and Research Directions

\* Authors: Umara Urooj, Bander Ali Saleh Al-Rimy, Anazida Zainal, F. A. Ghaleb, M. A. Rassam

\* Year: 2022

\* Venue: Applied Sciences

\* Volume/Issue: 12(1)

\* Article Number: 172

\* DOI: 10.3390/app12010172

\* Paper type: Survey article

\* Research domain: Ransomware detection, dynamic analysis, machine learning, deep learning, hybrid detection



\## 2. Main Objective



The main objective of this paper is to survey ransomware detection studies that rely on dynamic analysis and machine learning. The paper focuses on how ransomware behavior can be observed during execution and how machine learning or deep learning methods can classify ransomware based on those runtime behaviors.



For FIBF, this paper is useful because our framework depends heavily on runtime behavioral monitoring, including file activity, entropy change, registry behavior, process behavior, and network behavior.



\## 3. Main Problem Discussed



Traditional static ransomware detection methods are weak against modern ransomware because attackers can use code obfuscation, packing, polymorphism, and evasion techniques. Static signatures may fail when ransomware changes its code structure.



Dynamic analysis addresses this issue by executing or monitoring software behavior in a controlled environment. Ransomware often shows detectable runtime patterns even when its code structure changes. These patterns include mass file modification, encryption-like behavior, suspicious API calls, registry changes, and network communication.



\## 4. Detection Approaches Discussed



The paper reviews ransomware detection methods that use:



\### 4.1 Dynamic Analysis



Dynamic analysis observes malware behavior during execution. It can capture:



\* file system operations,

\* registry operations,

\* API calls,

\* process behavior,

\* memory behavior,

\* network communication,

\* encryption-related behavior.



\### 4.2 Machine Learning-Based Detection



Machine learning classifiers are used to classify ransomware and benign behavior based on extracted dynamic features. Common models include:



\* Decision Tree,

\* Random Forest,

\* Support Vector Machine,

\* Naive Bayes,

\* K-Nearest Neighbor,

\* ensemble methods.



\### 4.3 Deep Learning-Based Detection



Deep learning models can learn complex behavior patterns from dynamic traces. Common models include:



\* CNN,

\* RNN,

\* LSTM,

\* autoencoder,

\* hybrid deep learning architectures.



\### 4.4 Hybrid Detection



Hybrid approaches combine multiple analysis and learning methods, such as static + dynamic features or ML + DL models, to improve robustness.



\## 5. Common Dynamic Features



This paper is important for our implementation because it helps define what features should be extracted from system behavior.



\### File System Features



\* file creation,

\* file deletion,

\* file rename,

\* file write frequency,

\* directory traversal,

\* rapid modification of multiple files,

\* mass access to user documents.



\### Entropy Features



\* file entropy,

\* entropy increase after modification,

\* high entropy output files,

\* encryption-like content transformation.



\### Registry Features



\* registry key creation,

\* registry modification,

\* autorun key changes,

\* persistence-related registry behavior.



\### API Call Features



\* file I/O API calls,

\* cryptographic API calls,

\* memory-related API calls,

\* registry API calls,

\* process manipulation calls.



\### Process and Resource Features



\* CPU usage spikes,

\* memory usage,

\* child process creation,

\* unusual process execution sequence.



\### Network Features



\* command-and-control communication,

\* unknown external connections,

\* suspicious upload behavior,

\* unusual ports or protocols.



\## 6. Dataset and Environment Issues



The paper highlights that dynamic-analysis ransomware research often uses sandbox or controlled execution environments. This is useful but has limitations.



Common issues include:



1\. Malware may detect sandbox environments.

2\. Some ransomware may delay execution to avoid detection.

3\. Dynamic analysis can be computationally expensive.

4\. Datasets may be small or outdated.

5\. Results may not generalize to real enterprise systems.

6\. Benign workload diversity is often limited.

7\. Ransomware families may not be sufficiently diverse.

8\. Feature extraction settings differ across studies, making comparison difficult.



\## 7. Evaluation Metrics



The paper discusses ransomware detection studies that commonly evaluate:



\* accuracy,

\* precision,

\* recall,

\* F1-score,

\* false positive rate,

\* false negative rate,

\* detection rate,

\* detection time,

\* computational overhead.



For FIBF, these metrics are useful but not enough. We should add:



\* Pre-Encryption Detection Rate,

\* Time-to-Detection,

\* Exfiltration Detection Rate,

\* Exfiltration Block Rate,

\* Decision Latency,

\* Benign high-I/O false positive rate,

\* Family-wise generalization.



\## 8. Strengths of the Paper



1\. It focuses specifically on dynamic analysis, which is central to ransomware behavior detection.

2\. It explains why static detection is insufficient against obfuscation and polymorphism.

3\. It reviews ML, DL, and hybrid methods.

4\. It provides useful feature categories for implementation.

5\. It helps justify the use of runtime behavioral monitoring.

6\. It discusses future directions for ransomware detection research.

7\. It is helpful for building the feature extraction section of FIBF.



\## 9. Limitations of the Paper



1\. It is a survey paper, not a new implementation.

2\. It focuses mainly on studies from 2019 to 2021, so some recent ransomware trends are not covered.

3\. It does not propose a unified real-time defense framework.

4\. It does not deeply address data exfiltration before encryption.

5\. It does not include reinforcement learning-based response.

6\. It does not provide explainable decision-making for security analysts.

7\. It does not solve the dataset standardization problem.

8\. It does not evaluate multi-stage ransomware detection.



\## 10. Research Gaps Useful for FIBF



This paper supports multiple FIBF research gaps.



\### Gap 1: Need for Dynamic Behavior Monitoring



Ransomware should be detected through runtime behavior, not only static signatures. FIBF addresses this through behavioral fingerprints and temporal monitoring.



\### Gap 2: Need for Early Detection



Dynamic analysis can detect ransomware behavior early, but many existing works still detect encryption-stage behavior. FIBF should target pre-encryption staging behavior.



\### Gap 3: Need for Hybrid Features



Single-feature detection is fragile. FIBF should combine file integrity, entropy, process, registry, API, and network features.



\### Gap 4: Need for Real-Time Deployment



Dynamic analysis can be slow. FIBF should design lightweight feature extraction and measure decision latency.



\### Gap 5: Need for Explainability



ML/DL ransomware detectors need explainable outputs. FIBF should include SHAP and attention-based explanations.



\### Gap 6: Need for Exfiltration-Aware Detection



Modern ransomware may steal data before encryption. This paper supports dynamic monitoring but does not fully solve exfiltration-aware detection. FIBF can extend this direction.



\## 11. How This Paper Helps Our FIBF Research



This paper helps FIBF by providing the theoretical foundation for dynamic feature extraction. It confirms that runtime behavior is essential for detecting modern ransomware. The feature categories discussed in the paper can guide our first implementation stage.



FIBF can improve on the surveyed works by using dynamic features not only for binary detection, but for multi-layer decision-making:



1\. file integrity monitoring,

2\. temporal staging detection,

3\. exfiltration-aware behavior analysis,

4\. DQN-based response,

5\. explainable output generation.



\## 12. Possible Use in Our Paper



\### Related Work



Use this paper to explain dynamic-analysis-based ransomware detection and its advantages over static signature-based methods.



\### Feature Engineering



Use it to justify our runtime feature categories:



\* file system,

\* entropy,

\* registry,

\* API,

\* process,

\* network.



\### Gap Analysis



Use it to show that dynamic analysis is useful but incomplete without:



\* real-time response,

\* exfiltration detection,

\* explainability,

\* multi-layer integration.



\### Methodology



Use it to motivate our Layer 1 and Layer 2 feature extraction pipeline.



\## 13. Key Takeaway



The key takeaway is that dynamic analysis is more suitable than static signatures for detecting modern ransomware behavior, but dynamic analysis alone is not enough. A practical ransomware defense system must combine dynamic behavioral monitoring with early-stage detection, explainable decisions, and automated response. This directly supports the FIBF framework.



