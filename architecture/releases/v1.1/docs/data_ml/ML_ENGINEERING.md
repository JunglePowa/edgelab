# ML Engineering Standard

## Обязательные артефакты

- DatasetVersion;
- FeatureSetVersion;
- ModelVersion;
- ExperimentRun;
- Model Card;
- artifact checksum.

## Validation

- temporal split;
- walk-forward;
- market baseline;
- calibration;
- subgroup stability;
- out-of-sample test.

## Запрещено

- tuning on test;
- random split как primary;
- promotion по одному ROI;
- model artifact без checksum.
