\## Results and Discussion



\### 1. Overview



This section presents the experimental results of the proposed X-FIBF framework. The evaluation was conducted in multiple stages to assess static executable classification, dynamic API-call sequence learning, deep temporal detection, explainability, robustness, calibration quality, and safe file-integrity behavioral validation. The complete evaluation pipeline includes:



1\. Static PE feature-based machine-learning baselines

2\. Dynamic API-call sequence-based machine-learning baselines

3\. BiLSTM and MHSA-BiLSTM temporal deep-learning models

4\. Ablation study

5\. Multi-seed stability analysis

6\. Advanced evaluation and calibration analysis

7\. Attention-based explainability

8\. Safe FIBF host simulation and Ubuntu VM validation



Since ransomware detection is a security-sensitive and class-imbalanced task, accuracy alone was not treated as the primary evaluation criterion. Instead, the analysis emphasizes balanced accuracy, malware recall, benign recall/specificity, false positive rate, false negative rate, Matthews correlation coefficient, ROC-AUC, PR-AUC, and inference latency.



\---



\### 2. Static PE Feature Baseline Results



The static PE feature dataset was first used to evaluate classical machine-learning models. The purpose of this stage was to establish a feature-based baseline using executable metadata before moving to dynamic behavioral modeling.



Table 1 summarizes the performance of the static PE feature-based models.



\*\*Table 1. Static PE feature-based baseline results.\*\*



| Model               | Accuracy | Precision | Recall | F1-score | ROC-AUC |    FPR |    FNR | Latency/sample |

| ------------------- | -------: | --------: | -----: | -------: | ------: | -----: | -----: | -------------: |

| Logistic Regression |   0.8954 |    0.9200 | 0.8929 |   0.9063 |  0.9402 | 0.1013 | 0.1071 |      0.0004 ms |

| Random Forest       |   0.9971 |    0.9964 | 0.9985 |   0.9975 |  0.9995 | 0.0047 | 0.0015 |      0.0125 ms |

| XGBoost             |   0.9966 |    0.9966 | 0.9974 |   0.9970 |  0.9997 | 0.0044 | 0.0026 |      0.0026 ms |

| LightGBM            |   0.9970 |    0.9968 | 0.9979 |   0.9974 |  0.9996 | 0.0042 | 0.0021 |      0.0056 ms |



The tree-based classifiers achieved very high performance on static PE features. Random Forest, XGBoost, and LightGBM all achieved accuracy above 99%, indicating that PE metadata contains strong discriminative signals for the given dataset. Among these models, Random Forest achieved the highest accuracy of 0.9971, while XGBoost achieved the highest ROC-AUC of 0.9997.



However, static PE features represent executable-level structural characteristics rather than runtime behavior. Therefore, although the static models provide a strong benchmark, they are not sufficient for modeling temporal ransomware behavior such as staged API usage, burst file modification, rename activity, or exfiltration-like pre-encryption operations. For this reason, static PE classification is treated as a supporting baseline within the proposed X-FIBF framework.



SHAP-based analysis further showed that `DllCharacteristics`, `ResourceSize`, `Machine`, `DebugSize`, `MajorOSVersion`, and `IatVRA` were among the most influential static features. This confirms that static metadata can support model interpretability, but the limitation remains that such features do not directly capture dynamic file-system or API-call behavior.



\---



\### 3. Dynamic API-Call Sequence Baseline Results



The second stage evaluated classical machine-learning models on the dynamic API-call sequence dataset. The API-call dataset was highly imbalanced, containing 42,797 malware samples and only 1,075 benign samples after duplicate removal. Therefore, high accuracy could be misleading, because a model could achieve strong accuracy while still failing to correctly identify benign samples or producing high false positive rates.



Table 2 presents the baseline results for the API-call sequence dataset.



\*\*Table 2. Dynamic API-call sequence baseline results.\*\*



| Model               | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall |    FPR |    FNR |    MCC | ROC-AUC |

| ------------------- | -------: | ----------------: | -------------: | ------------: | -----: | -----: | -----: | ------: |

| Logistic Regression |   0.8728 |            0.8385 |         0.8746 |        0.8025 | 0.1975 | 0.1254 | 0.3005 |  0.9069 |

| Random Forest       |   0.9847 |            0.7334 |         0.9977 |        0.4691 | 0.5309 | 0.0023 | 0.6194 |  0.9826 |

