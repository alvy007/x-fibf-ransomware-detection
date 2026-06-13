\## Conclusion and Future Work



\### 1. Conclusion



This study presented an implementation-based explainable behavioral malware detection framework inspired by File Integrity Behavioral Fingerprinting (FIBF). The main objective was to investigate whether temporal behavioral modeling can improve malware detection beyond static executable-feature classification and whether attention-based explainability can provide useful interpretation of model decisions.



The work was conducted in two major experimental stages. First, a static Portable Executable (PE) feature dataset was used to establish baseline performance using classical machine learning models, including Logistic Regression, Random Forest, XGBoost, and LightGBM. The static baseline achieved high classification performance, showing that PE structural features contain useful discriminative information. However, static features alone cannot fully represent runtime ransomware behavior such as file enumeration, encryption preparation, registry modification, process activity, or exfiltration-related behavior.



Second, a dynamic API-call sequence dataset was used to evaluate temporal behavioral detection. Classical machine learning models, threshold-tuned models, BiLSTM, and MHSA-BiLSTM were implemented and compared under the same evaluation framework. Since the dataset was highly imbalanced, the evaluation emphasized balanced accuracy, malware recall, benign recall, false positive rate, false negative rate, Matthews Correlation Coefficient, and ROC-AUC rather than accuracy alone.



The experimental results showed that the proposed MHSA-BiLSTM model achieved the strongest balanced performance among all evaluated models. It achieved 98.09% accuracy, 95.11% balanced accuracy, 98.24% malware recall, 91.98% benign recall, 8.02% false positive rate, 1.76% false negative rate, and 98.92% ROC-AUC. Compared with classical machine learning and standard BiLSTM models, the MHSA-BiLSTM provided a better trade-off between malware detection and benign recognition.



The attention-based explainability analysis further demonstrated that the MHSA-BiLSTM model focused on specific API-call positions and repeated token patterns during prediction. Attention visualization helped explain correctly classified malware, correctly classified benign samples, false positives, and false negatives. This supports the explainability component of the FIBF framework and shows that the model can provide interpretable evidence instead of only producing a binary prediction.



Overall, the results validate the central direction of this study: dynamic API-call sequence behavior contains meaningful detection patterns, and attention-enhanced temporal learning can improve balanced malware detection performance while supporting interpretability. Although the current implementation uses a general malware API-call dataset rather than a ransomware-only pre-encryption dataset, the framework provides a strong foundation for future ransomware-specific behavioral detection.



\### 2. Main Contributions



The major contributions of this study are summarized as follows:



1\. A structured FIBF-inspired malware detection pipeline was implemented using both static PE features and dynamic API-call sequence behavior.



2\. Classical machine learning baselines, threshold-tuned models, BiLSTM, and MHSA-BiLSTM were evaluated under a consistent experimental setup.



3\. The proposed MHSA-BiLSTM model achieved the best balanced detection performance on the dynamic API-call sequence dataset.



4\. The study emphasized balanced accuracy, benign recall, false positive rate, false negative rate, MCC, and ROC-AUC to avoid misleading conclusions from accuracy-only evaluation.



5\. Attention-based explainability was applied to interpret correct and incorrect predictions by identifying important API-call positions.



6\. The framework establishes a practical foundation for future ransomware-specific FIBF development, including pre-encryption staging detection, exfiltration detection, and response-aware decision making.



\### 3. Limitations



Despite the promising results, several limitations remain.



First, the dynamic API-call dataset used in this implementation contains general malware behavior rather than ransomware-only pre-encryption traces. Therefore, the results should be interpreted as behavioral malware detection evidence and not as final ransomware-specific detection evidence.



Second, the API calls are represented as integer token IDs. Without a complete mapping from token IDs to actual API names, the behavioral interpretation remains limited. Future work should include API-name mapping to connect attention peaks with meaningful system-level behavior.



Third, the current implementation does not yet include a live file-integrity monitoring component. The FIBF concept requires controlled monitoring of file creation, modification, deletion, rename patterns, entropy change, and suspicious access frequency. These components should be added in the next stage.



Fourth, the DQN-based response layer was not implemented in the current version. The present work prepares the temporal risk-scoring and explainability foundation, but response-aware actions such as allow, alert, isolate, or block remain future work.



Fifth, experiments were performed locally on CPU due to hardware limitations. GPU-based training on Google Colab or Kaggle should be used in future work for larger-scale experiments, hyperparameter tuning, and reproducibility.



\### 4. Future Work



Future work will extend the current framework in several directions.



\#### 4.1 Ransomware-Specific Dataset Extension



The next major step is to evaluate the framework using ransomware-specific behavioral logs. These logs should include pre-encryption staging behavior, file enumeration, suspicious write patterns, registry modification, process activity, network communication, and encryption-related API calls. This will allow the framework to be validated specifically for ransomware detection rather than general malware detection.



\#### 4.2 VM-Based Behavioral Simulation



A controlled virtual machine environment will be created to generate safe behavioral logs. Real ransomware will not be executed on the main system. Instead, harmless simulation scripts will be used to reproduce benign high-frequency file operations and suspicious ransomware-like staging behavior. This will support file-integrity monitoring and behavioral fingerprint validation without creating real security risk.



\#### 4.3 File Integrity Behavioral Fingerprinting Module



A dedicated FIBF monitoring module will be developed to track file-system events such as file creation, modification, deletion, rename frequency, write burst rate, directory traversal, and entropy change. These features can be combined with API-call sequence features to create a stronger hybrid behavioral fingerprint.



\#### 4.4 API Token Mapping and Behavioral Interpretation



Future work should map integer API tokens to actual API names. This will make the attention results more meaningful because important positions can be interpreted as real system actions. For example, attention peaks may correspond to file I/O, registry operations, process manipulation, network activity, or encryption-related API calls.



\#### 4.5 Advanced Explainability



Attention visualization should be combined with additional explainability techniques such as SHAP, Integrated Gradients, LIME, Captum-based attribution, and uncertainty estimation. This will provide stronger evidence for model decisions and improve trust in security applications.



\#### 4.6 DQN-Based Response Layer



The framework can be extended with a cost-sensitive Deep Q-Network response layer. The DQN agent can use model confidence, attention evidence, behavioral severity, and file-integrity risk scores to choose actions such as allow, alert, isolate, block, or terminate. This would transform the system from passive detection to adaptive defense.



\#### 4.7 Colab and Kaggle Reproducibility



The complete implementation should be converted into Google Colab and Kaggle notebooks. This will improve reproducibility, allow GPU-based training, and make the experimental pipeline easier to share, validate, and extend.



\### 5. Final Statement



The proposed FIBF-inspired framework demonstrates that attention-enhanced temporal modeling is a promising direction for behavioral malware and ransomware detection. The MHSA-BiLSTM model improved balanced detection performance and reduced false positives while maintaining high malware recall. Attention-based visualization further provided interpretable evidence for model decisions.



Although further ransomware-specific validation is required, this work provides a strong implementation foundation for developing an explainable, temporal, and response-aware ransomware detection system.



