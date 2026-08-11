# Threat Model

Основные угрозы:

- poisoned provider data;
- malicious uploaded file;
- leaked API token;
- unauthorized strategy activation;
- tampered model artifact;
- duplicate settlement;
- audit deletion;
- denial via expensive query.

Для каждой high-risk operation:

- authentication;
- authorization;
- validation;
- audit;
- idempotency;
- rate limit.
