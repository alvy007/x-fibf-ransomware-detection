\## Related Work and Research Gap



\### 1. Overview



Ransomware and malware detection have been widely investigated using static analysis, dynamic analysis, machine learning, deep learning, reinforcement learning, and explainable artificial intelligence. The reviewed literature shows that ransomware detection is no longer limited to signature matching. Modern approaches attempt to detect malicious behavior from executable structure, API-call traces, system logs, file-system activity, registry modification, entropy variation, and network behavior.



However, the literature also reveals several unresolved challenges. Many existing methods achieve high accuracy but do not sufficiently address class imbalance, false positive reduction, early-stage detection, explainability, and response-aware decision-making. The proposed FIBF-inspired framework was developed by studying these gaps and combining useful ideas from prior works such as attention-based ransomware detection, dynamic behavioral analysis, reinforcement learning-based response, uncertainty-aware early detection, and explainable AI.



\### 2. Static Malware Detection and Its Limitation



Static malware detection analyzes executable files without executing them. It usually extracts PE-header features, section metadata, imported libraries, DLL characteristics, resource size, opcode patterns, entropy, strings, and other structural properties. Static analysis is efficient and can be used for large-scale scanning.



The machine learning review in \[P04] shows that classical machine learning methods such as Random Forest, Support Vector Machine, XGBoost, and other classifiers have been widely applied to ransomware and malware detection. These methods can achieve strong performance when discriminative static features are available. Similarly, the survey in \[P03] reports that static-analysis-based approaches remain useful for detecting known malware families and executable-level suspicious patterns.



However, static analysis has important limitations. Malware authors can apply packing, obfuscation, polymorphism, code transformation, and metadata manipulation to bypass static detectors. More importantly, static executable features cannot fully represent runtime ransomware behavior such as file enumeration, encryption preparation, suspicious write operations, registry modification, process interaction, or exfiltration-related activity.



This limitation motivated the first experimental stage of the present work. A static PE-feature dataset was used to establish baseline classification performance using Logistic Regression, Random Forest, XGBoost, and LightGBM. Although the static baseline achieved high performance, it was treated only as a baseline layer because ransomware behavior is fundamentally temporal and runtime-dependent.



\### 3. Dynamic Analysis and Behavioral Malware Detection



Dynamic analysis observes the behavior of a program during execution. It can capture API calls, file operations, registry activity, process creation, memory behavior, network communication, and system-resource usage. Compared with static analysis, dynamic analysis is more suitable for identifying ransomware-like runtime behavior.



The dynamic ransomware analysis study in \[P05] emphasizes that ransomware detection can benefit from runtime behavioral features such as file-system operations, registry modification, API calls, and system-level activity. The survey in \[P03] also identifies behavioral analysis as an important direction because ransomware often performs a sequence of suspicious operations before or during encryption.



Despite its advantages, dynamic analysis introduces several challenges. Runtime logs can be noisy and high-dimensional. Benign applications may also generate frequent file or API operations, causing false positives. Furthermore, dynamic malware datasets are often highly imbalanced, where malware samples significantly outnumber benign samples or vice versa. Therefore, accuracy alone may not represent true detection quality.



The present work addresses this issue by using a dynamic API-call sequence dataset and evaluating models using balanced accuracy, malware recall, benign recall, false positive rate, false negative rate, ROC-AUC, and Matthews Correlation Coefficient. This evaluation strategy was selected because it better reflects detection performance under class imbalance.



\### 4. Attention-Based Deep Learning for Ransomware Detection



Deep learning has become an important direction in ransomware and malware detection. Recurrent neural networks, LSTM, GRU, CNN-LSTM, transformer-based models, and attention-based models have been used to learn malicious behavior from opcode sequences, API-call traces, and runtime logs.



The MHARNN-EGTOCRD model in \[P01] is particularly relevant to this work because it uses a multi-head attention-based recurrent neural network for ransomware detection. That study demonstrates that attention-enhanced recurrent learning can improve ransomware classification by focusing on important behavioral or feature-level patterns. The work in \[P01] supports the idea that attention mechanisms are useful for improving deep ransomware detection.



However, \[P01] also has limitations when considered from a broader practical detection perspective. The reported dataset is relatively small, and the work does not directly address ransomware pre-encryption staging, exfiltration-related behavior, response-aware decision-making, or detailed false positive and false negative interpretation. The model also focuses mainly on detection performance rather than building a complete explainable behavioral pipeline.



