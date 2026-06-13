\# X-FIBF IEEE Paper Assembly Plan



\## 1. Target Formatting Style



The final paper will follow an IEEE two-column research-paper structure inspired by the uploaded IEEE Access-style reference paper, but the content will be fully adapted to the X-FIBF ransomware-detection project.



The reference paper structure is used only as a formatting and organization guide. The topic, methodology, results, figures, tables, and technical claims will be based entirely on the X-FIBF project.



\## 2. Proposed Final Title



\*\*X-FIBF: Explainable File Integrity Behavioral Fingerprinting and Temporal API-Call Learning for Ransomware Detection\*\*



Alternative shorter title:



\*\*X-FIBF: Explainable Temporal and File-Integrity Behavioral Fingerprinting for Ransomware Detection\*\*



\## 3. Final Paper Structure



\### Title, Authors, Abstract, and Index Terms



Source file:



\* `paper\\draft\\abstract\_and\_introduction\_final.md`



LaTeX chunk:



\* Chunk 1



Required components:



\* Title

\* Author block

\* Abstract

\* Index Terms



Figures:



\* None



Tables:



\* None



\---



\## I. Introduction



Source file:



\* `paper\\draft\\abstract\_and\_introduction\_final.md`



Purpose:



\* Introduce ransomware problem

\* Discuss limitations of static-only and black-box detection

\* Explain need for temporal API-call modeling

\* Explain need for safe behavioral validation

\* Present X-FIBF contributions

\* Provide paper organization



LaTeX chunk:



\* Chunk 2



Figures:



\* None



Tables:



\* None



\---



\## II. Background and Related Work



Source file:



\* `paper\\draft\\related\_work\_and\_research\_gap\_final.md`



Subsections:



\* Static Feature-Based Ransomware and Malware Detection

\* Dynamic Analysis and API-Call Sequence-Based Detection

\* Deep Learning for Temporal Malware Detection

\* Explainable AI in Malware and Ransomware Detection

\* Behavioral Fingerprinting and File Integrity Monitoring

\* Reinforcement Learning and Adaptive Response

\* Research Gap

\* Positioning of the Proposed X-FIBF Framework



LaTeX chunk:



\* Chunk 3



Figures:



\* None



Tables to generate:



\* Table: Comparison with Existing Work



\---



\## III. Dataset and Preprocessing



Source files:



\* `paper\\draft\\methodology\_and\_experimental\_setup.md`

\* Dataset metadata from processed folders

\* Existing experiment notes



Subsections:



\* Static PE Feature Dataset

\* Dynamic API-Call Sequence Dataset

\* Safe FIBF Simulation Data

\* Preprocessing and Splitting

\* Class Imbalance Consideration



LaTeX chunk:



\* Chunk 4



Figures:



\* Optional class-distribution figure if needed



Tables to include:



\* Table I: Dataset Summary

\* Table II: API-Call Dataset Split Distribution

\* Table III: FIBF Host and VM Event Summary



Data to include:



Static PE dataset:



\* Samples: 62,485

\* Columns: 18

\* Benign: 27,118

\* Malicious/Ransomware: 35,367

\* No missing values

\* No duplicates



API-call dataset:



\* Samples after duplicate removal: 43,872

\* Sequence length: 100

\* Vocabulary size: 307

\* Benign: 1,075

\* Malware: 42,797

\* Train: 30,710

\* Validation: 6,581

\* Test: 6,581



FIBF simulation:



\* Host raw events: 452

\* VM raw events: 614

\* Host threshold: 0.55

\* VM threshold: 0.55



\---



\## IV. Proposed X-FIBF Methodology



Source file:



\* `paper\\draft\\methodology\_and\_experimental\_setup.md`



Subsections:



\* Overview of X-FIBF

\* Static PE Baseline Branch

\* API-Call Temporal Detection Branch

\* MHSA-BiLSTM Architecture

\* Attention-Based Explainability

\* FIBF Feature Extraction

\* Explainable Decision Fusion

\* Safety-Aware Behavioral Validation



LaTeX chunk:



\* Chunk 5



Figures:



\* Fig. 1: `paper\\figures\\x\_fibf\_methodology\_flow.png`

