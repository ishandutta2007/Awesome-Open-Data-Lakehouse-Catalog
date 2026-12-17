# Awesome-Open-Data-Lakehouse-Catalog

![Awesome Open Data Lakehouse Catalog Banner](assets/banner.svg)

<p align="center">
  <a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a>
  <a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>
  <img src="https://img.shields.io/github/stars/ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog?style=flat-square&logo=github&color=gold" alt="GitHub_Stars" />
  <img src="https://img.shields.io/github/forks/ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog?style=flat-square&logo=github&color=blue" alt="GitHub Forks" />
  <img src="https://img.shields.io/github/last-commit/ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog?style=flat-square&logo=github&color=green" alt="Last Commit" />
  <img src="https://img.shields.io/github/license/ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog?style=flat-square&color=orange" alt="License" />
  <a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow&style=flat-square&logo=github" /></a>
</p>

---

## 🎯 Sector Overview & Market Dynamics

The **Open Data Lakehouse Catalog** market is estimated at **$8–12B TAM (2025)**, driven by enterprise adoption of Apache Iceberg as the open table format standard. The sector is **moderately concentrated** — the top 3 players (Databricks, Snowflake, AWS) control ~60% of managed catalog revenue, while a vibrant open-source ecosystem (Apache Polaris, Gravitino, Nessie) prevents winner-take-all dynamics by ensuring multi-engine interoperability and vendor neutrality.

---

## ☁️ SaaS/Hosted Platforms Comparison

