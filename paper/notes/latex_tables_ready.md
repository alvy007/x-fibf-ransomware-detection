\# LaTeX-Ready Tables for X-FIBF IEEE Paper



\## Required LaTeX Packages



Add these in the Overleaf preamble:



```latex

\\usepackage{booktabs}

\\usepackage{multirow}

\\usepackage{array}

\\usepackage{makecell}

\\usepackage{graphicx}

\\usepackage{tabularx}

\\usepackage{adjustbox}

```



\---



\## Table 1: Dataset Summary



```latex

\\begin{table}\[t]

\\centering

\\caption{Summary of datasets and validation sources used in this study.}

\\label{tab:dataset\_summary}

\\begin{adjustbox}{width=\\columnwidth}

\\begin{tabular}{lcccc}

\\toprule

\\textbf{Data Source} \& \\textbf{Samples/Events} \& \\textbf{Features/Length} \& \\textbf{Benign} \& \\textbf{Malware/Suspicious} \\\\

\\midrule

Static PE Dataset \& 62,485 samples \& 18 PE features \& 27,118 \& 35,367 \\\\

API-Call Dataset \& 43,872 samples \& 100-token sequences \& 1,075 \& 42,797 \\\\

Host FIBF Simulation \& 452 events \& File-system events \& 96 events \& 356 events \\\\

Ubuntu VM FIBF Simulation \& 614 events \& File-system events \& 134 events \& 480 events \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table}

```



\---



\## Table 2: API-Call Dataset Split Distribution



```latex

\\begin{table}\[t]

\\centering

\\caption{Train, validation, and test distribution of the API-call sequence dataset.}

\\label{tab:api\_split}

\\begin{tabular}{lccc}

\\toprule

\\textbf{Split} \& \\textbf{Total Samples} \& \\textbf{Benign} \& \\textbf{Malware} \\\\

\\midrule

Training \& 30,710 \& 752 \& 29,958 \\\\

Validation \& 6,581 \& 161 \& 6,420 \\\\

Test \& 6,581 \& 162 \& 6,419 \\\\

\\bottomrule

\\end{tabular}

\\end{table}

```



\---



\## Table 3: Final MHSA-BiLSTM Hyperparameters



```latex

\\begin{table}\[t]

\\centering

\\caption{Hyperparameter configuration of the final MHSA-BiLSTM model.}

\\label{tab:hyperparameters}

\\begin{tabular}{lc}

\\toprule

\\textbf{Hyperparameter} \& \\textbf{Value} \\\\

\\midrule

Sequence length \& 100 \\\\

Vocabulary size \& 307 \\\\

Embedding dimension \& 128 \\\\

BiLSTM hidden dimension \& 128 \\\\

Attention heads \& 8 \\\\

Dropout \& 0.30 \\\\

Training epochs \& 15 \\\\

Best epoch \& 14 \\\\

Loss function \& Binary cross-entropy \\\\

Primary device \& Tesla T4 GPU \\\\

Framework \& PyTorch \\\\

\\bottomrule

\\end{tabular}

\\end{table}

```



\---



\## Table 4: Static PE Feature Baseline Results



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Static PE feature-based baseline results.}

\\label{tab:static\_pe\_results}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lcccccccc}

\\toprule

\\textbf{Model} \& \\textbf{Accuracy} \& \\textbf{Precision} \& \\textbf{Recall} \& \\textbf{F1-score} \& \\textbf{ROC-AUC} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{Latency/sample} \\\\

\\midrule

Logistic Regression \& 0.8954 \& 0.9200 \& 0.8929 \& 0.9063 \& 0.9402 \& 0.1013 \& 0.1071 \& 0.0004 ms \\\\

Random Forest \& 0.9971 \& 0.9964 \& 0.9985 \& 0.9975 \& 0.9995 \& 0.0047 \& 0.0015 \& 0.0125 ms \\\\

XGBoost \& 0.9966 \& 0.9966 \& 0.9974 \& 0.9970 \& 0.9997 \& 0.0044 \& 0.0026 \& 0.0026 ms \\\\

LightGBM \& 0.9970 \& 0.9968 \& 0.9979 \& 0.9974 \& 0.9996 \& 0.0042 \& 0.0021 \& 0.0056 ms \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 5: Dynamic API-Call Baseline Results



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Dynamic API-call sequence baseline results using classical machine-learning models.}

\\label{tab:api\_baseline\_results}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lcccccccc}

\\toprule

