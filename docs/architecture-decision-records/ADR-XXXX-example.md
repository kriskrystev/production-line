# ADR-0001: Use PostgreSQL as the Primary Application Database

* **Status:** Accepted
* **Date:** 2026-12-30
* **Deciders:** Backend Engineering Team, Tech Lead

## Context and Problem Statement
We are building a multi-tenant B2B billing and analytics platform. The system requires strict ACID compliance for financial transactions, complex relational queries across customers, invoices, and subscriptions, and flexible storage for semi-structured webhook payloads. Our team of six engineers has strong SQL experience and wants to minimize operational overhead during our initial launch.

## Decision Drivers
* **Data Integrity:** Financial ledger entries cannot tolerate eventual consistency or partial writes.
* **Operational Simplicity:** We want a single, battle-tested data store managed by our cloud provider rather than maintaining multiple specialized databases.
* **Team Familiarity:** Faster onboarding and fewer production surprises with tools the team already knows.
* **Query Flexibility:** Support for both relational joins and JSON document indexing.

## Considered Options
1. **PostgreSQL (Managed via AWS RDS)**
2. **MongoDB (Managed via MongoDB Atlas)**
3. **CockroachDB**

## Decision Outcome
**Chosen option: PostgreSQL**, because it gives us rock-solid relational ACID guarantees alongside native `JSONB` support for webhook payloads, while keeping infrastructure simple and predictable for a small team.

### Consequences
* **Good:** Strong transactional guarantees prevent billing discrepancies.
* **Good:** `JSONB` columns with GIN indexes let us store and query variable third-party payloads without adding a separate document store.
* **Good:** Broad ecosystem support, mature ORMs, and easy hiring.
* **Bad:** Vertical scaling has an upper ceiling; if write throughput grows dramatically in 2–3 years, we may need read replicas, table partitioning, or sharding.
* **Neutral:** Requires disciplined schema migrations in our CI/CD pipeline.

### Pros and Cons of the Other Options
* **MongoDB:** Fast schema iteration and easy horizontal scaling, but weaker multi-document transactional ergonomics for ledger workloads and less familiar to the current team.
* **CockroachDB:** Built-in horizontal scaling and PostgreSQL wire compatibility, but higher baseline latency, higher cloud cost, and unnecessary distributed-database complexity for our current scale.

## Follow-up Actions
* Configure automated daily snapshots and point-in-time recovery in Terraform.
* Set up `pg_stat_statements` monitoring and alert if primary CPU stays above 70% for 15 minutes.

