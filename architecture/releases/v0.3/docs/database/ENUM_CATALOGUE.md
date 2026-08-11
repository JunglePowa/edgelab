# Enum Catalogue

Enums are implemented as Django `TextChoices` plus database CHECK constraints. Native PostgreSQL ENUM is not preferred in MVP because migrations and removals are less flexible.

## MatchStatus

- SCHEDULED
- POSTPONED
- CANCELLED
- IN_PROGRESS
- SUSPENDED
- FINISHED
- ABANDONED
- UNKNOWN

## SettlementStatus

- PENDING
- WON
- LOST
- VOID
- HALF_WON
- HALF_LOST
- CANCELLED

## ImportStatus

- CREATED
- RUNNING
- PARTIAL
- SUCCEEDED
- FAILED
- CANCELLED

## MappingMethod

- EXACT_EXTERNAL_ID
- EXACT_ALIAS
- DETERMINISTIC
- FUZZY_REVIEWED
- MANUAL
- REJECTED

## ResearchStatus

- DRAFT
- READY
- RUNNING
- COMPLETED
- REJECTED
- PROMOTED
- ARCHIVED

## VersionStatus

- DRAFT
- ACTIVE
- DEPRECATED
- BLOCKED
- EXPERIMENTAL

## SignalStatus

- CANDIDATE
- APPROVED
- REJECTED
- EXPIRED
- EXECUTED_PAPER
- SETTLED
- CANCELLED

## ProviderStatus

- ACTIVE
- DEGRADED
- DISABLED
- RETIRED

## DataQualityStatus

- VALID
- SUSPECT
- INVALID
- SUPERSEDED
