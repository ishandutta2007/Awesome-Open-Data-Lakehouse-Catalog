# Awesome-Open-Data-Lakehouse-Catalog

# Top Open Data Lakehouse Catalog Ecosystem

**Curated List of SaaS Products & Open-Source GitHub Projects**  
*Focused on Iceberg REST Catalog, Multi-Engine Writes & Self-Hosted Metadata Governance*  
**Last updated: March 2026**

This repository tracks notable **SaaS platforms** and **open-source projects** for **Open Data Lakehouse Catalogs**. These tools provide the metadata coordination layer for lakehouse architectures—registering tables under namespaces, tracking metadata versions for time travel, coordinating optimistic commits across concurrent writers, and governing access through credential vending and fine-grained policies.

**Examples** include Databricks Unity Catalog, Snowflake Open Catalog, AWS Glue Data Catalog, Apache Polaris, Apache Gravitino, Project Nessie, LakeFS, Hive Metastore, Atlan, and their open-source equivalents (the category leaders and notable projects).

**Open-source emphasis**: This category has a **mature open-source foundation** built around the **Apache Iceberg REST Catalog specification**. **Apache Polaris** (ASF Top-Level Project since February 2026) and **Apache Gravitino** (ASF TLP since June 2025) are the leading open-source REST catalog implementations—Polaris is Iceberg-focused with multi-engine write support, while Gravitino aims broader across data sources and formats . **Project Nessie** adds Git-like branching and merging semantics for multi-table commits . **Hive Metastore** remains the legacy standard but is not a REST catalog . The gap versus SaaS is **managed operations and enterprise governance depth**—Databricks Unity Catalog is free with Databricks but requires Premium tier and bills compute-intensive features through DBUs .

Contributions welcome! Open a PR to add/update entries. Keep descriptions factual and link to official sites.