| XGBoost             |   0.9872 |            0.8430 |         0.9947 |        0.6914 | 0.3086 | 0.0053 | 0.7218 |  0.9768 |

| LightGBM            |   0.9883 |            0.8406 |         0.9959 |        0.6852 | 0.3148 | 0.0041 | 0.7392 |  0.9697 |



The results show that Random Forest achieved high accuracy and malware recall, but its benign recall was only 0.4691, producing a high false positive rate of 0.5309. This illustrates the danger of relying only on accuracy in an imbalanced malware dataset. XGBoost and LightGBM achieved better trade-offs than Random Forest, but both still produced relatively high false positive rates above 0.30 at the default threshold.



To improve the balance between malware recall and benign specificity, threshold tuning was applied to XGBoost and LightGBM. Table 3 shows the tuned results.



\*\*Table 3. Threshold-tuned API-call baseline results.\*\*



| Model    | Threshold | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall |    FPR |    FNR |    MCC | ROC-AUC |

| -------- | --------: | -------: | ----------------: | -------------: | ------------: | -----: | -----: | -----: | ------: |

| XGBoost  |      0.65 |   0.9847 |            0.8748 |         0.9903 |        0.7593 | 0.2407 | 0.0097 | 0.7027 |  0.9768 |

| LightGBM |      0.60 |   0.9877 |            0.8433 |         0.9952 |        0.6914 | 0.3086 | 0.0048 | 0.7296 |  0.9697 |



After threshold tuning, XGBoost improved its balanced accuracy to 0.8748 and reduced the false positive rate from 0.3086 to 0.2407. However, despite this improvement, the model still did not explicitly model the temporal dependency structure of API-call sequences. This motivated the use of sequence-aware deep-learning models.



\---



\### 4. BiLSTM and MHSA-BiLSTM Results



To capture temporal dependencies in API-call sequences, a BiLSTM model and a Multi-Head Self-Attention BiLSTM model were implemented. The BiLSTM captures bidirectional temporal context, while MHSA-BiLSTM additionally learns attention-based temporal importance across API-call positions.



Table 4 compares the tuned classical baseline with the deep temporal models.



\*\*Table 4. Final dynamic detection model comparison.\*\*



| Model             | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall |    FPR |    FNR |    MCC | ROC-AUC | Latency/sample |

| ----------------- | -------: | ----------------: | -------------: | ------------: | -----: | -----: | -----: | ------: | -------------: |

| XGBoost Tuned     |   0.9847 |            0.8748 |         0.9903 |        0.7593 | 0.2407 | 0.0097 | 0.7027 |  0.9768 |              — |

| BiLSTM            |   0.9690 |            0.8999 |         0.9726 |        0.8272 | 0.1728 | 0.0274 | 0.5849 |  0.9667 |      0.1373 ms |

| MHSA-BiLSTM Local |   0.9809 |            0.9511 |         0.9824 |        0.9198 | 0.0802 | 0.0176 | 0.7150 |  0.9892 |      1.0092 ms |

| MHSA-BiLSTM Colab |   0.9828 |            0.9521 |         0.9844 |        0.9198 | 0.0802 | 0.0156 | 0.7343 |  0.9922 |      0.0768 ms |



The MHSA-BiLSTM model achieved the strongest overall performance. Compared with the tuned XGBoost baseline, the final Colab-trained MHSA-BiLSTM improved balanced accuracy from 0.8748 to 0.9521 and reduced the false positive rate from 0.2407 to 0.0802. This is a substantial improvement in benign specificity while maintaining high malware recall.



The BiLSTM model improved the balance between malware detection and benign recognition compared with classical models. However, the addition of multi-head self-attention further improved the model by allowing it to focus on multiple temporally important API-call regions. The final MHSA-BiLSTM model achieved malware recall of 0.9844 and benign recall of 0.9198, indicating that it can detect most malware samples while reducing unnecessary benign misclassification.



The latency result also indicates that the Colab-trained MHSA-BiLSTM model achieved efficient inference, with approximately 0.0768 ms per sample during evaluation. This suggests that the model has potential for near-real-time sequence-level screening, although deployment latency may vary depending on hardware, data acquisition overhead, and system integration.



\---



\### 5. Confusion Matrix Analysis



The final MHSA-BiLSTM model produced the following test-set confusion matrix:



\*\*Table 5. Final MHSA-BiLSTM confusion matrix.\*\*



| Class          | Predicted Benign | Predicted Malware |

| -------------- | ---------------: | ----------------: |

| Actual Benign  |              149 |                13 |

| Actual Malware |              100 |              6319 |



The model correctly classified 6,319 malware samples and 149 benign samples. Only 13 benign samples were incorrectly classified as malware, resulting in a false positive rate of 0.0802. Additionally, 100 malware samples were incorrectly classified as benign, giving a false negative rate of 0.0156.



In a ransomware-detection context, false negatives are particularly critical because they represent malicious samples that bypass detection. The achieved false negative rate of 0.0156 indicates that the model missed only a small proportion of malware samples in the test set. At the same time, the benign recall of 0.9198 indicates that the model avoids excessive benign disruption, which is important for practical deployment.



\---



\### 6. Ablation Study Results



An ablation study was conducted to evaluate the contribution of sequence pooling and attention mechanisms. Table 6 summarizes the results.



\*\*Table 6. Ablation study results.\*\*



| Model Variant             | Accuracy | Balanced Accuracy | Malware Recall | Benign Recall |    FPR |    FNR |    MCC | ROC-AUC |

| ------------------------- | -------: | ----------------: | -------------: | ------------: | -----: | -----: | -----: | ------: |

| BiLSTM Mean Pooling       |   0.9734 |            0.9473 |         0.9748 |        0.9198 | 0.0802 | 0.0252 | 0.6532 |  0.9857 |

| BiLSTM Mean-Max Pooling   |   0.9874 |            0.9514 |         0.9893 |        0.9136 | 0.0864 | 0.0107 | 0.7834 |  0.9939 |

| BiLSTM + 1-Head Attention |   0.9837 |            0.9465 |         0.9857 |        0.9074 | 0.0926 | 0.0143 | 0.7397 |  0.9920 |

| MHSA-BiLSTM 4 Heads       |   0.9842 |            0.9468 |         0.9861 |        0.9074 | 0.0926 | 0.0139 | 0.7446 |  0.9935 |

| MHSA-BiLSTM 8 Heads       |   0.9895 |            0.9014 |         0.9941 |        0.8086 | 0.1914 | 0.0059 | 0.7864 |  0.9938 |



The ablation study shows that mean-max pooling is highly effective for sequence-level representation. The BiLSTM with mean-max pooling achieved balanced accuracy of 0.9514 and MCC of 0.7834, outperforming mean pooling in accuracy and MCC. This suggests that combining average sequence behavior with maximum activation patterns provides a stronger representation of malware-like API-call behavior.



The 8-head MHSA-BiLSTM variant achieved high accuracy and malware recall, but its benign recall decreased to 0.8086, increasing the false positive rate to 0.1914. This indicates that more attention heads do not automatically improve balanced performance when the model is trained for fewer epochs or when class imbalance is strong.



The final selected MHSA-BiLSTM model was trained for a longer schedule and achieved the best overall balance between malware recall, benign recall, false positive rate, and explainability. Therefore, the ablation study supports two conclusions: first, mean-max pooling is an important component; second, attention is most valuable when combined with proper training, evaluation, and interpretability analysis.



\---



\### 7. Multi-Seed Stability Analysis



To verify whether the model performance was stable across different random initializations, a multi-seed experiment was conducted using seeds 42, 123, and 2026. Table 7 shows the summary statistics.



\*\*Table 7. Multi-seed stability results.\*\*



| Metric            | Mean ± Standard Deviation |

| ----------------- | ------------------------: |

| Accuracy          |           0.9829 ± 0.0048 |

| Balanced Accuracy |           0.9521 ± 0.0061 |

| Malware Recall    |           0.9845 ± 0.0053 |

| Benign Recall     |           0.9198 ± 0.0163 |

| FPR               |           0.0802 ± 0.0163 |

| FNR               |           0.0155 ± 0.0053 |

| MCC               |           0.7387 ± 0.0444 |

| ROC-AUC           |           0.9913 ± 0.0026 |

| Latency/sample    |        0.0375 ± 0.0022 ms |



The low standard deviation in balanced accuracy and ROC-AUC indicates that the model performance is not dependent on a single favorable random seed. Malware recall remained consistently high across seeds, and the false negative rate remained low. The benign recall showed slightly higher variation, which is expected because the benign class is much smaller than the malware class. Overall, the multi-seed results support the robustness of the temporal modeling approach.