This limitation directly influenced the design of the proposed MHSA-BiLSTM module. In the present work, a standard BiLSTM was first implemented to learn sequential API-call behavior. Then, a multi-head self-attention layer was added after the BiLSTM output to help the model focus on informative API-call positions. Unlike a plain recurrent model, the MHSA-BiLSTM can highlight different important regions of the sequence and improve interpretability through attention visualization.



\### 5. Reinforcement Learning-Based Ransomware Response



Ransomware defense is not only a classification problem; it is also a response decision problem. A detection system must decide whether to allow, alert, isolate, block, or terminate suspicious behavior. False positives and false negatives have different operational costs. Therefore, adaptive and cost-sensitive response mechanisms are important.



The reinforcement learning-based ransomware detection work in \[P02] applies a DQN-based approach for ransomware detection and response. That study shows that reinforcement learning can be used to learn defensive actions based on observed behavioral states. This is important because it moves ransomware defense beyond simple binary classification.



However, RL-based ransomware detection also has limitations. In many cases, the state representation is relatively simple, and the system may not use rich temporal sequence modeling. In addition, reinforcement learning decisions are often difficult to interpret unless supported by explainability mechanisms. Therefore, although \[P02] provides a useful response-learning direction, it does not fully solve the problem of explainable temporal behavioral detection.



The present work does not yet implement the full DQN response layer, but it builds the required foundation. The MHSA-BiLSTM model can generate temporal risk scores, and attention visualization can provide interpretable evidence. In future work, these outputs can be integrated into a cost-sensitive DQN response layer where actions such as allow, alert, isolate, or block are selected based on model confidence, behavioral severity, and response cost.



\### 6. Uncertainty-Aware and Early Detection Research



Early ransomware detection is important because action taken after encryption may be too late. The uncertainty-aware early ransomware detection study in \[P06] highlights that accuracy alone is insufficient for practical ransomware defense. A model should also consider confidence, uncertainty, and safe decision-making when detecting suspicious behavior.



This idea is important for the proposed framework. A ransomware defense system should not simply output a class label; it should also provide confidence, risk evidence, and interpretable behavioral indicators. If a model is uncertain, the system may choose a less destructive response such as alerting or monitoring instead of immediate termination.



The present work incorporates this idea indirectly by reporting metrics beyond accuracy and by analyzing model errors. The attention explainability results show how false positives and false negatives can be investigated. Future work can extend this direction by adding explicit uncertainty estimation and confidence-aware response selection.



\### 7. Explainable AI in Malware and Ransomware Detection



Explainability is essential in cybersecurity because analysts need to understand why a sample or behavior was classified as malicious. Black-box models may achieve high accuracy, but without explanation they are difficult to trust in real-world security operations.



The reviewed studies and surveys \[P03], \[P04], and \[P06] indicate that explainability is an important open challenge in malware and ransomware detection. Static machine learning models can be interpreted using feature importance and SHAP, while sequence models can be partially interpreted using attention visualization or attribution methods.



In the present work, explainability was applied in two stages. First, feature importance and SHAP analysis were applied to the static PE-feature baseline. This identified important structural features such as `DllCharacteristics`, `ResourceSize`, `Machine`, `DebugSize`, `MajorOSVersion`, and `NumberOfSections`. Second, attention-based explainability was applied to the MHSA-BiLSTM model. Attention line plots and heatmaps were generated for correctly classified malware, correctly classified benign samples, false positives, and false negatives.



This approach strengthens the proposed framework because it does not only report model performance. It also provides interpretable evidence about which API-call positions influenced model decisions.



\### 8. Research Gap Identified from the Literature



From the reviewed papers, the following major research gaps were identified.



First, static detection methods reviewed in \[P03] and \[P04] can achieve strong classification results, but they do not capture runtime behavioral sequences. This makes them less suitable for detecting ransomware staging behavior before encryption.



Second, dynamic-analysis studies such as \[P05] show that runtime behavior is important, but dynamic logs are noisy, imbalanced, and difficult to interpret. Many works do not sufficiently analyze false positives, benign recall, or false negatives.



Third, attention-based ransomware detection such as \[P01] demonstrates strong deep learning performance, but it does not fully connect attention modeling with false positive analysis, false negative analysis, and explainable behavioral interpretation.



Fourth, reinforcement learning-based ransomware detection such as \[P02] introduces adaptive response, but it requires stronger temporal behavioral representation and more interpretable decision evidence.



Fifth, uncertainty-aware detection work such as \[P06] shows that confidence and uncertainty are important, but many detection pipelines still report accuracy without sufficient decision reliability analysis.