\\textbf{Model} \& \\textbf{Accuracy} \& \\textbf{Balanced Acc.} \& \\textbf{Malware Recall} \& \\textbf{Benign Recall} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{MCC} \& \\textbf{ROC-AUC} \\\\

\\midrule

Logistic Regression \& 0.8728 \& 0.8385 \& 0.8746 \& 0.8025 \& 0.1975 \& 0.1254 \& 0.3005 \& 0.9069 \\\\

Random Forest \& 0.9847 \& 0.7334 \& 0.9977 \& 0.4691 \& 0.5309 \& 0.0023 \& 0.6194 \& 0.9826 \\\\

XGBoost \& 0.9872 \& 0.8430 \& 0.9947 \& 0.6914 \& 0.3086 \& 0.0053 \& 0.7218 \& 0.9768 \\\\

LightGBM \& 0.9883 \& 0.8406 \& 0.9959 \& 0.6852 \& 0.3148 \& 0.0041 \& 0.7392 \& 0.9697 \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 6: Threshold-Tuned API-Call Baseline Results



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Threshold-tuned dynamic API-call baseline results.}

\\label{tab:tuned\_api\_baseline}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lccccccccc}

\\toprule

\\textbf{Model} \& \\textbf{Threshold} \& \\textbf{Accuracy} \& \\textbf{Balanced Acc.} \& \\textbf{Malware Recall} \& \\textbf{Benign Recall} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{MCC} \& \\textbf{ROC-AUC} \\\\

\\midrule

XGBoost \& 0.65 \& 0.9847 \& 0.8748 \& 0.9903 \& 0.7593 \& 0.2407 \& 0.0097 \& 0.7027 \& 0.9768 \\\\

LightGBM \& 0.60 \& 0.9877 \& 0.8433 \& 0.9952 \& 0.6914 \& 0.3086 \& 0.0048 \& 0.7296 \& 0.9697 \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 7: Final Dynamic Detection Model Comparison



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Final dynamic detection model comparison.}

\\label{tab:final\_dynamic\_comparison}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lccccccccc}

\\toprule

\\textbf{Model} \& \\textbf{Accuracy} \& \\textbf{Balanced Acc.} \& \\textbf{Malware Recall} \& \\textbf{Benign Recall} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{MCC} \& \\textbf{ROC-AUC} \& \\textbf{Latency/sample} \\\\

\\midrule

XGBoost Tuned \& 0.9847 \& 0.8748 \& 0.9903 \& 0.7593 \& 0.2407 \& 0.0097 \& 0.7027 \& 0.9768 \& -- \\\\

BiLSTM \& 0.9690 \& 0.8999 \& 0.9726 \& 0.8272 \& 0.1728 \& 0.0274 \& 0.5849 \& 0.9667 \& 0.1373 ms \\\\

MHSA-BiLSTM Local \& 0.9809 \& 0.9511 \& 0.9824 \& 0.9198 \& 0.0802 \& 0.0176 \& 0.7150 \& 0.9892 \& 1.0092 ms \\\\

MHSA-BiLSTM Colab \& \\textbf{0.9828} \& \\textbf{0.9521} \& 0.9844 \& \\textbf{0.9198} \& \\textbf{0.0802} \& \\textbf{0.0156} \& \\textbf{0.7343} \& \\textbf{0.9922} \& \\textbf{0.0768 ms} \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 8: Final Confusion Matrix



```latex

\\begin{table}\[t]

\\centering

\\caption{Confusion matrix of the final MHSA-BiLSTM model on the API-call test set.}

\\label{tab:final\_confusion\_matrix}

\\begin{tabular}{lcc}

\\toprule

\\textbf{Actual Class} \& \\textbf{Predicted Benign} \& \\textbf{Predicted Malware} \\\\

\\midrule

Benign \& 149 \& 13 \\\\

Malware \& 100 \& 6319 \\\\

\\bottomrule

\\end{tabular}

\\end{table}

```



\---



\## Table 9: Ablation Study Results



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Ablation study results showing the effect of pooling and attention components.}

\\label{tab:ablation\_results}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lcccccccc}

\\toprule

\\textbf{Model Variant} \& \\textbf{Accuracy} \& \\textbf{Balanced Acc.} \& \\textbf{Malware Recall} \& \\textbf{Benign Recall} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{MCC} \& \\textbf{ROC-AUC} \\\\

\\midrule

BiLSTM Mean Pooling \& 0.9734 \& 0.9473 \& 0.9748 \& 0.9198 \& 0.0802 \& 0.0252 \& 0.6532 \& 0.9857 \\\\

