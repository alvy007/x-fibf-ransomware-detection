\# Day 5 Final Summary: Attention-Based XAI for MHSA-BiLSTM



\## Completed Work



Day 5 focused on explainability analysis for the trained MHSA-BiLSTM model using attention weights.



The trained attention-enhanced temporal model was loaded successfully, and attention weights were extracted from the multi-head self-attention layer. Four representative samples were selected from the test set:



1\. Correctly classified high-confidence malware sample

2\. Correctly classified high-confidence benign sample

3\. False positive sample

4\. False negative sample



For each sample, attention weights were converted into position-wise importance scores and visualized using line plots and attention heatmaps.



\## Generated Files



\### Attention CSV Files



\* dataset\_02\_attention\_correct\_malware\_high\_confidence.csv

\* dataset\_02\_attention\_correct\_benign\_high\_confidence.csv

\* dataset\_02\_attention\_false\_positive\_benign\_as\_malware.csv

\* dataset\_02\_attention\_false\_negative\_malware\_as\_benign.csv

\* dataset\_02\_attention\_combined\_samples.csv



\### Attention Figures



\* dataset\_02\_attention\_line\_correct\_malware\_high\_confidence.png

\* dataset\_02\_attention\_heatmap\_correct\_malware\_high\_confidence.png

\* dataset\_02\_attention\_line\_correct\_benign\_high\_confidence.png

\* dataset\_02\_attention\_heatmap\_correct\_benign\_high\_confidence.png

\* dataset\_02\_attention\_line\_false\_positive\_benign\_as\_malware.png

\* dataset\_02\_attention\_heatmap\_false\_positive\_benign\_as\_malware.png

\* dataset\_02\_attention\_line\_false\_negative\_malware\_as\_benign.png

\* dataset\_02\_attention\_heatmap\_false\_negative\_malware\_as\_benign.png



\## Key Findings



The attention visualization showed that the MHSA-BiLSTM model focuses on specific API-call positions during classification. For high-confidence malware detection, the model repeatedly attended to API token 65 across several sequence positions. For high-confidence benign detection, attention was concentrated around positions 70 to 75, especially on tokens 208, 35, and 215.



The false positive case showed that a benign sample was classified as malware because it contained attention patterns similar to the correctly detected malware sample. The false negative case showed that a malware sample was classified as benign because the attention distribution focused on benign-like token patterns.



\## Research Importance



This result supports the explainability component of the FIBF framework. It shows that the temporal detection layer can provide interpretable evidence by highlighting important API-call positions.



The attention-based explanation is useful for:



\* understanding why a sample was classified as malware or benign,

\* analyzing false positives,

\* analyzing false negatives,

\* supporting model transparency,

\* connecting sequence-level detection with behavioral interpretation.



\## Limitation



Attention weights provide useful interpretability, but they should not be treated as complete causal explanations. They show which positions were emphasized by the model, but further explainability methods such as SHAP, Integrated Gradients, or behavioral API mapping should be added in future work.



\## Conclusion



Day 5 successfully added an explainability layer to the MHSA-BiLSTM temporal detection model. This strengthens the FIBF framework by combining detection performance with interpretable attention-based analysis.



