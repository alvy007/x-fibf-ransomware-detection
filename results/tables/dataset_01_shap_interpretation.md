\# Dataset 01 SHAP Interpretation Summary



\## Purpose



This note summarizes the SHAP explainability analysis conducted on Dataset 01 using the XGBoost classifier. The objective was to explain which static PE features contributed most strongly to the model’s ransomware/malicious classification decisions.



\## Model Used



\* Model: XGBoost

\* Dataset: Dataset 01 Kaggle PE Feature Dataset

\* Explanation Method: SHAP TreeExplainer

\* SHAP Sample Size: 1000 test samples



\## Top SHAP Features



The global SHAP ranking produced the following feature importance order:



| Rank | Feature            | Mean Absolute SHAP Value |

| ---: | ------------------ | -----------------------: |

|    1 | DllCharacteristics |                 2.250350 |

|    2 | ResourceSize       |                 0.989602 |

|    3 | Machine            |                 0.976624 |

|    4 | DebugSize          |                 0.900680 |

|    5 | MajorOSVersion     |                 0.713513 |

|    6 | IatVRA             |                 0.604229 |

|    7 | MajorLinkerVersion |                 0.590682 |

|    8 | NumberOfSections   |                 0.539698 |

|    9 | MajorImageVersion  |                 0.455951 |

|   10 | DebugRVA           |                 0.372208 |

|   11 | SizeOfStackReserve |                 0.346602 |

|   12 | ExportRVA          |                 0.179560 |

|   13 | MinorLinkerVersion |                 0.166187 |

|   14 | ExportSize         |                 0.165182 |

|   15 | BitcoinAddresses   |                 0.010853 |



\## Main Interpretation



The SHAP analysis indicates that `DllCharacteristics` has the strongest contribution to the XGBoost model’s predictions. Its mean absolute SHAP value is substantially higher than the remaining features, suggesting that PE DLL/security-related characteristics provide a major discriminative signal between benign and ransomware/malicious files in this dataset.



Other important features include `ResourceSize`, `Machine`, `DebugSize`, `MajorOSVersion`, and `IatVRA`. These features represent PE structural metadata, resource-section characteristics, target machine architecture, debug information, operating system version, and import address table-related information.



\## Comparison With Feature Importance



The SHAP result is consistent with previous tree-based feature importance analysis. Both XGBoost feature importance and SHAP identified `DllCharacteristics` as the most important feature. Random Forest also ranked `DllCharacteristics` as the strongest feature.



This consistency increases confidence that the model is learning meaningful PE structural patterns rather than relying on random noise.



\## Explainability Value



This SHAP analysis improves the transparency of the baseline ransomware classifier. Instead of only reporting high accuracy, the experiment identifies which features are driving model decisions.



This is important for cybersecurity research because black-box detection results are often insufficient for practical deployment. Security analysts need evidence about why a model classifies a file as suspicious or benign.



\## Research Use



In the final paper, this result can be used in the baseline explainability subsection. It can support the following statement:



The baseline XGBoost classifier achieved strong performance on static PE features, and SHAP analysis showed that PE structural attributes such as `DllCharacteristics`, `ResourceSize`, `Machine`, and `DebugSize` were the most influential predictors.



\## Limitation



This SHAP analysis explains static PE-feature classification only. It does not explain dynamic ransomware behavior such as:



\* rapid file encryption,

\* file write bursts,

\* registry persistence,

\* suspicious process behavior,

\* outbound data exfiltration,

\* pre-encryption staging.



Therefore, this result should be presented as a baseline XAI experiment, not as the complete FIBF explanation layer.



\## Connection to FIBF



FIBF will extend this baseline explainability in later stages by adding:



1\. SHAP explanations for behavioral features,

2\. attention-based explanations for temporal MHSA-LSTM detection,

3\. confidence-aware DQN response decisions,

4\. analyst-readable explanation reports.



\## Key Takeaway



The key takeaway is that SHAP confirms the XGBoost classifier relies mainly on PE structural metadata, especially `DllCharacteristics`, to distinguish benign and ransomware/malicious samples. This provides a transparent baseline result, while the full FIBF framework will focus on behavioral, temporal, and response-level explanations.



