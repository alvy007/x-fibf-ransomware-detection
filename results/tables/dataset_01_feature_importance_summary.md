\# Dataset 01 Feature Importance Summary



\## Purpose



This note summarizes the feature importance analysis conducted on Dataset 01 using Random Forest, XGBoost, and LightGBM. The purpose of this step is to identify which static PE features contributed most strongly to ransomware/malicious classification.



\## Models Used



Feature importance was extracted from three tree-based models:



1\. Random Forest

2\. XGBoost

3\. LightGBM



\## Top Important Features



Across the three models, the most influential features were:



\* DllCharacteristics

\* ResourceSize

\* DebugSize

\* DebugRVA

\* MajorLinkerVersion

\* MajorOSVersion

\* IatVRA

\* NumberOfSections

\* Machine

\* SizeOfStackReserve



\## Random Forest Interpretation



Random Forest ranked the following features as most important:



1\. DllCharacteristics

2\. MajorLinkerVersion

3\. DebugSize

4\. DebugRVA

5\. ResourceSize

6\. MajorOSVersion

7\. NumberOfSections

8\. Machine

9\. IatVRA

10\. SizeOfStackReserve



The strongest feature was DllCharacteristics, suggesting that PE security and DLL loading attributes are important indicators for distinguishing benign and malicious PE samples.



\## XGBoost Interpretation



XGBoost ranked the following features as most important:



1\. DllCharacteristics

2\. MajorOSVersion

3\. DebugSize

4\. Machine

5\. ResourceSize

6\. NumberOfSections

7\. MajorLinkerVersion

8\. MajorImageVersion

9\. DebugRVA

10\. SizeOfStackReserve



XGBoost also identified DllCharacteristics as the strongest feature. This consistency across Random Forest and XGBoost increases confidence that this feature is genuinely discriminative in this dataset.



\## LightGBM Interpretation



LightGBM ranked the following features as most important:



1\. ResourceSize

2\. IatVRA

3\. DllCharacteristics

4\. MajorLinkerVersion

5\. DebugRVA

6\. NumberOfSections

7\. ExportRVA

8\. MinorLinkerVersion

9\. ExportSize

10\. MajorImageVersion



LightGBM assigned high importance to ResourceSize and IatVRA, suggesting that resource-section characteristics and import address table-related information also carry strong classification signals.



\## Overall Interpretation



The feature importance analysis shows that static PE metadata contains strong signals for distinguishing benign and ransomware/malicious samples. Features related to DLL characteristics, resource size, debug information, linker version, import address table location, and section structure were repeatedly identified as important.



This indicates that ransomware or malicious PE files may exhibit structural differences from benign files. These differences can be effectively captured by tree-based ensemble models.



\## Research Use



This result supports the baseline static-feature classification experiment. It also provides an explainability component for Dataset 01 by showing which features influenced the model decisions.



In the final paper, this result can be presented as:



\* a baseline feature importance analysis,

\* an initial explainability experiment,

\* evidence that model predictions are not entirely black-box,

\* a motivation for adding stronger SHAP-based explanations in the next step.



\## Limitation



This feature importance analysis is based on static PE features only. It does not explain dynamic ransomware behavior such as file encryption, file write bursts, registry manipulation during execution, or network exfiltration.



Therefore, this result should not be presented as the full FIBF explanation layer. It should be described as a baseline XAI step for static-feature ransomware classification.



\## Connection to FIBF



FIBF aims to extend beyond static PE classification by using:



1\. behavioral fingerprints,

2\. temporal staging detection,

3\. exfiltration-aware features,

4\. DQN-based response,

5\. SHAP and attention-based explanation.



Dataset 01 feature importance provides the first explainability baseline, while later datasets will be used to evaluate behavioral and temporal explanations.



