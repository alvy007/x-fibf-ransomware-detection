# FIBF Safe File-System Simulation: Final Summary

## Purpose

This experiment was conducted to validate the File Integrity Behavioral Fingerprinting (FIBF) component of the proposed X-FIBF framework using a safe and controlled file-system simulation. No real ransomware, no real encryption, and no malicious executable were used. The experiment used harmless dummy file operations to emulate benign and ransomware-like file-system behaviors.

## Experimental Setup

- Environment: Windows local test environment
- Monitored directory: `fibf_watch_folder`
- Benign activity folder: `benign_area`
- Suspicious activity folder: `suspicious_area`
- Monitoring method: Watchdog-based file-system event logging
- Window size: 5 seconds

## Raw Event Summary

- Total raw events: 452

### Event Type Distribution

| event_type   |   count |
|:-------------|--------:|
| modified     |     293 |
| created      |      90 |
| moved        |      54 |
| deleted      |      15 |

### Watch Area Distribution

| watch_area      |   count |
|:----------------|--------:|
| suspicious_area |     356 |
| benign_area     |      96 |

## Extracted FIBF Window Features

- Total windows: 5
- Benign windows: 3
- Suspicious windows: 2

### Window-Level Feature Table

| watch_area      |   window_id |   total_events |   event_rate_per_sec |   modified_count |   moved_count |   extension_change_count |   suspicious_extension_count |   deleted_count |   fibf_risk_score |
|:----------------|------------:|---------------:|---------------------:|-----------------:|--------------:|-------------------------:|-----------------------------:|----------------:|------------------:|
| suspicious_area |          42 |            164 |                 32.8 |               77 |            50 |                       50 |                           50 |              10 |            1      |
| suspicious_area |          41 |             76 |                 15.2 |               38 |             0 |                        0 |                            0 |               0 |            0.62   |
| benign_area     |           0 |             32 |                  6.4 |               16 |             0 |                        0 |                            0 |               0 |            0.532  |
| benign_area     |           1 |             19 |                  3.8 |               12 |             3 |                        0 |                            0 |               0 |            0.3235 |
| benign_area     |           2 |             16 |                  3.2 |                5 |             1 |                        0 |                            0 |               5 |            0.313  |

## Initial FIBF Detection Result

| metric                    |    value |
|:--------------------------|---------:|
| accuracy                  | 0.8      |
| balanced_accuracy         | 0.833333 |
| precision_suspicious      | 0.666667 |
| recall_suspicious         | 1        |
| f1_suspicious             | 0.8      |
| benign_recall_specificity | 0.666667 |
| false_positive_rate       | 0.333333 |
| false_negative_rate       | 0        |
| mcc                       | 0.666667 |
| tn_benign_correct         | 2        |
| fp_benign_as_suspicious   | 1        |
| fn_suspicious_as_benign   | 0        |
| tp_suspicious_correct     | 2        |
| threshold                 | 0.35     |
| window_seconds            | 5        |
| total_windows             | 5        |
| benign_windows            | 3        |
| suspicious_windows        | 2        |

## Tuned FIBF Detection Result

| metric                    |   value |
|:--------------------------|--------:|
| accuracy                  |    1    |
| balanced_accuracy         |    1    |
| precision_suspicious      |    1    |
| recall_suspicious         |    1    |
| f1_suspicious             |    1    |
| benign_recall_specificity |    1    |
| false_positive_rate       |    0    |
| false_negative_rate       |    0    |
| mcc                       |    1    |
| tn_benign_correct         |    3    |
| fp_benign_as_suspicious   |    0    |
| fn_suspicious_as_benign   |    0    |
| tp_suspicious_correct     |    2    |
| threshold                 |    0.55 |
| total_windows             |    5    |
| benign_windows            |    3    |
| suspicious_windows        |    2    |

## Threshold Tuning Result

|   accuracy |   balanced_accuracy |   precision_suspicious |   recall_suspicious |   f1_suspicious |   benign_recall_specificity |   false_positive_rate |   false_negative_rate |      mcc |   tn_benign_correct |   fp_benign_as_suspicious |   fn_suspicious_as_benign |   tp_suspicious_correct |   threshold |
|-----------:|--------------------:|-----------------------:|--------------------:|----------------:|----------------------------:|----------------------:|----------------------:|---------:|--------------------:|--------------------------:|--------------------------:|------------------------:|------------:|
|        1   |            1        |               1        |                 1   |        1        |                    1        |              0        |                   0   | 1        |                   3 |                         0 |                         0 |                       2 |        0.55 |
|        1   |            1        |               1        |                 1   |        1        |                    1        |              0        |                   0   | 1        |                   3 |                         0 |                         0 |                       2 |        0.6  |
|        0.8 |            0.833333 |               0.666667 |                 1   |        0.8      |                    0.666667 |              0.333333 |                   0   | 0.666667 |                   2 |                         1 |                         0 |                       2 |        0.35 |
|        0.8 |            0.833333 |               0.666667 |                 1   |        0.8      |                    0.666667 |              0.333333 |                   0   | 0.666667 |                   2 |                         1 |                         0 |                       2 |        0.4  |
|        0.8 |            0.833333 |               0.666667 |                 1   |        0.8      |                    0.666667 |              0.333333 |                   0   | 0.666667 |                   2 |                         1 |                         0 |                       2 |        0.45 |
|        0.8 |            0.833333 |               0.666667 |                 1   |        0.8      |                    0.666667 |              0.333333 |                   0   | 0.666667 |                   2 |                         1 |                         0 |                       2 |        0.5  |
|        0.8 |            0.75     |               1        |                 0.5 |        0.666667 |                    1        |              0        |                   0.5 | 0.612372 |                   3 |                         0 |                         1 |                       1 |        0.65 |
|        0.8 |            0.75     |               1        |                 0.5 |        0.666667 |                    1        |              0        |                   0.5 | 0.612372 |                   3 |                         0 |                         1 |                       1 |        0.7  |
|        0.8 |            0.75     |               1        |                 0.5 |        0.666667 |                    1        |              0        |                   0.5 | 0.612372 |                   3 |                         0 |                         1 |                       1 |        0.75 |
|        0.8 |            0.75     |               1        |                 0.5 |        0.666667 |                    1        |              0        |                   0.5 | 0.612372 |                   3 |                         0 |                         1 |                       1 |        0.8  |

## Generated Figures

- `fibf_event_type_distribution.png`
- `fibf_risk_score_timeline.png`
- `fibf_event_rate_timeline.png`
- `fibf_average_feature_comparison.png`
- `fibf_threshold_sweep.png`
- `fibf_tuned_confusion_matrix.png`

## Key Findings

The suspicious simulation produced a higher event burst rate, greater modification density, extension-changing rename behavior, suspicious extension markers, and staging/deletion activity. The initial FIBF threshold was sensitive and successfully detected suspicious windows but produced one benign false positive. After threshold tuning, a threshold of 0.55 separated the benign and suspicious windows in this controlled pilot simulation.

## Research Interpretation

This result supports the feasibility of using FIBF-style behavioral features as a lightweight pre-encryption staging indicator. However, because this is a controlled pilot simulation with a small number of time windows, the result should not be presented as a general ransomware detection claim. In the final paper, it should be described as a safe validation experiment demonstrating the proposed FIBF feature design and threshold-tuning concept.

## Safety Statement

No real ransomware, real encryption, destructive behavior, exploit, or malicious payload was used. All file operations were performed on dummy files inside a controlled research folder.
