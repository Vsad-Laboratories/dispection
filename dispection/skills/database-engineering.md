# Database Engineering

## Overview
Database engineering covers the design, implementation, optimization, and maintenance of data storage systems. It spans relational (SQL) and non‑relational (NoSQL) databases, data modeling, schema evolution, performance tuning, reliability, and data engineering pipelines.

## Core Concepts
- **Relational Model**: Tables, rows, columns, primary keys, foreign keys, normalization (1NF, 2NF, 3NF, BCNF), ACID properties, transactions, isolation levels.
- **NoSQL Families**: Document (MongoDB, CouchDB), Key‑Value (Redis, DynamoDB, Cassandra), Column‑Family (HBase, Scylla), Graph (Neo4j, JanusGraph).
- **Schema Design**: Entity‑Relationship diagrams, denormalization for read‑heavy workloads, sharding keys, partitioning strategies, composite keys.
- **Query Languages**: SQL (SELECT, JOINs, subqueries, CTEs, window functions, aggregation), NoSQL query APIs (MQL, CQL, GS‑QL), ORM abstractions (Hibernate, Entity Framework, SQLAlchemy, Prisma).
- **Indexing**: B‑Tree, Hash, GIST, GIN, Full‑Text, spatial indexes; covering indexes, index selectivity, composite indexes.
- **Concurrency & Locking**: Pessimistic vs optimistic locking, MVCC (Multi‑Version Concurrency Control), row‑level vs table‑level locks, deadlock detection/prevention.
- **Replication & High Availability**: Master‑slayer, multi‑master, synchronous vs asynchronous replication, failover, quorum, circular replication.
- **Backup & Recovery**: Log‑based backups, point‑in‑time recovery, snapshots, WAL (Write‑Ahead Log), export/import, disaster‑recovery drills.

## Essential Tools & Technologies
- **RDBMS**: PostgreSQL, MySQL/MariaDB, Oracle, Microsoft SQL Server, SQLite.
- **NewSQL / Distributed**: CockroachDB, TiDB, Google Spanner, FoundationDB.
- **NoSQL**: MongoDB, Cassandra, Redis, Neo4j, CouchDB, Amazon DynamoDB, Google Firestore.
- **ORM/ODM**: SQLAlchemy, Django ORM, Entity Framework, Hibernate, Prisma, Mongoose, Typegoose.
- **Migration Tools**: Alembic, Flyway, Liquibase, Django migrations, EF Core migrations.
- **Performance Analysis**: EXPLAIN/EXPLAIN ANALYZE, pgAdmin/Studio 3T visual planners, PerfSchema, MongoDB profiler, Atlas Query Analyzer.
- **Observability**: pgWatch2, Prometheus exporters, Grafana dashboards, Datadog, open‑source tracing.

## Best Practices
- Design for the access pattern: read‑optimized vs write‑optimized vs mixed workloads.
- Choose the right data model: relational for structured, ACID‑heavy data; NoSQL for flexible schemas, high‑scale key‑value, or graph relationships.
- Keep transactions small; avoid long‑running transactions that hold locks.
- Index strategically: support frequent query predicates; avoid over‑indexing on write‑heavy tables.
- Use connection pooling (PgBouncer, HikariCP) to manage database connections.
- Regularly vacuum/reindex (PostgreSQL), optimize page split (MySQL), or run compaction (Cassandra/Redis).
- Implement automated schema migrations with rollback scripts; test migrations in staging.

## Common Patterns & Architectures
- **CQRS (Command Query Responsibility Segregation)**: Separate command (write) and query (read) models; often paired with event sourcing.
- **Event Sourcing**: Store state changes as a sequence of events; rebuild state by replaying events.
- **Sharding & Partitioning**: Horizontal scaling; shard key selection, range vs hash sharding, zone‑aware partitioning.
- **Read Replicas**: Offload read traffic; asynchronous replication lag considerations; promote replica to master.
- **Database‑as‑a‑Service (DBaaS)**: Managed RDS, Aurora, Cosmos DB, Firestore, DynamoDB — offload ops, pay‑for‑usage.

## Learning Resources
- **PostgreSQL Documentation**: Comprehensive guide, advanced features, performance tuning.
- **Redis Official Docs**: Data structures, persistence, clustering, Lua scripting.
- **MongoDB University**: Free courses, schema design, aggregation framework.
- **Kafka The Definitive Guide**: Event‑driven architectures, stream processing.
- **Designing Data‑Intensive Applications** (Martin Kleppmann) – book covering fundamentals.

## Agent Workflow Guidelines
1. **Requirements analysis**: Expected read/write throughput, data consistency needs, latency tolerances, scaling forecasts.
2. **Select database type**: Relational vs NoSQL vs NewSQL based on data model, ACID, scalability, ecosystem.
3. **Schema design**: ER diagrams, normalization up to the point denormalization improves performance; define indexes.
4. **Set up instance**: Provision cloud DB (AWS RDS, Azure SQL, GCP Cloud Firestore) or self‑hosted; configure security (TLS, IAM).
5. **Implement migrations**: Write up/down scripts; run in CI/CD; verify data integrity after migrate.
6. **Configure monitoring**: Set up Prometheus metrics (connections, lag, replication lag, query latency), alerts for thresholds.
7. **Performance tuning**: Review slow queries, add/adjusted indexes, adjust server parameters (max_connections, innodb_buffer_pool_size).
8. **Disaster recovery**: Define backup schedule, test restore, document RPO/RTO.

## Do's and Don'ts
- ✅ Do use connection pooling; never open a new connection per request.
- ✅ Do back up regularly and test restores; treat backup integrity as critical.
- ❌ Don't SELECT *; project only needed columns.
- ❌ Don't ignore isolation level implications; choose the weakest level that preserves correctness.