# VM-Based FIBF Validation Comparison

Generated at: 2026-06-13T15:14:26

## Purpose

This note compares the safe FIBF file-system simulation executed on the host Windows environment and inside an isolated Ubuntu VirtualBox virtual machine. The goal is to verify that the proposed FIBF behavioral features and threshold-tuned decision logic are reproducible across different execution environments.

## Safety Statement

No real ransomware, real encryption, exploit, destructive payload, or malicious executable was used in either environment. Both experiments used only harmless dummy file operations inside controlled project folders.

## Environment-Level Comparison

| metric                     | 0                   | 1                    |
|:---------------------------|:--------------------|:---------------------|
| environment                | Host Windows        | Ubuntu VirtualBox VM |
| total_raw_events           | 452                 | 614                  |
| created                    | 90                  | 90                   |
| modified                   | 293                 | 455                  |
| moved                      | 54                  | 54                   |
| deleted                    | 15                  | 15                   |
| benign_area_events         | 96                  | 134                  |
| suspicious_area_events     | 356                 | 480                  |
| total_windows              | 5                   | 4                    |
| benign_windows             | 3                   | 3                    |
| suspicious_windows         | 2                   | 1                    |
| max_fibf_risk_score        | 1.0                 | 1.0                  |
| mean_benign_risk_score     | 0.38949999999999996 | 0.39349999999999996  |
| mean_suspicious_risk_score | 0.81                | 1.0                  |
| threshold                  | 0.55                | 0.55                 |
| accuracy                   | 1.0                 | 1.0                  |
| balanced_accuracy          | 1.0                 | 1.0                  |
| precision_suspicious       | 1.0                 | 1.0                  |
| recall_suspicious          | 1.0                 | 1.0                  |
| f1_suspicious              | 1.0                 | 1.0                  |
| benign_recall_specificity  | 1.0                 | 1.0                  |
| false_positive_rate        | 0.0                 | 0.0                  |
| false_negative_rate        | 0.0                 | 0.0                  |
| mcc                        | 1.0                 | 1.0                  |
| tn_benign_correct          | 3.0                 | 3.0                  |
| fp_benign_as_suspicious    | 0.0                 | 0.0                  |
| fn_suspicious_as_benign    | 0.0                 | 0.0                  |
| tp_suspicious_correct      | 2.0                 | 1.0                  |

## Host Window-Level Features

| watch_area      |   window_id |   total_events |   event_rate_per_sec |   modified_count |   moved_count |   extension_change_count |   suspicious_extension_count |   deleted_count |   fibf_risk_score | prediction_name_tuned   |
|:----------------|------------:|---------------:|---------------------:|-----------------:|--------------:|-------------------------:|-----------------------------:|----------------:|------------------:|:------------------------|
| suspicious_area |          42 |            164 |                 32.8 |               77 |            50 |                       50 |                           50 |              10 |            1      | suspicious              |
| suspicious_area |          41 |             76 |                 15.2 |               38 |             0 |                        0 |                            0 |               0 |            0.62   | suspicious              |
| benign_area     |           0 |             32 |                  6.4 |               16 |             0 |                        0 |                            0 |               0 |            0.532  | benign                  |
| benign_area     |           1 |             19 |                  3.8 |               12 |             3 |                        0 |                            0 |               0 |            0.3235 | benign                  |
| benign_area     |           2 |             16 |                  3.2 |                5 |             1 |                        0 |                            0 |               5 |            0.313  | benign                  |

## VM Window-Level Features

| watch_area      |   window_id |   total_events |   event_rate_per_sec |   modified_count |   moved_count |   extension_change_count |   suspicious_extension_count |   deleted_count |   fibf_risk_score | prediction_name_tuned   |
|:----------------|------------:|---------------:|---------------------:|-----------------:|--------------:|-------------------------:|-----------------------------:|----------------:|------------------:|:------------------------|
| suspicious_area |           4 |            240 |                 48   |              115 |            50 |                       50 |                           50 |              10 |            1      | suspicious              |
| benign_area     |           0 |             30 |                  6   |               15 |             0 |                        0 |                            0 |               0 |            0.51   | benign                  |
| benign_area     |           1 |             20 |                  4   |               13 |             2 |                        0 |                            0 |               0 |            0.347  | benign                  |
| benign_area     |           2 |             17 |                  3.4 |                5 |             2 |                        0 |                            0 |               5 |            0.3235 | benign                  |

## Key Observations

- The VM captured a larger number of modified events than the host environment, which is expected because file-system event reporting can vary across operating systems and virtualization layers.
- Despite event-count differences, the FIBF risk score consistently assigned the highest risk to the suspicious window in both environments.
- The tuned threshold of 0.55 separated benign and suspicious windows in both host and VM executions.
- This supports the reproducibility of the FIBF feature design under a controlled and isolated VM setup.

## Copied VM Figures

- `vm_fibf_average_feature_comparison.png`
- `vm_fibf_event_rate_timeline.png`
- `vm_fibf_event_type_distribution.png`
- `vm_fibf_risk_score_timeline.png`
- `vm_fibf_threshold_sweep.png`
- `vm_fibf_tuned_confusion_matrix.png`

## Paper Usage Guidance

In the final paper, this result should be described as a controlled VM-based validation experiment, not as a large-scale real-world ransomware benchmark. Its role is to demonstrate that the proposed FIBF behavior-monitoring pipeline can be executed safely and reproducibly in an isolated environment.
