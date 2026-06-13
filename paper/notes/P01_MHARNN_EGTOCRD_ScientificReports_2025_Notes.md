\# P01 Notes: MHARNN-EGTOCRD Scientific Reports 2025



\## 1. Basic Information



\* Paper ID: P01

\* Title: An intelligent ransomware-based cyberthreat detection model using multi-head attention-based recurrent neural networks with optimization algorithm in IoT environment

\* Year: 2025

\* Venue: Scientific Reports

\* Paper type: Research article

\* Research domain: Ransomware detection, IoT cybersecurity, deep learning, feature selection, hyperparameter optimization



\## 2. Main Objective



The paper proposes a ransomware detection framework for IoT environments. The main objective is to classify software behavior into Goodware and Ransomware using a hybrid deep learning and optimization-based pipeline. The authors aim to improve detection performance by combining feature normalization, metaheuristic feature selection, attention-based temporal modeling, and optimized hyperparameter tuning.



\## 3. Main Problem Addressed



IoT systems are increasingly exposed to ransomware and malware attacks due to the rapid growth of smart devices in healthcare, smart homes, vehicles, smart cities, and industrial networks. Traditional ransomware detection systems often fail against evolving attacks because they rely heavily on static signatures or limited behavioral rules. The paper argues that AI-based models can improve detection by learning hidden behavioral patterns from ransomware-related data.



\## 4. Proposed Method



The proposed model is called MHARNN-EGTOCRD. It contains four main stages:



\### Stage 1: Min-Max Normalization



The input features are normalized into a common range, generally 0 to 1. This helps avoid feature dominance and improves training stability.



\### Stage 2: DBO-Based Feature Selection



Dung Beetle Optimization is used to select the most relevant features and remove irrelevant, redundant, or noisy features. The dataset originally contains 17 features, but the model selects 12 important features.



\### Stage 3: MHA-LSTM Ransomware Detection



The main classifier is a hybrid Multi-Head Attention and LSTM model. LSTM captures temporal dependencies, while multi-head attention helps the model focus on important parts of the input representation. This is useful for ransomware behavior because ransomware actions may appear as sequential patterns over time.



\### Stage 4: EGTO Hyperparameter Tuning



Enhanced Gorilla Troops Optimization is used to tune the hyperparameters of the MHA-LSTM model. The goal is to improve predictive performance and avoid poor parameter settings.



\## 5. Dataset



\* Dataset type: Ransomware detection dataset

\* Total records: 840

\* Classes:



&#x20; \* Goodware: 420

&#x20; \* Ransomware: 420

\* Total features: 17

\* Selected features: 12

\* Data source mentioned by the paper: Kaggle ransomware detection dataset



\## 6. Features and Preprocessing



The paper does not deeply explain each feature in the abstract, but it states that the dataset contains 17 features and that DBO selects 12 features. The preprocessing step uses min-max normalization.



Relevant feature-processing ideas for our FIBF project:



\* Normalize heterogeneous behavioral features.

\* Remove redundant features before training.

\* Use feature selection to reduce latency.

\* Use selected features for lightweight ransomware detection.



\## 7. Model Architecture



The MHA-LSTM model contains:



\* Input layer

\* Embedding or feature representation layer

\* LSTM layer

\* Multi-head attention mechanism

\* Global average pooling

\* Fully connected layer

\* Softmax classifier



The MHA component allows the model to learn from multiple feature subspaces or time ranges. The LSTM component captures sequential dependencies.



\## 8. Evaluation Setup



The paper evaluates two train-test split settings:



\### Setting 1: 70% training and 30% testing



Training phase average:



\* Accuracy: 95.52%

\* Sensitivity: 95.52%

\* Specificity: 95.52%

\* F-score: 95.57%

\* MCC: 91.19%



Testing phase average:



\* Accuracy: 98.53%

\* Sensitivity: 98.53%

\* Specificity: 98.53%

\* F-score: 98.41%

\* MCC: 96.86%



\### Setting 2: 80% training and 20% testing



Training phase average:



\* Accuracy: 97.34%

\* Sensitivity: 97.34%

\* Specificity: 97.34%

\* F-score: 97.32%

\* MCC: 94.65%



Testing phase average:



\* Accuracy: 98.10%

\* Sensitivity: 98.10%

\* Specificity: 98.10%

\* F-score: 98.18%

\* MCC: 96.37%



\## 9. Comparison With Existing Methods



The paper compares MHARNN-EGTOCRD with several models:



\* OGCNN-RWD

\* DWOML

\* Bagging

\* AdaBoost-M1

\* Rotation Forest

\* Decision Tree

\* Random Forest



The proposed model achieves the highest reported accuracy of 98.53%, while OGCNN-RWD reaches 98.01%, DWOML 97.33%, Decision Tree 97.63%, and Random Forest 97.25%.



\## 10. Strengths of the Paper



1\. The model combines feature selection, attention-based deep learning, and hyperparameter optimization.

2\. MHA-LSTM is relevant for learning sequential or temporal ransomware behavior.

3\. The paper reports multiple metrics, not only accuracy.

4\. It compares the proposed model with several baseline and existing models.

5\. The dataset is balanced with equal Goodware and Ransomware records.

6\. The paper provides a clear pipeline that can be reproduced as a baseline.



\## 11. Limitations of the Paper



1\. The dataset is small, with only 840 records.

2\. The model performs binary classification only: Goodware vs Ransomware.

3\. It does not focus on pre-encryption ransomware staging.

4\. It does not detect data exfiltration before encryption.

5\. It does not include an automated response or containment layer.

6\. It does not provide explainability for model decisions beyond attention architecture.

7\. Real-time latency and deployment cost are not deeply evaluated.

8\. The dataset is balanced, but real-world ransomware detection is usually highly imbalanced.

9\. It does not test robustness against unseen ransomware families or adversarial variants.

10\. It does not integrate file integrity monitoring or network-level exfiltration monitoring.



\## 12. How This Paper Helps Our FIBF Research



This paper is important for our FIBF project because it provides a strong attention-based ransomware detection baseline. We can use its MHA-LSTM idea as the foundation for our Layer 2 temporal staging detector. However, our work should go beyond this paper by detecting pre-encryption behavior, including file integrity changes, exfiltration-like network behavior, and explainable response actions.



The paper supports our argument that attention-based recurrent models are effective for ransomware detection, but it also leaves a clear research gap: it only classifies ransomware after feature extraction and does not provide proactive containment before encryption or exfiltration. FIBF can address this gap by adding behavioral fingerprinting, early-stage detection, DQN-based response, and XAI explanation.



\## 13. Possible Use in Our Paper



\### Literature Review Use



This paper can be cited as a recent attention-based deep learning approach for ransomware detection in IoT environments.



\### Methodology Use



We can adapt the MHA-LSTM concept for our temporal detection layer, but modify the task from binary classification to multi-stage classification:



\* Benign

\* Suspicious staging

\* Exfiltration-like behavior

\* Encryption-like behavior



\### Gap Analysis Use



The paper helps justify the need for:



\* pre-encryption detection,

\* exfiltration-aware features,

\* explainable decision support,

\* adaptive response,

\* latency-aware deployment.



\## 14. Key Takeaway



The main takeaway is that attention-based recurrent neural networks can achieve high ransomware detection accuracy, but accuracy alone is not enough for modern ransomware defense. A practical system must detect threats earlier, explain why a process is suspicious, and respond before encryption or exfiltration causes damage.