Sixth, many existing ransomware detection studies focus on final classification rather than a complete pipeline that includes baseline comparison, temporal modeling, false positive reduction, explainability, and future response integration.



These gaps motivated the proposed FIBF-inspired framework.



\### 9. How the Proposed Idea Emerged from the Related Work



The idea of the present work emerged by combining the strengths and limitations of the reviewed studies.



The surveys in \[P03] and \[P04] show that static and machine learning-based ransomware detection methods are useful but incomplete. This motivated the use of a static PE-feature baseline only as a starting point, not as the final solution.



The dynamic analysis study in \[P05] shows that runtime behavior is essential for ransomware detection. This motivated the use of API-call sequence data as a behavioral representation.



The MHARNN-EGTOCRD study in \[P01] shows that attention-enhanced recurrent learning can improve ransomware detection. This motivated the design of the MHSA-BiLSTM temporal model.



The RL-DQN ransomware detection study in \[P02] shows that response-aware learning is important. This motivated the future extension of the framework toward a DQN-based response layer.



The uncertainty-aware early detection study in \[P06] shows that accuracy alone is not sufficient. This motivated the use of balanced accuracy, FPR, FNR, MCC, ROC-AUC, and error-based explainability.



Therefore, the proposed framework was developed from the following reasoning:



\* Static features are useful for baseline detection but insufficient for runtime ransomware behavior.

\* Dynamic API-call sequences provide richer behavioral evidence.

\* BiLSTM can learn temporal order from API-call sequences.

\* Multi-head self-attention can focus on important sequence positions.

\* Attention visualization can explain correct and incorrect predictions.

\* Future DQN response can use temporal risk scores and explanation evidence for cost-sensitive defense.



Thus, the proposed work is not an isolated model. It is a structured response to the limitations identified in the reviewed literature.



\### 10. Contribution of the Present Work



The present work contributes to ransomware and malware detection research in several ways.



First, it implements a complete experimental pipeline that begins with static PE-feature baselines and then progresses to dynamic API-call sequence modeling. This makes the study more comprehensive than using only static features or only one classifier.



Second, it compares classical machine learning models, threshold-tuned models, BiLSTM, and MHSA-BiLSTM under the same evaluation framework. This allows a clear comparison between non-temporal and temporal approaches.



Third, it emphasizes balanced evaluation metrics instead of only accuracy. This is important because the dynamic API-call dataset is highly imbalanced. The study reports balanced accuracy, malware recall, benign recall, FPR, FNR, MCC, and ROC-AUC.



Fourth, the proposed MHSA-BiLSTM model achieved the best balanced detection performance on the API-call sequence dataset. It achieved 95.11% balanced accuracy, 98.24% malware recall, 91.98% benign recall, 8.02% false positive rate, 1.76% false negative rate, and 98.92% ROC-AUC.



Fifth, attention-based explainability was used to analyze model decisions. The analysis showed that the model focuses on specific API-call positions and repeated token patterns. It also helped explain false positive and false negative cases.



Finally, the framework provides a foundation for future ransomware-specific FIBF development. With ransomware-specific sandbox logs or VM-generated behavioral traces, the same framework can be extended toward pre-encryption staging detection, exfiltration detection, file integrity monitoring, and DQN-based response optimization.



\### 11. Positioning of This Study



Compared with static-only ransomware detection methods, this study includes temporal behavioral sequence modeling. Compared with plain LSTM-based models, it adds multi-head self-attention to improve sequence focus and detection balance. Compared with black-box deep learning methods, it includes attention-based explainability. Compared with response-oriented RL methods, it provides a stronger temporal detection layer that can later support response decisions.



Therefore, the main contribution of this work is the integration of temporal behavioral modeling and explainability within a FIBF-inspired malware/ransomware detection pipeline.



The current implementation should be positioned as a behavioral malware detection prototype with ransomware-specific extension potential. It does not claim to fully solve real-world ransomware detection. Instead, it demonstrates that attention-enhanced temporal modeling can improve balanced detection performance and provide interpretable evidence from dynamic API-call behavior.



\### 12. Summary



The reviewed literature shows that ransomware detection research has advanced significantly, but important gaps remain in early behavioral detection, false positive reduction, explainability, and response-aware design. The proposed FIBF-inspired framework addresses these gaps by combining static baseline analysis, dynamic API-call sequence modeling, MHSA-BiLSTM temporal detection, and attention-based explainability.



The related work directly supports the central idea of this study: effective ransomware and malware detection should not rely only on static signatures or isolated features. It should learn temporal behavior, evaluate performance under class imbalance, reduce false positives, and provide interpretable evidence for security analysts.