\* Fig. 2: `paper\\figures\\x\_fibf\_explainable\_decision\_tree.png`



Algorithms:



\* Algorithm 1: MHSA-BiLSTM Training and Evaluation

\* Algorithm 2: FIBF Window-Level Risk Scoring and Threshold Decision



Equations:



\* Binary label conversion

\* Attention mechanism

\* Binary cross entropy

\* FIBF risk score

\* Threshold decision rule



\---



\## V. Experimental Design



Source files:



\* `paper\\draft\\methodology\_and\_experimental\_setup.md`

\* `paper\\draft\\results\_and\_discussion\_final.md`

\* Colab experiment notes



Subsections:



\* Experimental Environment

\* Model Training Setup

\* Evaluation Metrics

\* Threshold Tuning Protocol

\* Ablation Study Protocol

\* Multi-Seed Stability Protocol

\* Calibration and Reliability Evaluation

\* VM-Based FIBF Validation Protocol



LaTeX chunk:



\* Chunk 6



Figures:



\* None or optional



Tables:



\* Table: Final MHSA-BiLSTM Hyperparameters

\* Table: Evaluation Metrics Definition



Environment details:



\* Local Windows environment

\* Google Colab Tesla T4 GPU

\* Ubuntu VirtualBox VM

\* Python, PyTorch, Scikit-learn, XGBoost, LightGBM, Watchdog



\---



\## VI. Results and Discussion



Source file:



\* `paper\\draft\\results\_and\_discussion\_final.md`



Subsections:



\* Static PE Feature Baseline Results

\* Dynamic API-Call Baseline Results

\* BiLSTM and MHSA-BiLSTM Results

\* Confusion Matrix Analysis

\* Ablation Study

\* Multi-Seed Stability

\* Advanced Evaluation and Calibration

\* Confidence-Based Error Analysis

\* Attention-Based Explainability

\* Safe FIBF Host Simulation

\* Ubuntu VM FIBF Validation

\* Host vs VM Comparison

\* Practical Implications

\* Limitations



LaTeX chunk:



\* Chunk 7



Figures:



\* Fig. 3: `paper\\figures\\x\_fibf\_final\_model\_performance\_summary.png`

\* Fig. 4: `paper\\figures\\x\_fibf\_ablation\_summary.png`

\* Fig. 5: `paper\\figures\\x\_fibf\_calibration\_and\_reliability\_summary.png`

\* Fig. 6: Attention XAI figure or selected heatmap/line plot

\* Fig. 7: `paper\\figures\\x\_fibf\_host\_vm\_validation\_summary.png`

\* Fig. 8: `paper\\figures\\vm\_fibf\_risk\_score\_timeline.png` or `paper\\figures\\vm\_fibf\_threshold\_sweep.png`



Tables:



\* Static PE Baseline Results

\* Dynamic API-Call Baseline Results

\* Final Dynamic Detection Model Comparison

\* Confusion Matrix

\* Ablation Study Results

\* Multi-Seed Stability Results

\* Advanced Evaluation and Calibration Results

\* Confidence-Based Error Analysis

\* Host vs VM FIBF Validation Comparison



\---



\## VII. Safety, Limitations, and Future Work



Source file:



\* `paper\\draft\\conclusion\_and\_future\_work\_final.md`



Purpose:



\* Clearly state no real ransomware was executed

\* Discuss controlled simulation limitation

\* Discuss API-call dataset imbalance

\* Discuss attention limitation

\* Discuss environment-specific FIBF calibration

\* Future work: larger datasets, sandbox traces, real-time deployment, DQN response layer, adversarial robustness



LaTeX chunk:



\* Chunk 8



Figures:



\* None



Tables:



\* Optional limitation table



\---



\## VIII. Conclusion



Source file:



\* `paper\\draft\\conclusion\_and\_future\_work\_final.md`



Purpose:



\* Summarize X-FIBF contributions

\* Summarize best model results

\* Summarize explainability and VM validation

\* Avoid overclaiming



LaTeX chunk:



\* Chunk 8



\---



\## Appendix A: Reproducibility Artifacts



Purpose:



\* Optional short appendix if page limit allows



Possible content:



\* Project folder structure

\* Artifact list

