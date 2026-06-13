# FIBF Threshold Tuning Summary

## Purpose

This experiment evaluates multiple FIBF risk-score thresholds to reduce false positives while preserving suspicious behavior recall.

## Selected Threshold

- Selected threshold: 0.55

## Tuned Detection Metrics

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

## Top Threshold Sweep Results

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

## Interpretation

The initial threshold was intentionally sensitive and detected all suspicious windows, but produced one false positive in a high-activity benign window. Threshold tuning improved the balance between suspicious recall and benign specificity. This supports the need for adaptive threshold selection or response-aware scoring in the final FIBF framework.