\---



\### 8. Advanced Evaluation and Calibration Results



In addition to standard classification metrics, the final MHSA-BiLSTM model was evaluated using PR-AUC, Brier score, Expected Calibration Error, and confidence-based error analysis. Table 8 presents the advanced evaluation results.



\*\*Table 8. Advanced evaluation and calibration results.\*\*



| Metric                     |     Value |

| -------------------------- | --------: |

| Accuracy                   |    0.9828 |

| Balanced Accuracy          |    0.9521 |

| Malware Recall             |    0.9844 |

| Benign Recall              |    0.9198 |

| False Positive Rate        |    0.0802 |

| False Negative Rate        |    0.0156 |

| MCC                        |    0.7343 |

| ROC-AUC                    |    0.9922 |

| PR-AUC                     |    0.9998 |

| Brier Score                |    0.0151 |

| Expected Calibration Error |    0.0212 |

| Latency/sample             | 0.0768 ms |



The ROC-AUC of 0.9922 indicates strong ranking performance. The PR-AUC of 0.9998 is particularly important because the dataset is highly imbalanced. In imbalanced malware datasets, precision-recall behavior is often more informative than accuracy alone, because the minority benign class and false positive behavior can be hidden by overall accuracy.



The Brier score of 0.0151 and Expected Calibration Error of 0.0212 indicate that the probability outputs are reasonably calibrated. This means that the model’s confidence scores generally align with observed prediction correctness. However, confidence-based error analysis showed that some incorrect predictions still had high confidence. This suggests that probability confidence alone should not be used as the only decision criterion in a real deployment. Instead, the proposed X-FIBF framework combines temporal model confidence with attention evidence and file-integrity behavioral risk indicators.



\---



\### 9. Confidence-Based Error Analysis



The confidence analysis compared correct predictions, incorrect predictions, false positives, and false negatives. Table 9 summarizes the results.



\*\*Table 9. Confidence-based error analysis.\*\*



| Group               | Count | Mean Confidence | Median Confidence | Mean Malware Probability |

| ------------------- | ----: | --------------: | ----------------: | -----------------------: |

| All Samples         |  6581 |          0.9856 |            0.9999 |                   0.9542 |

| Correct Predictions |  6468 |          0.9884 |            0.9999 |                   0.9663 |

| Wrong Predictions   |   113 |          0.8254 |            0.8729 |                   0.2628 |

| False Positives     |    13 |          0.8830 |            0.9494 |                   0.8830 |

| False Negatives     |   100 |          0.8179 |            0.8729 |                   0.1821 |



Correct predictions had higher average confidence than wrong predictions, which supports the reliability of the model’s probability outputs. However, the false positive group still showed high mean confidence of 0.8830, and the false negative group had mean confidence of 0.8179. This is an important practical observation. It means that some errors are not low-confidence mistakes; therefore, a security response layer should consider additional behavioral evidence rather than relying only on neural network probability.



This result directly motivates the hybrid X-FIBF design. The temporal classifier provides malware probability and attention evidence, while the FIBF module provides independent file-system behavior evidence. When both sources agree, the system can assign higher risk. When the neural model is confident but file-system behavior does not support the decision, the system can use a more cautious response policy.



\---



\### 10. Attention-Based Explainability Results



Attention-based explainability was used to inspect the temporal regions that influenced the MHSA-BiLSTM model. Attention heatmaps and line plots were generated for four representative categories:



1\. Correctly classified malware sample

2\. Correctly classified benign sample

3\. False positive benign sample

4\. False negative malware sample



The analysis showed that correctly classified malware samples often focused attention on repeated malware-associated token regions. In one representative malware sample, repeated token 65 received strong attention, suggesting that the model identified a behaviorally important API-call pattern. Correct benign samples showed different attention distributions, including attention around tokens such as 208, 35, and 215.



False positive analysis showed that some benign samples received attention on malware-like regions, causing them to be incorrectly classified as malware. False negative analysis showed that some malware samples displayed more benign-like attention patterns, causing the model to underestimate their malicious behavior. These observations are important because they provide an interpretable explanation of model failure cases.



The attention analysis demonstrates that the MHSA-BiLSTM model does not operate only as a black-box classifier. Instead, it provides temporal evidence showing which parts of the API-call sequence influenced the prediction. This supports the explainability objective of the proposed X-FIBF framework.



