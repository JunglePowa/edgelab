# Runbook: Provider Schema Drift

## Symptoms

- missing columns;
- parse errors surge;
- all rows quarantined;
- unexpected content type.

## Actions

1. Pause provider importer.
2. Preserve RAW payload.
3. Compare headers/schema.
4. Create new parser/mapping version.
5. Run VALIDATE_ONLY.
6. Test on historical control files.
7. Reprocess RAW.
8. Resume provider.
9. Document change.

Never modify old mapping version in place.
