\# Figure Caption List and Overleaf Figure Code for X-FIBF Paper



\## Required LaTeX Package



Add this in the Overleaf preamble:



```latex

\\usepackage{graphicx}

\\usepackage{subcaption}

```



All figures should be uploaded to Overleaf inside a folder named:



```text

figures/

```



\---



\## Fig. 1: Proposed X-FIBF Methodology Flow



\### File



```text

figures/x\_fibf\_methodology\_flow.png

```



\### Caption



```latex

\\caption{Proposed X-FIBF methodology flow integrating static PE feature analysis, dynamic API-call sequence learning, attention-based explainability, and safe file-integrity behavioral fingerprinting.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_methodology\_flow.png}

&#x20;   \\caption{Proposed X-FIBF methodology flow integrating static PE feature analysis, dynamic API-call sequence learning, attention-based explainability, and safe file-integrity behavioral fingerprinting.}

&#x20;   \\label{fig:methodology\_flow}

\\end{figure\*}

```



\### Recommended Placement



Place in Section IV: Proposed X-FIBF Methodology, near the beginning of the section.



\---



\## Fig. 2: Explainable X-FIBF Decision Logic



\### File



```text

figures/x\_fibf\_explainable\_decision\_tree.png

```



\### Caption



```latex

\\caption{Explainable X-FIBF decision logic combining temporal malware probability, attention-based evidence, and FIBF behavioral risk score for interpretable risk categorization.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_explainable\_decision\_tree.png}

&#x20;   \\caption{Explainable X-FIBF decision logic combining temporal malware probability, attention-based evidence, and FIBF behavioral risk score for interpretable risk categorization.}

&#x20;   \\label{fig:decision\_logic}

\\end{figure\*}

```



\### Recommended Placement



Place in Section IV after FIBF feature extraction and decision-fusion explanation.



\---



\## Fig. 3: Final Dynamic Detection Performance Summary



\### File



```text

figures/x\_fibf\_final\_model\_performance\_summary.png

```



\### Caption



```latex

\\caption{Final dynamic detection performance comparison among tuned machine-learning, BiLSTM, and MHSA-BiLSTM models using balanced accuracy, recall, error rates, MCC, and related metrics.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_final\_model\_performance\_summary.png}

&#x20;   \\caption{Final dynamic detection performance comparison among tuned machine-learning, BiLSTM, and MHSA-BiLSTM models using balanced accuracy, recall, error rates, MCC, and related metrics.}

&#x20;   \\label{fig:final\_model\_performance}

\\end{figure\*}

```



\### Recommended Placement



Place in Section VI after the final dynamic model comparison table.



\---



\## Fig. 4: Ablation Study Summary



\### File



```text

figures/x\_fibf\_ablation\_summary.png

```



\### Caption



```latex

\\caption{Ablation study summary showing the effect of pooling strategy and attention mechanisms on balanced accuracy, MCC, false positive rate, and false negative rate.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_ablation\_summary.png}

&#x20;   \\caption{Ablation study summary showing the effect of pooling strategy and attention mechanisms on balanced accuracy, MCC, false positive rate, and false negative rate.}

&#x20;   \\label{fig:ablation\_summary}

\\end{figure\*}

```



\### Recommended Placement



Place in Section VI under the ablation study subsection.



\---



\## Fig. 5: Advanced Evaluation and Reliability Summary



\### File



```text

figures/x\_fibf\_calibration\_and\_reliability\_summary.png

```



\### Caption



```latex

\\caption{Advanced evaluation and reliability summary of the final MHSA-BiLSTM model, including ROC-AUC, PR-AUC, calibration indicators, and confidence-based error behavior.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_calibration\_and\_reliability\_summary.png}

&#x20;   \\caption{Advanced evaluation and reliability summary of the final MHSA-BiLSTM model, including ROC-AUC, PR-AUC, calibration indicators, and confidence-based error behavior.}

&#x20;   \\label{fig:calibration\_reliability}

\\end{figure\*}

```



\### Recommended Placement



Place in Section VI under advanced evaluation and calibration.



\---



\## Fig. 6: Attention-Based Explainability Visualization



\### Option A File



Use one combined attention figure if available:



```text

figures/dataset\_02\_attention\_combined\_samples.png

```



If combined figure is not available, use selected heatmaps or line plots.



\### Recommended Individual Files



```text

figures/dataset\_02\_attention\_heatmap\_correct\_malware\_high\_confidence.png

figures/dataset\_02\_attention\_heatmap\_correct\_benign\_high\_confidence.png

figures/dataset\_02\_attention\_heatmap\_false\_positive\_benign\_as\_malware.png

figures/dataset\_02\_attention\_heatmap\_false\_negative\_malware\_as\_benign.png

```



\### Caption for Combined Figure



```latex

\\caption{Attention-based explainability examples for the MHSA-BiLSTM model, showing temporal API-call regions that contributed to correct malware prediction, correct benign prediction, false positive, and false negative cases.}

```



\### LaTeX Code for Four Subfigures



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\begin{subfigure}{0.48\\textwidth}

&#x20;       \\centering

&#x20;       \\includegraphics\[width=\\linewidth]{figures/dataset\_02\_attention\_heatmap\_correct\_malware\_high\_confidence.png}

&#x20;       \\caption{Correct malware}

&#x20;       \\label{fig:attn\_correct\_malware}

&#x20;   \\end{subfigure}

&#x20;   \\hfill

&#x20;   \\begin{subfigure}{0.48\\textwidth}

&#x20;       \\centering

