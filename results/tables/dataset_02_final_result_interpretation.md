\# Dataset 02 Final Result Interpretation



\## Overview



Dataset 02 evaluates malware detection using dynamic API-call sequences. Each sample contains 100 integer-encoded API calls extracted from dynamic malware analysis. This dataset is more relevant to the FIBF temporal detection layer than the static PE-feature dataset because it preserves behavioral sequence information.



\## Key Experimental Finding



The MHSA-BiLSTM model achieved the strongest overall balanced performance among all evaluated models. It outperformed classical machine learning baselines, threshold-tuned models, and the standard BiLSTM model in terms of balanced accuracy, benign recall, and false positive reduction.



\## Best Model



The best performing model was MHSA-BiLSTM.



Key test results:



\* Accuracy: 0.9809

\* Balanced Accuracy: 0.9511

\* Malware Recall: 0.9824

\* Benign Recall / Specificity: 0.9198

\* False Positive Rate: 0.0802

\* False Negative Rate: 0.0176

\* MCC: 0.7150

\* ROC-AUC: 0.9892



\## Comparison With Baselines



The threshold-tuned XGBoost model achieved high malware recall, but its false positive rate remained relatively high. The standard BiLSTM improved benign recall compared with classical ML models, but the MHSA-BiLSTM further improved the balance between malware detection and benign recognition.



The MHSA-BiLSTM reduced the false positive rate from 17.28% in BiLSTM to 8.02%, while maintaining high malware recall. This indicates that multi-head self-attention helped the model identify more informative API-call positions and distinguish benign behavior more effectively.



\## Research Significance



This result supports the FIBF temporal detection hypothesis. Sequential API-call behavior contains meaningful patterns for malware detection, and attention-enhanced sequence modeling can improve detection robustness under severe class imbalance.



The experiment also supports the use of MHSA-LSTM as a core temporal module in the proposed FIBF framework.



\## Limitation



The dataset contains general malware API-call sequences, not ransomware-only pre-encryption sequences. Therefore, the result should be described as a behavioral malware sequence baseline and supporting evidence for the FIBF temporal detection layer, not as a final ransomware-specific staging detection result.



\## Paper Usage



This result can be used in the Results section as evidence that the proposed attention-enhanced temporal model improves balanced detection performance and reduces false positives compared with classical machine learning and standard LSTM baselines.



