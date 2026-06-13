\# P02 Notes: Real-Time Ransomware Detection Using Reinforcement Learning Agents



\## 1. Basic Information



\* Paper ID: P02

\* Title: Real-Time Ransomware Detection Using Reinforcement Learning Agents

\* Year: 2026

\* Venue: Information

\* Paper type: Research article

\* Research domain: Ransomware detection, reinforcement learning, behavioral analysis, real-time security, DQN



\## 2. Main Objective



The paper proposes a real-time ransomware detection framework using reinforcement learning. Instead of treating ransomware detection only as a static supervised classification problem, the authors model system behavior as a sequential decision-making environment. A Deep Q-Network agent observes system behavior and learns whether to allow or block a process based on the expected long-term reward.



\## 3. Main Problem Addressed



Traditional signature-based and supervised machine learning approaches often fail against zero-day ransomware and mutated ransomware variants because they depend on known signatures or fixed training patterns. Ransomware behavior evolves over time, so the detection system must make decisions based on sequential behavior rather than isolated feature snapshots. This paper addresses that problem by using reinforcement learning, where the agent learns through interaction with behavioral states and feedback.



\## 4. Proposed Method



The paper models ransomware detection as a Markov Decision Process.



\### State Space



The system state is represented using behavioral features extracted from dynamic execution logs. Features include:



\* file entropy,

\* file write frequency,

\* registry activity count,

\* CPU spikes,

\* memory access rate,

\* API call entropy.



\### Action Space



The paper uses a simple binary action space:



\* Allow: permit the process to continue.

\* Block: stop the process and log the incident.



\### Reward Function



The reward function encourages correct blocking and penalizes wrong decisions:



\* Correctly blocks ransomware: positive reward.

\* Incorrectly blocks benign process: negative reward.

\* Allows ransomware: stronger negative reward.

\* Allows benign process: neutral or safe outcome.



False negatives receive heavier penalty because allowing ransomware to continue can cause irreversible encryption damage.



\### Learning Model



The core learning model is a Deep Q-Network. The DQN approximates the Q-value for each possible action and learns a policy that maximizes long-term expected reward.



\## 5. Dataset and Environment



The paper uses behavioral logs collected from Cuckoo Sandbox, an open-source malware analysis environment. Ransomware samples include known families such as:



\* WannaCry,

\* Locky,

\* Ryuk,

\* Cerber.



Benign samples are also executed under similar sandbox settings to collect normal system behavior.



The logs include system-level traces related to:



\* file system access,

\* memory allocation,

\* CPU usage,

\* registry changes,

\* network activity,

\* API calls,

\* I/O entropy.



\## 6. Feature Categories



The paper organizes behavioral features into resource-centric categories:



\### File System Behavior



\* file creation rate,

\* file write frequency,

\* overwrite operations,

\* entropy of written files.



\### Registry Behavior



\* registry key creation,

\* deletion,

\* modification,

\* persistence-related registry changes.



\### Process and CPU Behavior



\* CPU utilization spikes,

\* process execution frequency,

\* abnormal resource usage.



\### Memory Behavior



\* memory write operations,

\* allocation rates,

\* possible in-memory encryption or unpacking behavior.



\### API Call Behavior



\* sensitive API call frequency,

\* entropy of API call patterns,

\* file I/O and cryptographic API usage.



\### Network Behavior



Network traffic is discussed, but the main state representation focuses mostly on host-based features to support early detection.



\## 7. Experimental Setup



The paper constructs time-window-based behavioral observations. Each window represents a system state. The state features include:



\* file entropy rate,

\* number of file writes,

\* registry key edit count,

\* memory write operations,

\* CPU load percentage,

\* suspicious API call count.



The paper states that the final aggregated dataset contains over 50,000 state-action-reward tuples. The malware-to-benign ratio is approximately 1:3. The evaluation includes both known and unseen ransomware family testing.



\## 8. Reported Results



The proposed RL agent is compared against Random Forest and LSTM classifiers.



\### Main Detection Metrics



\* Precision: 0.96

\* Recall: 0.91

\* F1-score: 0.93

\* MSE: 0.045

\* RMSE: 0.212



\### Baseline Comparison



Random Forest:



\* Precision: 0.92

