# FIBF Safe File-System Simulation Summary

## Raw Event Summary

- Total raw events: 614
- File-level events used for feature extraction: 307

### Event Type Counts

| event_type   |   count |
|:-------------|--------:|
| modified     |     455 |
| created      |      90 |
| moved        |      54 |
| deleted      |      15 |

### Watch Area Counts

| watch_area      |   count |
|:----------------|--------:|
| suspicious_area |     480 |
| benign_area     |     134 |

## Window Feature Summary

- Window size: 5 seconds
- Total windows: 4
- Benign windows: 3
- Suspicious windows: 1

## FIBF Detection Metrics

| metric                    |    value |
|:--------------------------|---------:|
| accuracy                  | 0.75     |
| balanced_accuracy         | 0.833333 |
| precision_suspicious      | 0.5      |
| recall_suspicious         | 1        |
| f1_suspicious             | 0.666667 |
| benign_recall_specificity | 0.666667 |
| false_positive_rate       | 0.333333 |
| false_negative_rate       | 0        |
| mcc                       | 0.57735  |
| tn_benign_correct         | 2        |
| fp_benign_as_suspicious   | 1        |
| fn_suspicious_as_benign   | 0        |
| tp_suspicious_correct     | 1        |
| threshold                 | 0.35     |
| window_seconds            | 5        |
| total_windows             | 4        |
| benign_windows            | 3        |
| suspicious_windows        | 1        |

## Interpretation

The FIBF simulation generated benign and ransomware-like harmless file-system activity inside controlled folders. The rule-based FIBF score used burst rate, modification density, extension-changing rename behavior, suspicious extension markers, deletion behavior, and temporary staging activity to classify each time window as benign or suspicious.

This experiment did not use real ransomware, real encryption, or malicious code. It only simulated behavioral file-system patterns for safe research evaluation.
