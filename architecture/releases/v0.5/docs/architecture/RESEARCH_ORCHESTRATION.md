# Research Orchestration

Services:

- FeatureBuildService;
- DatasetBuildService;
- ExperimentRunService;
- ModelTrainingService;
- ValidationService;
- CalibrationService;
- ComparisonService;
- ArtifactService.

Workflow:

```text
Experiment READY
→ Dataset build
→ Feature validation
→ Train folds
→ Validate folds
→ Calibrate
→ Evaluate final test
→ Generate report
→ Complete run
```