\* Recall: 0.79

\* F1-score: 0.85



LSTM:



\* Precision: 0.94

\* Recall: 0.83

\* F1-score: 0.88



Proposed RL Agent:



\* Precision: 0.96

\* Recall: 0.91

\* F1-score: 0.93



\### Unseen Family Detection Accuracy



\* WannaCry: 0.95

\* Ryuk: 0.94

\* Locky: 0.92

\* Cerber: 0.90



\### Latency



The latency breakdown is:



\* Feature extraction: 3.2 ms

\* Q-value computation: 1.1 ms

\* Decision execution: 0.6 ms

\* Total: 4.9 ms



This indicates that the model is designed for real-time or near-real-time decision-making.



\## 9. Strengths of the Paper



1\. It models ransomware detection as a sequential decision-making problem rather than only a static classification task.

2\. It uses behavioral logs instead of static signatures.

3\. The DQN agent can learn adaptive response behavior.

4\. The reward function reflects the real cost difference between false positives and false negatives.

5\. It reports latency, which is important for practical ransomware defense.

6\. It evaluates generalization on unseen ransomware families.

7\. It provides a useful structure for action-based response: allow or block.



\## 10. Limitations of the Paper



1\. The action space is limited to only Allow and Block.

2\. The paper does not deeply integrate explainability for automated decisions.

3\. It does not provide SHAP, LIME, or attention-based explanations for why a process was blocked.

4\. It does not directly focus on pre-encryption exfiltration detection.

5\. The response strategy is simple and does not include alert, isolate, kill, quarantine, or rollback.

6\. The dataset and logs depend heavily on sandbox-generated behavior, which may not fully represent real enterprise systems.

7\. The model may require significant training data and careful reward tuning.

8\. The paper does not integrate file integrity monitoring as a separate detection layer.

9\. It does not explicitly detect dual-extortion ransomware behavior where data is stolen before encryption.

10\. The environment is simulated from logs, not a fully deployed live endpoint protection system.



\## 11. How This Paper Helps Our FIBF Research



This paper is highly useful for the FIBF framework because it provides the foundation for the DQN-based response layer. It shows that ransomware detection can be formulated as a reinforcement learning problem where the model observes system behavior and selects a defense action.



However, FIBF can improve on this work by extending the action space from two actions to four or more actions:



\* Allow

\* Alert

\* Isolate

\* Kill or quarantine



FIBF can also improve explainability by adding SHAP-based explanations for the DQN decision. Instead of only blocking a process, our model should explain why the process was considered risky. Example explanation features may include file entropy increase, write burst, registry modification, and outbound transfer to a new endpoint.



\## 12. Relevance to FIBF Architecture



This paper mainly supports:



\### FIBF Layer 3: DQN Response Layer



The DQN agent can act as the decision-making module after Layer 1 and Layer 2 generate risk signals.



\### Cost-Sensitive Reward Design



The paper’s reward structure supports our idea that false negatives should be penalized more heavily than false positives because missing ransomware can cause irreversible damage.



\### Real-Time Latency Target



The paper reports 4.9 ms total action latency. FIBF can use this as a benchmark and attempt to reduce latency by feature selection or lightweight state representation.



\## 13. Possible Improvements in Our Work Compared With This Paper



FIBF should improve the RL-DQN paper in the following ways:



1\. Add file integrity monitoring before the DQN decision.

2\. Add pre-encryption staging detection using MHSA-LSTM.

3\. Add exfiltration-aware behavioral features.

4\. Use a larger and more realistic action space.

5\. Add SHAP explanation for DQN action decisions.

6\. Add attention heatmaps from the temporal detector.

7\. Evaluate pre-encryption detection rate and exfiltration block rate.

8\. Include ablation study showing the effect of each layer.

9\. Test performance on unseen ransomware families.

10\. Measure both latency and false positive rate.



\## 14. Key Takeaway



The key takeaway is that reinforcement learning is useful for ransomware defense because it supports adaptive, action-based decision-making. However, reinforcement learning alone is not enough for a complete modern ransomware defense framework. A stronger system should combine behavioral detection, file integrity monitoring, exfiltration awareness, and explainable response decisions. This is exactly where FIBF can contribute.