BiLSTM Mean-Max Pooling \& 0.9874 \& 0.9514 \& 0.9893 \& 0.9136 \& 0.0864 \& 0.0107 \& 0.7834 \& 0.9939 \\\\

BiLSTM + 1-Head Attention \& 0.9837 \& 0.9465 \& 0.9857 \& 0.9074 \& 0.0926 \& 0.0143 \& 0.7397 \& 0.9920 \\\\

MHSA-BiLSTM 4 Heads \& 0.9842 \& 0.9468 \& 0.9861 \& 0.9074 \& 0.0926 \& 0.0139 \& 0.7446 \& 0.9935 \\\\

MHSA-BiLSTM 8 Heads \& 0.9895 \& 0.9014 \& 0.9941 \& 0.8086 \& 0.1914 \& 0.0059 \& 0.7864 \& 0.9938 \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 10: Multi-Seed Stability Results



```latex

\\begin{table}\[t]

\\centering

\\caption{Multi-seed stability results across three random seeds.}

\\label{tab:multiseed\_stability}

\\begin{adjustbox}{width=\\columnwidth}

\\begin{tabular}{lc}

\\toprule

\\textbf{Metric} \& \\textbf{Mean $\\pm$ Std.} \\\\

\\midrule

Accuracy \& $0.9829 \\pm 0.0048$ \\\\

Balanced Accuracy \& $0.9521 \\pm 0.0061$ \\\\

Malware Recall \& $0.9845 \\pm 0.0053$ \\\\

Benign Recall \& $0.9198 \\pm 0.0163$ \\\\

FPR \& $0.0802 \\pm 0.0163$ \\\\

FNR \& $0.0155 \\pm 0.0053$ \\\\

MCC \& $0.7387 \\pm 0.0444$ \\\\

ROC-AUC \& $0.9913 \\pm 0.0026$ \\\\

Latency/sample \& $0.0375 \\pm 0.0022$ ms \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table}

```



\---



\## Table 11: Advanced Evaluation and Calibration Results



```latex

\\begin{table}\[t]

\\centering

\\caption{Advanced evaluation and calibration results of the final MHSA-BiLSTM model.}

\\label{tab:advanced\_calibration}

\\begin{tabular}{lc}

\\toprule

\\textbf{Metric} \& \\textbf{Value} \\\\

\\midrule

Accuracy \& 0.9828 \\\\

Balanced Accuracy \& 0.9521 \\\\

Malware Recall \& 0.9844 \\\\

Benign Recall \& 0.9198 \\\\

False Positive Rate \& 0.0802 \\\\

False Negative Rate \& 0.0156 \\\\

MCC \& 0.7343 \\\\

ROC-AUC \& 0.9922 \\\\

PR-AUC \& 0.9998 \\\\

Brier Score \& 0.0151 \\\\

Expected Calibration Error \& 0.0212 \\\\

Latency/sample \& 0.0768 ms \\\\

\\bottomrule

\\end{tabular}

\\end{table}

```



\---



\## Table 12: Confidence-Based Error Analysis



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Confidence-based error analysis of the final MHSA-BiLSTM model.}

\\label{tab:confidence\_error\_analysis}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lcccc}

\\toprule

\\textbf{Group} \& \\textbf{Count} \& \\textbf{Mean Confidence} \& \\textbf{Median Confidence} \& \\textbf{Mean Malware Probability} \\\\

\\midrule

All Samples \& 6581 \& 0.9856 \& 0.9999 \& 0.9542 \\\\

Correct Predictions \& 6468 \& 0.9884 \& 0.9999 \& 0.9663 \\\\

Wrong Predictions \& 113 \& 0.8254 \& 0.8729 \& 0.2628 \\\\

False Positives \& 13 \& 0.8830 \& 0.9494 \& 0.8830 \\\\

False Negatives \& 100 \& 0.8179 \& 0.8729 \& 0.1821 \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 13: Host and VM FIBF Raw Event Summary



```latex

\\begin{table}\[t]

\\centering

\\caption{Raw file-system event summary for host and Ubuntu VM FIBF validation.}

\\label{tab:fibf\_raw\_events}

\\begin{tabular}{lcc}

\\toprule

\\textbf{Event Type} \& \\textbf{Host Windows} \& \\textbf{Ubuntu VM} \\\\

\\midrule

Modified \& 293 \& 455 \\\\

Created \& 90 \& 90 \\\\

Moved/Renamed \& 54 \& 54 \\\\

Deleted \& 15 \& 15 \\\\

\\midrule

Total Events \& 452 \& 614 \\\\

\\bottomrule

\\end{tabular}

\\end{table}

```