\* Sample FIBF window features

\* GitHub/Code availability placeholder



Source files:



\* `paper\\notes\\final\_project\_inventory.md`

\* `paper\\notes\\vm\_fibf\_validation\_comparison.md`



LaTeX chunk:



\* Chunk 9 or optional



\---



\## References



LaTeX file:



\* `references.bib`



Need BibTeX for:



\* Ransomware surveys

\* Dynamic ransomware detection

\* MHSA/LSTM/attention

\* XAI: SHAP, LIME, Integrated Gradients if used

\* Reinforcement-learning ransomware response

\* Dataset references if available



LaTeX chunk:



\* Chunk 9



\---



\## 4. Final Figure Order



1\. \*\*Fig. 1:\*\* Proposed X-FIBF methodology flow

&#x20;  File: `x\_fibf\_methodology\_flow.png`



2\. \*\*Fig. 2:\*\* Explainable X-FIBF decision logic

&#x20;  File: `x\_fibf\_explainable\_decision\_tree.png`



3\. \*\*Fig. 3:\*\* Final dynamic detection performance summary

&#x20;  File: `x\_fibf\_final\_model\_performance\_summary.png`



4\. \*\*Fig. 4:\*\* Ablation study summary

&#x20;  File: `x\_fibf\_ablation\_summary.png`



5\. \*\*Fig. 5:\*\* Advanced evaluation and reliability summary

&#x20;  File: `x\_fibf\_calibration\_and\_reliability\_summary.png`



6\. \*\*Fig. 6:\*\* Attention-based explainability visualization

&#x20;  File: selected attention heatmap/line image



7\. \*\*Fig. 7:\*\* Safe FIBF host vs VM validation summary

&#x20;  File: `x\_fibf\_host\_vm\_validation\_summary.png`



8\. \*\*Fig. 8:\*\* FIBF VM risk-score timeline or threshold sweep

&#x20;  File: `vm\_fibf\_risk\_score\_timeline.png` or `vm\_fibf\_threshold\_sweep.png`



\---



\## 5. Required Tables Before Final LaTeX



1\. Dataset Summary Table

2\. API-Call Split Distribution Table

3\. Hyperparameter Table

4\. Static PE Baseline Table

5\. API-Call Baseline Table

6\. Final Dynamic Model Comparison Table

7\. Ablation Study Table

8\. Multi-Seed Stability Table

9\. Advanced Evaluation Table

10\. Host vs VM FIBF Validation Table

11\. Existing Work Comparison Table



\---



\## 6. Overleaf Chunk Plan



The paper will be written into Overleaf in chunks.



\### Chunk 1



\* IEEEtran preamble

\* Title

\* Authors

\* Abstract

\* Index Terms



\### Chunk 2



\* Introduction



\### Chunk 3



\* Related Work



\### Chunk 4



\* Dataset and Preprocessing



\### Chunk 5



\* Proposed Methodology

\* Equations

\* Algorithms

\* Methodology figures



\### Chunk 6



\* Experimental Design



\### Chunk 7



\* Results and Discussion

\* Tables

\* Result figures



\### Chunk 8



\* Safety, Limitations, Future Work

\* Conclusion



\### Chunk 9



\* Appendix if needed

\* references.bib



\### Chunk 10



\* Final compile fixes

\* Figure placement fixes

\* Table width fixes

\* Citation cleanup



\---



\## 7. Claim Control Rules



Use strong but honest claims:



Allowed:



\* “controlled VM-based validation”

\* “safe dummy file-system activity”

\* “temporal API-call detection”

\* “attention-based interpretability”

\* “promising hybrid framework”

\* “reproducible controlled pipeline”



Avoid:



\* “detects all ransomware”

\* “perfect ransomware detection”

\* “real-world deployment ready”

\* “guaranteed prevention”

\* “universal ransomware defense”



\---



\## 8. Immediate Next Files to Generate



1\. `paper\\notes\\algorithm\_blocks\_for\_latex.md`

2\. `paper\\notes\\latex\_tables\_ready.md`

3\. `paper\\notes\\figure\_caption\_list.md`

4\. `paper\\notes\\comparison\_with\_existing\_work.md`

5\. `references.bib`