| Platform | Pricing (Starting Tier) | Free Tier Limits | Company Size (Revenue/Valuation) | Key Capabilities |
|----------|------------------------|------------------|----------------------------------|------------------|
| **[Databricks Unity Catalog](https://www.databricks.com/)** | Premium tier required (~$0.40/DBU hour; ~$2,000+/mo typical) | No standalone free tier; Unity Catalog free with Databricks Premium workspace ($$$) | **$43B valuation** (2024), $1.6B+ ARR | Fine-grained RBAC, lineage, audit, auto file deletion, Delta Lake default, Iceberg reads, external engine writes |
| **[Snowflake Open Catalog](https://www.snowflake.com/)** | Snowflake credits: ~$2–$4/credit (Standard); Polaris-powered catalog included | 30-day free trial (400 credits); no perpetual free catalog tier | **$52B market cap** (2024), $2.7B+ ARR | Managed Polaris, internal RW/external RO, credential vending, 40+ engine integrations |
| **[AWS Glue Data Catalog](https://aws.amazon.com/glue/)** | $1.00/million requests beyond free tier; $0.44/million objects stored beyond 1M | **1M metadata objects/mo + 1M requests/mo free forever** | **$2.3T market cap** (Amazon), $90B+ AWS revenue | Iceberg/Hudi/Delta, Athena/EMR/Redshift writes, Lake Formation RBAC, federation |
| **[Oracle Open Catalog](https://www.oracle.com/)** | OCPU-based: ~$0.15–$0.30/OCPU/hr; ~$500+/mo typical | 30-day free trial (always free tier for some services); no catalog-specific free tier | **$400B market cap**, $50B+ revenue | OPA integration, multi-cloud credential vending, HM/BigQuery federation, Databricks read-only sync |
| **[Atlan](https://atlan.com/)** | Custom enterprise pricing (~$50K–$200K+/yr) | 14-day free trial; no perpetual free tier | **$2.5B valuation** (2024), $100M+ ARR | Active metadata platform, auto-crawling, discovery, governance across catalogs (not a REST catalog) |

> **Sorting:** By company size (market cap/valuation) descending — reflects market influence and enterprise trust signals.

---

## 🔓 Open-Source GitHub Projects (Sorted by GitHub_Stars ↓)

| Project | GitHub_Stars | Description |
|---------|-------|-------------|
| **[datahub-project/datahub](https://github.com/datahub-project/datahub)** | [![GitHub_Stars](https://img.shields.io/github/stars/datahub-project/datahub?style=social)](https://github.com/datahub-project/datahub/stargazers) | The Context Platform for your Data and AI Stack — metadata discovery, observability, governance |
| **[apache/iceberg](https://github.com/apache/iceberg)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/iceberg?style=social)](https://github.com/apache/iceberg/stargazers) | Apache Iceberg — high-performance table format for huge analytic datasets (the foundation) |
| **[apache/spark](https://github.com/apache/spark)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/spark?style=social)](https://github.com/apache/spark/stargazers) | Unified analytics engine for large-scale data processing — primary Iceberg writer |
| **[apache/flink](https://github.com/apache/flink)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/flink?style=social)](https://github.com/apache/flink/stargazers) | Stream processing framework with native Iceberg support |
| **[starrocks/starrocks](https://github.com/StarRocks/starrocks)** | [![GitHub_Stars](https://img.shields.io/github/stars/StarRocks/starrocks?style=social)](https://github.com/StarRocks/starrocks/stargazers) | Fast query engine for sub-second analytics on lakehouse |
| **[apache/doris](https://github.com/apache/doris)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/doris?style=social)](https://github.com/apache/doris/stargazers) | Real-time analytics and hybrid search database for AI agents |
| **[apache/hudi](https://github.com/apache/hudi)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/hudi?style=social)](https://github.com/apache/hudi/stargazers) | Upserts, deletes, incremental processing on big data — lakehouse format |
| **[apache/paimon](https://github.com/apache/paimon)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/paimon?style=social)](https://github.com/apache/paimon/stargazers) | Realtime Lakehouse Architecture with Flink and Spark |
| **[unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog)** | [![GitHub_Stars](https://img.shields.io/github/stars/unitycatalog/unitycatalog?style=social)](https://github.com/unitycatalog/unitycatalog/stargazers) | Open, Multi-modal Catalog for Data & AI (OSS version of Databricks Unity Catalog) |
| **[apache/gravitino](https://github.com/apache/gravitino)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/gravitino?style=social)](https://github.com/apache/gravitino/stargazers) | World's most powerful open data catalog — multi-source, multi-format, Iceberg REST support |
| **[apache/polaris](https://github.com/apache/polaris)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/polaris?style=social)](https://github.com/apache/polaris/stargazers) | Leading open-source Iceberg REST catalog — ASF TLP, multi-engine writes, credential vending |
| **[apache/atlas](https://github.com/apache/atlas)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/atlas?style=social)](https://github.com/apache/atlas/stargazers) | Open metadata management and governance across Hadoop platform and beyond |
| **[lakekeeper/lakekeeper](https://github.com/lakekeeper/lakekeeper)** | [![GitHub_Stars](https://img.shields.io/github/stars/lakekeeper/lakekeeper?style=social)](https://github.com/lakekeeper/lakekeeper/stargazers) | Rust-based Iceberg REST catalog — comprehensive credential vending (S3, ADLS, GCS, OSS) |
| **[projectnessie/nessie](https://github.com/projectnessie/nessie)** | [![GitHub_Stars](https://img.shields.io/github/stars/projectnessie/nessie?style=social)](https://github.com/projectnessie/nessie/stargazers) | Git-like semantics for Iceberg — branching, merging, multi-table commits |
| **[dremio/dremio-oss](https://github.com/dremio/dremio-oss)** | [![GitHub_Stars](https://img.shields.io/github/stars/dremio/dremio-oss?style=social)](https://github.com/dremio/dremio-oss/stargazers) | Dremio — query engine with Nessie integration for Git-like lakehouse |
| **[apache/hive](https://github.com/apache/hive)** | [![GitHub_Stars](https://img.shields.io/github/stars/apache/hive?style=social)](https://github.com/apache/hive/stargazers) | Legacy metadata standard — massive deployment (214M+ Docker pulls) but not a REST catalog |

> **Stars_Badges** link directly to each project's stargazers page. Projects sorted by Stars_Count descending.

---

### 🏆 Core Iceberg REST Catalog Implementations (The "Big Three")

| Project | Focus | GitHub_Stars | Best For |
|---------|-------|-------|----------|
| **[Apache Polaris](https://github.com/apache/polaris)** | Iceberg-native, multi-engine writes, foundation governance | [![GitHub_Stars](https://img.shields.io/github/stars/apache/polaris?style=social)](https://github.com/apache/polaris/stargazers) | Production Iceberg REST catalog with clear migration path |
| **[Apache Gravitino](https://github.com/apache/gravitino)** | Broad metadata across sources/formats, Iceberg REST as one capability | [![GitHub_Stars](https://img.shields.io/github/stars/apache/gravitino?style=social)](https://github.com/apache/gravitino/stargazers) | Organizations needing unified metadata beyond Iceberg |
| **[Project Nessie](https://github.com/projectnessie/nessie)** | Git-like branching/merging, multi-table transactions | [![GitHub_Stars](https://img.shields.io/github/stars/projectnessie/nessie?style=social)](https://github.com/projectnessie/nessie/stargazers) | Teams wanting version control semantics for data |

---

### 🚀 Additional Strong Open-Source Options

- **Lakekeeper** — Rust implementation, most comprehensive credential vending (S3 STS, ADLS SAS, GCS, OSS) • [![GitHub_Stars](https://img.shields.io/github/stars/lakekeeper/lakekeeper?style=social)](https://github.com/lakekeeper/lakekeeper/stargazers)
- **Unity Catalog OSS** — Databricks semantics without platform lock-in, pre-1.0 • [![GitHub_Stars](https://img.shields.io/github/stars/unitycatalog/unitycatalog?style=social)](https://github.com/unitycatalog/unitycatalog/stargazers)
- **Apache Hudi / Paimon** — Lakehouse formats with built-in catalog capabilities
- **DataHub / Apache Atlas** — Metadata discovery & governance platforms (complementary to REST catalogs)

---

## 🤝 How to Contribute

1. **Fork** the repo
2. **Add/edit** entries in `README.md` (follow existing format)
3. **Include**: name, link, 1–2 sentence description, SaaS vs open-source, pricing/free tier (for SaaS), Stars_Count (for OSS)
4. **Submit PR** with a short explanation

⭐ **Star the repo** if you find it useful!

---

## ⚠️ Disclaimer

- This is a **community-curated** list — not exhaustive and not an endorsement.
- **REST catalog vs. metadata discovery are distinct**: Polaris, Gravitino, Nessie, Glue are **Iceberg REST catalogs** — they coordinate table metadata, commits, and access. **Atlan / DataHub / Atlas** are **metadata discovery & governance platforms** that crawl sources and register assets — they are not REST catalogs themselves. These solve different problems.
- **Databricks Unity Catalog is free but not costless**: The catalog itself has no license or per-seat fee, but **Premium tier is required** (never available on Standard), and compute-intensive features — predictive optimization, data profiling, Unity Catalog functions, Genie agents, AI Search indexes — bill through DBUs. Querying system tables uses SQL warehouse or cluster compute. **Budget the total cost, not just the catalog fee.**
- **Project Nessie has single-maintainer risk**: 85% of commits are bot-generated; ~85% of human commits from one person. Nessie controls metadata access but **does not protect data from direct object-storage access** — production requires an external storage-layer permission layer.
- **Hive Metastore is not a REST catalog**: It is the legacy standard with massive deployment (214M+ Docker downloads) but is **not an Iceberg REST catalog implementation** and development has slowed considerably. Included for legacy context, not new Iceberg deployments.
- **AWS Glue free tier is genuine but limited**: 1 million metadata objects and 1 million requests per month free; beyond that $1.00 per additional million requests. Storage for tables in S3 or Redshift is billed at standard S3/Redshift rates — no additional Data Catalog storage charges.

---

## 📊 Star History

[![Star History Chart](https://star-history.dera.page/svg?repos=ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog&type=date&legend=top-left)](https://star-history.dera.page/#ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog&type=date&legend=top-left)
[![Star History Chart](https://www.star-history.com/svg?repos=ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog&type=date&legend=top-left)](https://www.star-history.com/#ishandutta2007/Awesome-Open-Data-Lakehouse-Catalog&type=date&legend=top-left)

---

## ❤️ Support

If this curated list helps you navigate the lakehouse catalog landscape, please consider:

- ⭐ **Starring** this repository
- 🍴 **Forking** and contributing improvements
- 📢 **Sharing** with your team and network
- ☕ **Buying me a coffee** via [GitHub Sponsors](https://github.com/sponsors/ishandutta2007)

Your support keeps this resource updated and useful for the data engineering community. Thank you! 🙏

---

<p align="center">
  <em>Made for data platform engineers, lakehouse architects, and developers evaluating Iceberg REST catalog and metadata governance infrastructure.</em><br>
  <em>Let's be honest about the gap between foundation-governed open-source catalogs and managed cloud catalog convenience.</em>
</p>
