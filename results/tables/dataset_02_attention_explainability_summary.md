\# Dataset 02 MHSA-BiLSTM Attention Explainability Summary



\## Purpose



This analysis explains the behavior of the trained MHSA-BiLSTM model using attention-weight visualization. The goal is to identify which API-call positions received higher attention during prediction and to provide an interpretable view of the temporal detection layer.



\## Method



The trained MHSA-BiLSTM model was loaded from the saved checkpoint. Four representative test samples were selected:



1\. Correctly classified high-confidence malware sample

2\. Correctly classified high-confidence benign sample

3\. False positive sample, where benign was predicted as malware

4\. False negative sample, where malware was predicted as benign



For each selected sample, attention weights were extracted from the multi-head self-attention layer. The attention weights were averaged across attention heads and query positions to estimate the relative importance of each API-call position.



\## Generated Outputs



The following explanation files were generated:



\### CSV Tables



\* dataset\_02\_attention\_correct\_malware\_high\_confidence.csv

\* dataset\_02\_attention\_correct\_benign\_high\_confidence.csv

\* dataset\_02\_attention\_false\_positive\_benign\_as\_malware.csv

\* dataset\_02\_attention\_false\_negative\_malware\_as\_benign.csv

\* dataset\_02\_attention\_combined\_samples.csv



\### Figures



\* Attention line plot for correct malware

\* Attention heatmap for correct malware

\* Attention line plot for correct benign

\* Attention heatmap for correct benign

\* Attention line plot for false positive

\* Attention heatmap for false positive

\* Attention line plot for false negative

\* Attention heatmap for false negative



\## Correct Malware Explanation



For the correctly classified malware sample, the model predicted malware with very high confidence.



\* True label: malware

\* Predicted label: malware

\* Malware probability: 0.999992



The top attention positions included repeated occurrences of API token 65 at positions 67, 60, 47, 42, 64, 57, and 35. The model also focused on token 158 at position 21 and token 159 at position 84.



This suggests that the model identified a repeated API-call pattern as highly informative for malware detection. The attention distribution indicates that the model did not rely on a single token only, but emphasized multiple positions across the sequence.



\## Correct Benign Explanation



For the correctly classified benign sample, the model predicted benign with very high confidence.



\* True label: benign

\* Predicted label: benign

\* Malware probability: 0.000012



The strongest attention positions were around positions 70 to 75, especially API tokens 208, 35, and 215. The model also attended to positions 95, 96, 66, and 68.



This indicates that the model learned a benign-like API-call sequence pattern and assigned very low malware probability. The attention weights provide evidence that the prediction was based on specific temporal positions rather than random output.



\## False Positive Explanation



For the false positive sample, the input was benign but the model predicted malware with high confidence.



\* True label: benign

\* Predicted label: malware

\* Malware probability: 0.995959



The top attention positions included token 65 at position 65, token 208 at positions 1 and 3, token 35 at positions 70, 72, and 74, and token 215 at position 97.



This suggests that the benign sample contained an API-call pattern that resembled malware-like behavior learned by the model. The high attention on token 65 is important because token 65 was also highly attended in the correctly classified malware sample. This may explain why the model misclassified this benign sample as malware.



\## False Negative Explanation



For the false negative sample, the input was malware but the model predicted benign.



\* True label: malware

\* Predicted label: benign

\* Malware probability: 0.003103



The model focused strongly on positions 73 to 78 and tokens 208, 35, 215, 158, 243, and 286. Some of these tokens also appeared in the correctly classified benign sample.



This suggests that the malware sample may contain benign-like API-call patterns, or the most malicious indicators were not sufficiently emphasized by the attention layer. This explains why the model assigned a very low malware probability and misclassified the sample as benign.



\## Key Interpretation



The attention analysis shows that the MHSA-BiLSTM model learns position-sensitive API-call patterns. Correct malware and correct benign samples show different attention distributions, while false positive and false negative samples reveal where the model becomes confused.



The false positive case suggests that some benign samples may contain API-call patterns that resemble malware behavior. The false negative case suggests that some malware samples may contain benign-like API-call sequences or weak malicious signals.



\## Research Significance



This analysis supports the explainability component of the FIBF framework. It shows that the attention-enhanced temporal detection layer can provide interpretable evidence about which API-call positions influenced the model decision.



In the final paper, this can be used as an XAI subsection showing that the model is not only accurate but also partially explainable through attention-based visualization.



\## Limitation



Attention weights should not be interpreted as complete causal explanations. They show which sequence positions the model emphasized, but they do not fully prove why the model made the decision. Therefore, attention visualization should be combined with other explainability methods such as SHAP, feature attribution, or rule-based behavioral interpretation in future work.



\## Connection to FIBF



This attention analysis directly supports the proposed FIBF temporal detection layer. In the complete FIBF framework, the attention module can help security analysts understand which behavioral events triggered a suspicious or malicious classification.



For future ransomware-specific datasets, the same method can be applied to identify whether the model focuses on pre-encryption staging, file enumeration, registry modification, network exfiltration, or encryption-related API-call patterns.



\## Key Takeaway



The MHSA-BiLSTM attention visualization demonstrates that attention-enhanced sequence modeling provides both strong detection performance and useful interpretability. This strengthens the justification for using MHSA-LSTM as the temporal behavioral detection module in the FIBF framework.