## Table of Contents
- [SaaS/Hosted Platforms](#saas-hosted-platforms)
- [Open-Source GitHub Projects](#open-source-github-projects)
- [How to Contribute](#how-to-contribute)
- [Disclaimer](#disclaimer)

## SaaS/Hosted Platforms

- **[Databricks Unity Catalog](https://www.databricks.com/)**  
  **Free governance layer included with Databricks**—no separate license, per-seat, or add-on fee for the catalog itself . **Enabled by default** for new workspaces since November 2023 (AWS), November 2023 (Azure), and March 2024 (GCP) . **Core capabilities**: fine-grained access control at catalog/schema/table/view levels, automatic lineage tracking, audit logging, metadata caching, and automatic file deletion after `DROP TABLE` . **Formats**: Delta Lake is the default; Iceberg clients can read Delta tables with Iceberg reads enabled . **External engines** write to Unity Catalog managed Iceberg tables; foreign Iceberg tables are read-only . **Federation**: read-only foreign Iceberg tables from Hive Metastore, Glue, and Horizon Catalog . **Cost caveat**: compute-intensive features—predictive optimization, data profiling, Unity Catalog functions, Genie agents, AI Search indexes—bill through DBUs, not a catalog fee . **Premium tier required**—Unity Catalog was never available on the retired Standard tier . **Best for**: Databricks customers wanting free governance with Delta Lake and Iceberg interoperability.

- **[Snowflake Open Catalog](https://www.snowflake.com/)**  
  **Managed Iceberg REST catalog powered by Apache Polaris**—GA November 2026 . **Internal catalogs read-write; external catalogs synced and read-only** . **Credential vending** on by default for internal catalogs, optional for external . **Federation**: syncs one external catalog type—Snowflake . **40+ platforms** natively read from or integrate with Iceberg REST Catalog, including Apache Spark and other Iceberg-compatible engines . **Best for**: Snowflake providers wanting to share live Iceberg data with external consumers without Delta Sharing recipient activation.

- **[AWS Glue Data Catalog](https://aws.amazon.com/glue/)**  
  **Centralized technical metadata repository** for AWS data assets—S3, Redshift, and third-party sources . **Free tier**: first **1 million metadata objects** stored and **1 million metadata requests** per month free . **Beyond free tier**: €1 per additional million requests . **Formats**: Iceberg, Hudi, and Delta Lake tables . **Write access**: Athena, EMR, Glue for Spark, Redshift (append writes GA November 2025), plus SigV4-signed REST clients . **Credentials**: through Lake Formation for registered S3 locations . **Fine-grained rules**: Lake Formation row, column, and cell filters applied by AWS engines . **Federation**: remote Iceberg catalogs including Snowflake Horizon, Polaris, and Databricks through Lake Formation . **Best for**: AWS-native organizations wanting free-tier metadata storage with Lake Formation governance.

- **[Oracle Open Catalog](https://www.oracle.com/)**  
  **Managed Iceberg REST catalog**—internal catalogs read-write; external catalogs synced and read-only . **Credential vending** for S3, GCS, and Azure storage . **Catalog-level RBAC** with Open Policy Agent integration for authorization decisions (preview) . **Federation**: Iceberg REST, Hive Metastore, Hadoop, and BigQuery Metastore catalogs . **Announced federation with Databricks Unity Catalog** in November 2026 (read-only from Oracle side) . **Best for**: Oracle-centric organizations wanting managed Iceberg REST catalog with OPA integration.

- **[Tabular](https://tabular.io/)**  
  **Acquired by Databricks June 2024**—founded by the original creators of Apache Iceberg (Ryan Blue, Daniel Weeks, Jason Reid) . **Purpose**: an independent data platform built on open lakehouse formats, addressing infrastructure gaps for data engineers and scientists . **Strategic outcome**: brings Iceberg creators together with Delta Lake creators to drive format interoperability—short-term via Delta Lake UniForm, long-term toward a single open interoperability standard . **Best for**: historical reference; Tabular's technology now informs Databricks' Iceberg/Delta interoperability strategy.

- **[Atlan](https://atlan.com/)**  
  **Active metadata platform** with data discovery and governance—not a REST catalog itself, but a metadata management layer that sits alongside catalogs . **Comparison context**: Atlan offers automatic crawling tools that traverse data and register it in the catalog, unlike Unity and Polaris which require manual table registration and schema definition . **Best for**: organizations wanting metadata discovery and governance across multiple catalogs.

## Open-Source GitHub Projects

- **[Apache Polaris](https://github.com/apache/polaris)**  
  **ASF Top-Level Project** (graduated February 2026) and the **leading open-source Iceberg REST catalog implementation** . **Languages**: Java . **License**: Apache-2.0 . **Scale**: 156 contributors, 2,100 commits in the last 365 days (35% bot, 1,356 human), 106 unique authors in the last year . **Write access**: any Iceberg REST engine on internal catalogs . **Engines**: Spark, Flink, Trino, Dremio, Doris, StarRocks . **Formats beside Iceberg**: generic tables such as Delta and CSV (beta) . **Credential vending**: short-lived, scoped credentials for S3, GCS, and Azure storage . **Fine-grained rules**: catalog-level RBAC; Open Policy Agent integration for authorization decisions (preview) . **Federation**: Iceberg REST, Hive Metastore, Hadoop, and BigQuery Metastore catalogs . **Best for**: organizations wanting foundation-governed Iceberg REST catalog with multi-engine write support and a clear migration path.

- **[Apache Gravitino](https://github.com/apache/gravitino)**  
  **ASF Top-Level Project** (graduated June 2025) with **broader metadata ambitions than Iceberg alone**—aims to be a metadata catalog across multiple data sources and formats, with Iceberg REST support as one part . **Version**: v1.3.0 (as of August 2026) . **Adoption**: Uber and Pinterest . **Scale**: 3.1k GitHub stars . **Languages**: Java . **License**: Apache-2.0 . **Write access**: Iceberg REST engines on internal catalogs; foreign catalogs are read-only . **Credential vending**: AWS, Azure, GCS, and OSS . **Best for**: organizations needing broad metadata across many systems with Iceberg REST as one capability—the tiebreaker vs. Polaris is scope.

- **[Project Nessie](https://github.com/projectnessie/nessie)**  
  **Git-like semantics for Iceberg tables**—branching, merging, and multi-table commits . **Version**: 0.108.4 . **License**: Apache-2.0 . **Language**: Java . **REST catalog**: experimental; branch is a custom URI notation . **Access rules**: CEL expressions with granularity down to branch and path—e.g., allow reading a specific object only on the `prod` branch for users with specific roles . **Critical caveat**: Nessie controls access to **metadata** but does not protect data from direct object-storage access bypassing Nessie—production requires an external storage-layer permission layer . **Maintenance**: effectively **single-maintainer**—245 human commits in the last year, 212 from one person (85% of all commits are bot) . **Dremio-led** but strategic position has declined . **Best for**: teams wanting Git-style branching and merging for Iceberg tables—accepting single-maintainer risk and storage-layer governance requirement.

- **[Hive Metastore](https://github.com/apache/hive)**  
  **Legacy standard metadata repository**—part of Apache Hive . **Scale**: 36 GitHub stars on the standalone repo, but **1,525 dependent repositories** and **214 million+ Docker downloads**—the most widely deployed metadata store in the Hadoop ecosystem . **Languages**: Java . **License**: Apache-2.0 . **REST catalog**: No—not an Iceberg REST catalog implementation . **Development**: slowed considerably—three people wrote human-authored commits in its last hundred . **Best for**: legacy Hadoop environments; not for new Iceberg deployments requiring REST catalog interoperability.

### Additional Strong Open-Source Options

- **Lakekeeper** — Rust-based Iceberg REST catalog with **most comprehensive credential vending** (S3 signing + STS, ADLS SAS, GCS, OSS) . License: Apache-2.0 . **Best for**: teams wanting a Rust implementation with broad credential vending coverage.
- **Unity Catalog OSS** — Open-source version of Databricks' catalog (Apache-2.0, v0.2.0) with a **different codebase** from the managed service . **Highest star count** in the open-source catalog group . **Development**: 21 people committing in recent history, but roadmap follows one company's commercial interest . **Best for**: teams wanting Unity Catalog semantics without Databricks platform lock-in—accepting pre-1.0 maturity.

**Frameworks for building custom systems**: For **Iceberg REST catalog with multi-engine writes and foundation governance**, **Apache Polaris** is the leading open-source choice—ASF TLP, 156 contributors, and support for Spark/Flink/Trino/Dremio/Doris/StarRocks . For **broad metadata across many systems**, **Apache Gravitino** extends beyond Iceberg with adoption at Uber and Pinterest . For **Git-style branching and merging**, **Project Nessie** provides multi-table commits—but requires storage-layer governance and accepts single-maintainer risk . For **Rust implementation with comprehensive credential vending**, **Lakekeeper** covers S3, ADLS, GCS, and OSS . **AWS Glue** is the managed option with a genuine free tier (1M objects, 1M requests) but is AWS-native . **Databricks Unity Catalog** is free with Databricks but bills compute-intensive features through DBUs and requires Premium tier .

## How to Contribute

1. Fork the repo.
2. Add/edit entries in `README.md` (follow existing format).
3. Include: name, link, 1–2 sentence description, and whether it's SaaS or open-source.
4. Submit PR with a short explanation.

Star the repo if you find it useful!

## Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **REST catalog vs. metadata discovery are distinct**: Polaris, Gravitino, Nessie, and Glue are **Iceberg REST catalogs**—they coordinate table metadata, commits, and access. **Atlan** is a **metadata discovery and governance platform** that crawls sources and registers assets—it is not a REST catalog itself . These solve different problems.
- **Databricks Unity Catalog is free but not costless**: The catalog itself has no license or per-seat fee , but **Premium tier is required** (never available on Standard) , and compute-intensive features—predictive optimization, data profiling, Unity Catalog functions, Genie agents, AI Search indexes—bill through DBUs . Querying system tables uses SQL warehouse or cluster compute . Budget the total cost, not just the catalog fee.
- **Project Nessie has single-maintainer risk**: 212 of 245 human commits in the last year came from one person; 85% of all commits are bot-generated . Nessie also controls metadata access but **does not protect data from direct object-storage access**—production requires an external storage-layer permission layer .
- **Hive Metastore is not a REST catalog**: It is the legacy standard with massive deployment (214M+ Docker downloads) but is **not an Iceberg REST catalog implementation** and development has slowed considerably . It is included for legacy context, not new Iceberg deployments.
- **AWS Glue free tier is genuine but limited**: 1 million metadata objects and 1 million requests per month free; beyond that €1 per additional million requests . Storage for tables in S3 or Redshift is billed at standard S3/Redshift rates—there are no additional Data Catalog storage charges .

---

**Made for data platform engineers, lakehouse architects, and developers evaluating Iceberg REST catalog and metadata governance infrastructure.**  
Let's be honest about the gap between foundation-governed open-source catalogs and managed cloud catalog convenience.