\---



\### 11. Safe FIBF Host Simulation Results



The FIBF module was evaluated using a controlled and harmless file-system simulation on the host environment. The simulation generated benign activity in a `benign\_area` folder and ransomware-like but harmless suspicious activity in a `suspicious\_area` folder. No real ransomware, encryption payload, exploit code, or destructive malware was executed.



The host monitor captured 452 raw file-system events:



\*\*Table 10. Host FIBF raw event summary.\*\*



| Event Type    | Count |

| ------------- | ----: |

| Modified      |   293 |

| Created       |    90 |

| Moved/Renamed |    54 |

| Deleted       |    15 |

| Total         |   452 |



The events were distributed across two monitored regions:



| Watch Area      | Count |

| --------------- | ----: |

| Suspicious Area |   356 |

| Benign Area     |    96 |



The raw events were transformed into 5-second behavioral windows. At the initial threshold of 0.35, the FIBF module detected all suspicious windows but produced one benign false positive. After threshold tuning, the selected threshold was 0.55.



\*\*Table 11. Host FIBF tuned detection results.\*\*



| Metric             |  Value |

| ------------------ | -----: |

| Threshold          |   0.55 |

| Accuracy           | 1.0000 |

| Balanced Accuracy  | 1.0000 |

| Suspicious Recall  | 1.0000 |

| Benign Specificity | 1.0000 |

| FPR                | 0.0000 |

| FNR                | 0.0000 |

| MCC                | 1.0000 |

| Total Windows      |      5 |

| Benign Windows     |      3 |

| Suspicious Windows |      2 |



The suspicious windows received the highest FIBF risk scores due to rapid event bursts, high modification counts, extension-changing rename activity, suspicious extension markers, and staging/deletion behavior. The threshold tuning process showed that thresholds between 0.55 and 0.60 separated benign and suspicious windows in the host simulation.



Although the tuned result is perfect in this controlled pilot setup, it should not be interpreted as proof of universal ransomware detection. Instead, it demonstrates that the proposed FIBF features can capture clear behavioral differences between benign dummy activity and suspicious ransomware-like dummy activity in a safe test environment.



\---



\### 12. Ubuntu VM-Based FIBF Validation Results



To test whether the FIBF pipeline could be reproduced in an isolated environment, the same safe simulation was executed inside an Ubuntu VirtualBox VM. The VM validation is important because malware and ransomware research should be performed in isolated environments whenever behavioral execution or file monitoring is involved.



The VM monitor captured 614 raw file-system events:



\*\*Table 12. VM FIBF raw event summary.\*\*



| Event Type    | Count |

| ------------- | ----: |

| Modified      |   455 |

| Created       |    90 |

| Moved/Renamed |    54 |

| Deleted       |    15 |

| Total         |   614 |



The event distribution by watch area was:



| Watch Area      | Count |

| --------------- | ----: |

| Suspicious Area |   480 |

| Benign Area     |   134 |



Compared with the host environment, the VM captured more modified events. This is expected because file-system event reporting can differ across operating systems, Python watchdog backends, and virtualization layers. However, the behavioral separation remained consistent.



\*\*Table 13. VM FIBF tuned detection results.\*\*



| Metric             |  Value |

| ------------------ | -----: |

| Threshold          |   0.55 |

| Accuracy           | 1.0000 |

| Balanced Accuracy  | 1.0000 |

| Suspicious Recall  | 1.0000 |

| Benign Specificity | 1.0000 |

| FPR                | 0.0000 |

| FNR                | 0.0000 |

| MCC                | 1.0000 |

| Total Windows      |      4 |

| Benign Windows     |      3 |

| Suspicious Windows |      1 |



The VM suspicious window had a risk score of 1.0000, with 240 total events, event rate of 48.0 events per second, 115 modifications, 50 moved/renamed operations, 50 extension changes, 50 suspicious extension markers, and 10 deletion events. In contrast, benign windows had lower risk scores of 0.5100, 0.3470, and 0.3235, and all were classified as benign at the tuned threshold of 0.55.



This result confirms that the FIBF logic can operate reproducibly in a separate Ubuntu VM environment. The exact event counts differed from the host system, but the relative behavioral risk pattern remained stable. Therefore, the VM validation supports the portability and safety of the FIBF feature-extraction pipeline.



