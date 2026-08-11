# Model Registry

## ModelVersion stores

- algorithm;
- hyperparameters;
- training dataset;
- feature set;
- code commit;
- random seed;
- artifact checksum;
- metrics;
- calibration method;
- status.

## Statuses

DRAFT, VALIDATING, CANDIDATE, ACTIVE, REJECTED, DEPRECATED, RETIRED.

Candidate requires out-of-sample validation, market comparison, leakage review, calibration report, reproducibility and model card.