&#x20;       \\includegraphics\[width=\\linewidth]{figures/dataset\_02\_attention\_heatmap\_correct\_benign\_high\_confidence.png}

&#x20;       \\caption{Correct benign}

&#x20;       \\label{fig:attn\_correct\_benign}

&#x20;   \\end{subfigure}



&#x20;   \\vspace{0.15cm}



&#x20;   \\begin{subfigure}{0.48\\textwidth}

&#x20;       \\centering

&#x20;       \\includegraphics\[width=\\linewidth]{figures/dataset\_02\_attention\_heatmap\_false\_positive\_benign\_as\_malware.png}

&#x20;       \\caption{False positive}

&#x20;       \\label{fig:attn\_false\_positive}

&#x20;   \\end{subfigure}

&#x20;   \\hfill

&#x20;   \\begin{subfigure}{0.48\\textwidth}

&#x20;       \\centering

&#x20;       \\includegraphics\[width=\\linewidth]{figures/dataset\_02\_attention\_heatmap\_false\_negative\_malware\_as\_benign.png}

&#x20;       \\caption{False negative}

&#x20;       \\label{fig:attn\_false\_negative}

&#x20;   \\end{subfigure}



&#x20;   \\caption{Attention-based explainability examples for the MHSA-BiLSTM model, showing temporal API-call regions that contributed to correct malware prediction, correct benign prediction, false positive, and false negative cases.}

&#x20;   \\label{fig:attention\_xai}

\\end{figure\*}

```



\### Recommended Placement



Place in Section VI under attention-based explainability results.



\---



\## Fig. 7: Safe FIBF Host vs VM Validation Summary



\### File



```text

figures/x\_fibf\_host\_vm\_validation\_summary.png

```



\### Caption



```latex

\\caption{Controlled safe FIBF validation summary comparing host Windows and Ubuntu VirtualBox VM executions in terms of captured file-system events and tuned threshold-based detection behavior.}

```



\### LaTeX Code



```latex

\\begin{figure\*}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=0.95\\textwidth]{figures/x\_fibf\_host\_vm\_validation\_summary.png}

&#x20;   \\caption{Controlled safe FIBF validation summary comparing host Windows and Ubuntu VirtualBox VM executions in terms of captured file-system events and tuned threshold-based detection behavior.}

&#x20;   \\label{fig:host\_vm\_validation}

\\end{figure\*}

```



\### Recommended Placement



Place in Section VI under Host vs VM FIBF validation.



\---



\## Fig. 8: VM FIBF Risk-Score Timeline



\### File



```text

figures/vm\_fibf\_risk\_score\_timeline.png

```



\### Caption



```latex

\\caption{VM-based FIBF risk-score timeline showing separation between benign and suspicious activity windows under controlled harmless file-system simulation.}

```



\### LaTeX Code



```latex

\\begin{figure}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=\\columnwidth]{figures/vm\_fibf\_risk\_score\_timeline.png}

&#x20;   \\caption{VM-based FIBF risk-score timeline showing separation between benign and suspicious activity windows under controlled harmless file-system simulation.}

&#x20;   \\label{fig:vm\_fibf\_risk\_timeline}

\\end{figure}

```



\### Recommended Placement



Place in Section VI after the host-vs-VM comparison discussion.



\---



\## Fig. 9: VM FIBF Threshold Sweep



\### File



```text

figures/vm\_fibf\_threshold\_sweep.png

```



\### Caption



```latex

\\caption{Threshold-sweep analysis of the VM-based FIBF validation showing the selected operating threshold for separating benign and suspicious windows in the controlled simulation.}

```



\### LaTeX Code



```latex

\\begin{figure}\[t]

&#x20;   \\centering

&#x20;   \\includegraphics\[width=\\columnwidth]{figures/vm\_fibf\_threshold\_sweep.png}

&#x20;   \\caption{Threshold-sweep analysis of the VM-based FIBF validation showing the selected operating threshold for separating benign and suspicious windows in the controlled simulation.}

&#x20;   \\label{fig:vm\_fibf\_threshold\_sweep}

\\end{figure}

```



\### Recommended Placement



Use only if page space allows. Otherwise, keep as supplementary/appendix figure.



\---



\## Figure Selection for Main Paper



If page length becomes too high, use these main figures only:



1\. Fig. 1: Proposed X-FIBF Methodology Flow

2\. Fig. 2: Explainable Decision Logic

3\. Fig. 3: Final Model Performance Summary

4\. Fig. 4: Ablation Study Summary

5\. Fig. 5: Calibration and Reliability Summary

6\. Fig. 6: Attention XAI

7\. Fig. 7: Host vs VM Validation Summary



Move VM risk timeline and threshold sweep to appendix/supplementary material.



\---



\## Figure Upload Checklist for Overleaf



Upload the following files into the Overleaf `figures/` folder:



```text

x\_fibf\_methodology\_flow.png

x\_fibf\_explainable\_decision\_tree.png

x\_fibf\_final\_model\_performance\_summary.png

x\_fibf\_ablation\_summary.png

x\_fibf\_calibration\_and\_reliability\_summary.png

x\_fibf\_host\_vm\_validation\_summary.png

dataset\_02\_attention\_heatmap\_correct\_malware\_high\_confidence.png

dataset\_02\_attention\_heatmap\_correct\_benign\_high\_confidence.png

dataset\_02\_attention\_heatmap\_false\_positive\_benign\_as\_malware.png

dataset\_02\_attention\_heatmap\_false\_negative\_malware\_as\_benign.png

vm\_fibf\_risk\_score\_timeline.png

vm\_fibf\_threshold\_sweep.png

```