\---



\### 13. Host vs VM FIBF Comparison



Table 14 summarizes the host and VM FIBF validation comparison.



\*\*Table 14. Host vs Ubuntu VM FIBF validation comparison.\*\*



| Environment          | Raw Events | Benign Events | Suspicious Events | Total Windows | Benign Windows | Suspicious Windows | Threshold | Balanced Accuracy |    FPR |    FNR |    MCC |

| -------------------- | ---------: | ------------: | ----------------: | ------------: | -------------: | -----------------: | --------: | ----------------: | -----: | -----: | -----: |

| Host Windows         |        452 |            96 |               356 |             5 |              3 |                  2 |      0.55 |            1.0000 | 0.0000 | 0.0000 | 1.0000 |

| Ubuntu VirtualBox VM |        614 |           134 |               480 |             4 |              3 |                  1 |      0.55 |            1.0000 | 0.0000 | 0.0000 | 1.0000 |



The comparison shows that the same tuned threshold of 0.55 successfully separated benign and suspicious windows in both environments. The number of raw events and windows differed because of environment-specific file-system event reporting. Nevertheless, the highest risk windows consistently corresponded to suspicious behavior. This supports the claim that FIBF is not simply memorizing one execution trace; rather, it captures interpretable behavioral patterns such as burst modifications, extension-changing rename operations, suspicious extension markers, and file staging/deletion activity.



\---



\### 14. Discussion of Practical Implications



The results suggest that combining temporal API-call modeling with file-integrity behavioral fingerprinting provides a more explainable and practical ransomware-detection direction than relying on a single data source. The MHSA-BiLSTM model provides strong sequence-level detection, while the attention mechanism gives insight into important API-call regions. The FIBF module adds an interpretable behavioral layer that can capture file-system activities commonly associated with ransomware staging and pre-encryption behavior.



The final X-FIBF design has three major practical advantages:



First, it improves detection reliability by combining model confidence with independent behavioral evidence. This is important because the confidence analysis showed that some errors can still occur with high confidence.



Second, it improves explainability by using both attention evidence and FIBF risk features. Security analysts can inspect important API-call regions as well as file-system indicators such as event bursts, extension changes, and deletion behavior.



Third, it supports safe experimentation. The FIBF module was validated without executing real ransomware or destructive code. This makes the experimental pipeline suitable for academic environments where ethical and safety constraints are important.



\---



\### 15. Limitations



Although the results are promising, several limitations should be acknowledged.



First, the API-call sequence dataset is highly imbalanced, with far more malware samples than benign samples. Although balanced accuracy, MCC, PR-AUC, and calibration metrics were used to reduce the risk of misleading interpretation, future work should evaluate the model on more balanced and diverse datasets.



Second, the FIBF simulation is a controlled pilot experiment, not a real-world ransomware execution benchmark. It demonstrates that the proposed behavioral features can detect suspicious dummy activity under safe conditions, but it does not prove detection against all real ransomware families.



Third, file-system event reporting differs across operating systems and virtualization layers. The host and VM experiments showed consistent behavioral separation, but exact event counts were not identical. This indicates that future deployment should include environment-specific calibration.



Fourth, attention-based explanations identify influential temporal regions, but attention should not be interpreted as a complete causal explanation. It provides useful interpretability evidence but should be combined with additional XAI methods and analyst validation.



\---



\### 16. Summary



The experimental results demonstrate that the proposed X-FIBF framework achieves strong ransomware/malware detection performance while improving explainability and behavioral interpretability. The final MHSA-BiLSTM model achieved balanced accuracy of 0.9521, malware recall of 0.9844, benign recall of 0.9198, ROC-AUC of 0.9922, PR-AUC of 0.9998, and a low false negative rate of 0.0156. Ablation and multi-seed experiments confirmed that the temporal model is stable and that mean-max pooling contributes strongly to performance.



Attention-based explainability provided insight into correct and incorrect predictions by highlighting important API-call regions. The FIBF simulation further demonstrated that interpretable file-system behavioral indicators can distinguish benign and suspicious activity in both host and Ubuntu VM environments using a tuned threshold of 0.55.



Overall, the results support the effectiveness of the proposed X-FIBF framework as an explainable hybrid approach for temporal malware/ransomware detection and safe file-integrity behavioral fingerprinting.