\---



\## Table 14: Host vs Ubuntu VM FIBF Validation Comparison



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Host and Ubuntu VM FIBF validation comparison under controlled safe simulation.}

\\label{tab:host\_vm\_fibf}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{lccccccccccc}

\\toprule

\\textbf{Environment} \& \\textbf{Raw Events} \& \\textbf{Benign Events} \& \\textbf{Suspicious Events} \& \\textbf{Windows} \& \\textbf{Benign Win.} \& \\textbf{Susp. Win.} \& \\textbf{Threshold} \& \\textbf{Balanced Acc.} \& \\textbf{FPR} \& \\textbf{FNR} \& \\textbf{MCC} \\\\

\\midrule

Host Windows \& 452 \& 96 \& 356 \& 5 \& 3 \& 2 \& 0.55 \& 1.0000 \& 0.0000 \& 0.0000 \& 1.0000 \\\\

Ubuntu VirtualBox VM \& 614 \& 134 \& 480 \& 4 \& 3 \& 1 \& 0.55 \& 1.0000 \& 0.0000 \& 0.0000 \& 1.0000 \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 15: Comparison With Existing Work



```latex

\\begin{table\*}\[t]

\\centering

\\caption{Qualitative comparison of the proposed X-FIBF framework with existing ransomware-detection directions.}

\\label{tab:comparison\_existing\_work}

\\begin{adjustbox}{width=\\textwidth}

\\begin{tabular}{p{2.7cm}p{3.0cm}p{2.6cm}ccccp{3.2cm}}

\\toprule

\\textbf{Study/Direction} \& \\textbf{Main Technique} \& \\textbf{Data Type} \& \\textbf{Temporal} \& \\textbf{XAI} \& \\textbf{FIBF} \& \\textbf{VM Validation} \& \\textbf{Main Limitation} \\\\

\\midrule

Static ML-based detection \& Classical ML on PE features \& Static executable metadata \& No \& Partial \& No \& No \& Limited runtime behavior visibility \\\\

Dynamic ML-based detection \& ML on behavioral/API features \& Runtime/API features \& Limited \& Limited \& No \& Usually No \& Temporal order may be weakened by feature flattening \\\\

LSTM/BiLSTM detection \& Recurrent sequence learning \& API-call sequences \& Yes \& Limited \& No \& No \& Often lacks explicit behavioral file-integrity validation \\\\

Attention-based malware detection \& Attention-enhanced deep models \& Sequential behavior \& Yes \& Yes \& No \& No \& Explainability may focus only on model internals \\\\

Behavioral fingerprinting/FIM \& File-system behavior monitoring \& File events \& Yes \& Yes \& Yes \& Sometimes \& Often separated from temporal neural detection \\\\

\\textbf{X-FIBF (ours)} \& MHSA-BiLSTM + attention XAI + safe FIBF \& PE, API-call, and file events \& Yes \& Yes \& Yes \& Yes \& Controlled FIBF simulation; broader real-world ransomware validation remains future work \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table\*}

```



\---



\## Table 16: Complexity and Runtime Summary



```latex

\\begin{table}\[t]

\\centering

\\caption{Runtime and latency summary of temporal models.}

\\label{tab:runtime\_summary}

\\begin{adjustbox}{width=\\columnwidth}

\\begin{tabular}{lcc}

\\toprule

\\textbf{Model/Environment} \& \\textbf{Training Time} \& \\textbf{Latency/sample} \\\\

\\midrule

BiLSTM Local \& 132.47 sec \& 0.1373 ms \\\\

MHSA-BiLSTM Local \& 759.79 sec \& 1.0092 ms \\\\

MHSA-BiLSTM Colab \& 127.30 sec \& 0.0768 ms \\\\

\\bottomrule

\\end{tabular}

\\end{adjustbox}

\\end{table}

```



\---



\## Table Selection Recommendation



For a normal IEEE two-column paper, use these main tables:



1\. Dataset Summary

2\. Final Dynamic Detection Model Comparison

3\. Ablation Study Results

4\. Advanced Evaluation and Calibration Results

5\. Host vs VM FIBF Validation Comparison

6\. Comparison With Existing Work



Move extra tables to appendix if page length becomes too large.



