# Experiment Registry Workflow

## States

DRAFT, READY, RUNNING, COMPLETED, REJECTED, PROMOTED, ARCHIVED.

## Workflow

1. Create hypothesis.
2. Select dataset and features.
3. Select model candidate.
4. Define validation plan.
5. Run experiment.
6. Store metrics and artifacts.
7. Perform leakage review.
8. Write conclusion.
9. Promote or reject.

Completed ExperimentRun is immutable.
