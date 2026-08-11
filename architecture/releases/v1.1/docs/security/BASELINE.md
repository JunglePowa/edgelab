# Security Baseline

## Secrets

- только environment/secret manager;
- никогда в git;
- регулярная ротация;
- отдельные credentials по окружениям.

## Access

- least privilege;
- admin защищён;
- service accounts ограничены;
- audit manual changes.

## Input

- strict validation;
- file size limits;
- content type validation;
- CSV injection protection;
- no arbitrary paths.

## Dependencies

- lock file;
- vulnerability scanning;
- controlled updates.
