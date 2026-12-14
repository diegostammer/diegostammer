<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Diego Stammer: Data Engineer and Database Administrator" src="assets/banner-light.svg" width="100%">
</picture>

<br>

I work where the data lives. I design PostgreSQL schemas that age well, keep databases fast and recoverable, and build pipelines that carry data from operational systems into analytics without dropping a row along the way.

My kind of production is a boring one. Big tables get partitioned before they hurt, migrations get tested before they run, and access is least-privilege by default.

<table>
<tr>
<td width="33%" valign="top">

#### Databases
PostgreSQL schema design, partitioning, archiving, triggers, query tuning and day-to-day administration.

</td>
<td width="33%" valign="top">

#### Data engineering
ETL/ELT in SQL, Python and Spark (AWS Glue), modeled as bronze → silver → gold lakehouse layers.

</td>
<td width="33%" valign="top">

#### Engineering
Security-first design, least-privilege access, and CI that blocks a merge until the tests pass and coverage holds.

</td>
</tr>
</table>

## Building now

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-dude-dark.svg">
    <img alt="DUDE: DUDE Understands Database Engines. An open-source database manager for Windows, macOS and Linux, in development." src="assets/card-dude-light.svg" width="49%">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/card-tutela-dark.svg">
    <img alt="Tutela: a security-first, Kubernetes-native database access gateway for AI agents and developers, in development." src="assets/card-tutela-light.svg" width="49%">
  </picture>
</p>

## Toolbox

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img alt="Data: SQL, PostgreSQL, Python, Apache Spark, AWS Glue. Build: C# / .NET, Kubernetes, Helm, Docker, Git, GitHub Actions." src="assets/stack-light.svg" width="100%">
</picture>

## From the notebook

A small PostgreSQL toolkit for **partitioned log tables**, kept as gists:

| Step | Script |
|---|---|
| Set up | [Sandbox database](https://gist.github.com/diegostammer/ff27de83011e8f3fa7d3645414895a4f) · [Log table](https://gist.github.com/diegostammer/64df4c3b0692a179c0b3fb16d15295fd) · [Seed data](https://gist.github.com/diegostammer/554ec1b8469d4dd3e9126e314a00c855) |
| Partition | [Partitioned log table](https://gist.github.com/diegostammer/0f1f16dbc054ee45270d21f827dfdb85) · [Attach a table as a partition](https://gist.github.com/diegostammer/8cf83001a2b742abb3366a0c656fa005) · [Detach / attach](https://gist.github.com/diegostammer/b2783d171e60d5fc7abfd8c92d466dc6) |
| Archive | [Archive table](https://gist.github.com/diegostammer/763301eeb28e803d0928816369bc12a8) · [Archive on delete (trigger)](https://gist.github.com/diegostammer/91a333c4285e38da16daa2fc715eb703) · [Partitioned archive](https://gist.github.com/diegostammer/a6df1be6c070ee907ac270251411adeb) |

All scripts: [gist.github.com/diegostammer](https://gist.github.com/diegostammer)

## Currently

- Building Tutela's control plane: SSO, signed policy bundles and an audit trail you can verify offline.
- Bringing SQL Server and Azure SQL to DUDE, on Windows and Linux.

<p align="right"><sub><code>SELECT 'thanks for stopping by';</code></sub></p>
