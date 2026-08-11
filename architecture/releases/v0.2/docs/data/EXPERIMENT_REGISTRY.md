# Experiment Registry

## Experiment

Поля: title, hypothesis, owner, status, target market, created_at, tags.

Статусы: DRAFT, READY, RUNNING, COMPLETED, REJECTED, PROMOTED, ARCHIVED.

## ExperimentRun

Фиксирует:
- dataset version;
- feature set version;
- model version;
- strategy version;
- staking plan version;
- code commit;
- random seed;
- period;
- competitions;
- decision policy;
- configuration hash.

## DatasetVersion

Содержит source providers, import batch ids, filters, cutoff, checksum и row count.

## Results

Predictive metrics, betting metrics, segmentation, out-of-sample metrics, artifacts и warnings.

## Conclusion

Interpretation, limitations, decision и next action.

## Правила

- Completed run immutable.
- Изменение параметров создаёт новый run.
- Promoted strategy ссылается на конкретный experiment run.
- In-sample результат недостаточен для promotion.
