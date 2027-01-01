# WinPure Research

### Evidence-led research in data quality, data matching, entity resolution and identity intelligence

[![Research Centre](https://img.shields.io/badge/Research-WinPure-1767D1)](https://winpure.com/research/)
[![Website](https://img.shields.io/badge/Website-WinPure.com-1767D1)](https://winpure.com/)
[![Research Approach](https://img.shields.io/badge/Approach-Reproducibility-238636)](https://winpure.com/research/)
[![Archived Research](https://img.shields.io/badge/Archived%20Research-Zenodo-1682D4)](https://zenodo.org/records/25756346)

## About WinPure Research

WinPure Research is an industry research initiative focused on the practical challenges of improving data quality, identifying duplicate records, resolving entities and establishing trusted identities across complex datasets.

This repository is the official GitHub home for WinPure's research materials, benchmark methodologies, experimental configurations and supporting reproducibility resources.

Our objective is to help researchers, data engineers, software architects and enterprise data professionals better understand the accuracy, performance, scalability and practical limitations of modern data quality and entity resolution technologies.

**Official Research Centre:**  
https://winpure.com/research/

## Published Research & Benchmarks

WinPure publishes original technical experiments through its official Research Centre, with selected research reports and supporting materials archived on Zenodo and assigned persistent Digital Object Identifiers (DOIs).

### Research Catalogue

| Research study | Dataset size | Research focus | GitHub | Archived report |
|---|---:|---|---|---|
| Data Matching Performance Benchmark | 10,000,000 records | Performance and scalability | [Materials](data-matching-performance/) | [DOI](https://doi.org/10.5281/zenodo.25731011) |
| Data Matching Accuracy Benchmark | 100,000 records | Precision, recall and F1 | [Materials](data-matching-accuracy/) | [DOI](https://doi.org/10.5281/zenodo.25756346) |
| Excel Power Query vs WinPure AdaptiveMatch™ | 20,000 records | Comparative fuzzy matching accuracy | [Materials](excel-power-query-vs-adaptivematch/) | No DOI assigned |

### 1. The 10 Million Record Data Matching Challenge

**A Large-Scale Performance Benchmark on Desktop Hardware**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25731011.svg)](https://doi.org/10.5281/zenodo.25731011)

An investigation into large-scale data matching performance using 10 million company records and generated variations.

The study examines processing performance using the V2 matching engine in WinPure Clean & Match Enterprise v12 on a Windows desktop environment.

#### Key findings

| Metric | Reported result |
|---|---:|
| Input records | 10,000,000 |
| Median matching time | 148 seconds |
| Cleansing time | 104 seconds |
| Matching throughput | Approximately 67,568 input records per second |
| Candidate records | 1,564,581 |
| Candidate groups | 771,742 |
| Installed RAM | 32 GB |

The published methodology describes the test environment, dataset characteristics, matching configuration, measured results and experimental limitations.

This is a processing performance benchmark. Candidate groups were not independently validated as genuine duplicate entities, and matching accuracy was not measured.

**Research resources**

- [Original research article](https://winpure.com/data-matching-performance-benchmark/)
- [GitHub research materials](data-matching-performance/)
- [Experimental methodology](data-matching-performance/METHODOLOGY.md)
- [Benchmark results](data-matching-performance/RESULTS.csv)
- [Reproduction instructions](data-matching-performance/REPRODUCE.md)
- [Zenodo technical research report](https://zenodo.org/records/25731011)

**Archival publication:** 28 December 2026  
**Version:** 1.0  
**DOI:** https://doi.org/10.5281/zenodo.25731011

### 2. Improving Company Record Matching Accuracy Through Progressive Rule Optimisation

**A 100,000-Record Benchmark**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25756346.svg)](https://doi.org/10.5281/zenodo.25756346)

An evaluation of nine successive matching configurations using a labelled dataset of 100,000 company records derived from UK Companies House data.

The study investigates how progressive data preparation and matching rule optimisation can improve the recovery of genuine matching pairs while maintaining high pairwise precision.

#### Key findings

| Metric | Baseline | Final |
|---|---:|---:|
| True positives | 7,838 | 39,416 |
| False positives | 30 | 148 |
| False negatives | 35,242 | 3,664 |
| Pairwise precision | 99.62% | 99.63% |
| Pairwise recall | 18.19% | 91.49% |
| F1 score | 30.77% | 95.39% |

The final configuration recovered 5.03 times as many genuine matching pairs as the baseline, reducing missed pairs by 89.6%.

Matching configurations were optimised and evaluated on the same labelled dataset. No independent holdout evaluation or competing software comparison was performed.

The supporting evaluation script enables independent recalculation of the reported accuracy metrics using the original exports and ground truth.

**Research resources**

- [Original research article](https://winpure.com/data-matching-accuracy-benchmark/)
- [GitHub research materials](data-matching-accuracy/)
- [Experimental methodology](data-matching-accuracy/METHODOLOGY.md)
- [Benchmark results](data-matching-accuracy/RESULTS.csv)
- [Evaluation script](data-matching-accuracy/evaluate.py)
- [Dataset generation script](data-matching-accuracy/generate_dataset.py)
- [Reproduction instructions](data-matching-accuracy/REPRODUCE.md)
- [Zenodo technical research report](https://zenodo.org/records/25756346)

**Archival publication:** 29 December 2026  
**Version:** 1.0  
**DOI:** https://doi.org/10.5281/zenodo.25756346

### 3. Excel Power Query vs WinPure AdaptiveMatch™

**A 20,000-Record Fuzzy Matching Accuracy Benchmark**

A vendor-conducted comparison of an optimised four-rule Excel Power Query workflow and a six-rule WinPure AdaptiveMatch configuration across two synthetic customer record linkage datasets, each containing 5,000 master and 5,000 incoming records.

#### Key findings

| Metric | Excel Power Query | WinPure AdaptiveMatch™ |
|---|---:|---:|
| Correct links | 6,052 | 7,332 |
| Incorrect links | 353 | 45 |
| Missed expected links | 1,948 | 668 |
| Precision | 94.49% | 99.39% |
| Recall | 75.65% | 91.65% |
| F1 score | 84.03% | 95.36% |
| Combined-error recall | 20.38% | 99.38% |
| Ambiguous incoming records | 12 | 45 |

Under the tested conditions, AdaptiveMatch recovered 21.15% more correct links and produced 87.25% fewer incorrect links. The results are pooled across both datasets.

The study uses synthetic data, unequal configuration optimisation effort and non-equivalent matching methods. The second dataset uses a related generation methodology. Independent real-world validation and independent reproduction have not been established. Processing speed, memory consumption, cost and usability were not evaluated.

**Research resources**

- [Original research article](https://winpure.com/excel-power-query-vs-adaptivematch/)
- [GitHub research materials](excel-power-query-vs-adaptivematch/)
- [Experimental methodology](excel-power-query-vs-adaptivematch/methodology.md)
- [Benchmark results](excel-power-query-vs-adaptivematch/results.csv)
- [Reproduction guidance](excel-power-query-vs-adaptivematch/reproduction.md)
- [Downloadable evidence package](https://winpure.com/wp-content/uploads/2026/12/WinPure_Excel_Benchmark_Evidence_v1.zip)
- [Citation metadata](excel-power-query-vs-adaptivematch/CITATION.cff)

**Publication:** 1 January 2027  
**Version:** 1.0.0  
**DOI:** Not assigned

### Additional Research

Other published research available through the WinPure Research Centre covers:

- Patient matching and healthcare record linkage
- Customer data deduplication
- Product master data matching
- Data reconciliation
- Data migration and validation
- REST API automation and performance

Visit the [WinPure Research Centre](https://winpure.com/research/) for the current catalogue of published studies.

Additional GitHub research packages and archival publications will be introduced progressively, subject to evidence, licensing and disclosure review.

## Research Areas

| Research area | Focus |
|---|---|
| Data quality | Profiling, cleansing, standardisation and validation |
| Data matching | Exact, fuzzy, phonetic and adaptive matching |
| Entity resolution | Identity resolution, record linkage and entity consolidation |
| Data deduplication | Duplicate detection, grouping and record consolidation |
| Performance engineering | Processing speed, scalability and resource utilisation |
| Matching accuracy | Precision, recall, false positives and false negatives |
| Identity intelligence | Trusted identities, golden records and explainable matching |
| Healthcare data | Patient matching and healthcare record linkage |
| Data reconciliation | Cross-system comparison and migration validation |
| API automation | Self-hosted data quality and matching workflows |

## Reproducibility Framework

Where applicable, each research package aims to provide:

1. Research objectives and experimental questions.
2. Dataset descriptions, provenance and usage permissions.
3. Downloadable datasets or dataset generation instructions.
4. Ground truth and expected outcomes.
5. Software versions and experimental configurations.
6. Hardware and operating environment specifications.
7. Step-by-step reproduction instructions.
8. Evaluation metrics and measured results.
9. Known limitations and potential sources of bias.
10. Version history and citation information.

Reproduction requirements may vary depending on the nature of the experiment, dataset availability and software licensing.

The availability of supporting research materials does not necessarily establish complete reproducibility. Individual packages document outstanding requirements and evidence limitations.

## Research Integrity and Transparency

WinPure is a commercial developer of data quality and entity resolution software.

Research published in this repository is vendor-produced unless explicitly identified otherwise.

Our research principles are:

- Clearly distinguish measured results from estimates and assumptions.
- Document experimental conditions and configurations.
- Report relevant limitations and sources of uncertainty.
- Avoid unsupported performance or accuracy claims.
- Distinguish processing performance from matching accuracy.
- Distinguish internal replication from independent reproduction.
- Avoid direct comparisons between incompatible benchmark methodologies.
- Encourage independent replication and constructive technical feedback.
- Maintain transparent version histories and corrections.

Publication on GitHub or Zenodo does not imply independent validation, academic peer review or endorsement by the hosting platform.

## Repository Structure

### Published research packages

| Directory | Description | Status |
|---|---|---|
| [data-matching-performance/](data-matching-performance/) | Large-scale performance benchmark | Published |
| [data-matching-accuracy/](data-matching-accuracy/) | Pairwise matching accuracy benchmark | Published |
| [excel-power-query-vs-adaptivematch/](excel-power-query-vs-adaptivematch/) | Comparative synthetic fuzzy matching accuracy benchmark | Published |

### Planned research packages

- `patient-matching/`
- `data-reconciliation/`
- `rest-api-benchmarks/`
- `datasets/`
- `methodology/`

Each package includes, or will include, its own documentation and applicable usage terms.

## Research Environment

WinPure research may use technologies including:

- WinPure Clean & Match Enterprise
- AdaptiveMatch
- MatchAI
- Senzing entity resolution technology
- WinPure REST API
- Public and synthetic datasets
- Controlled record linkage experiments
- Self-hosted and on-premises processing environments

The specific technologies, versions and configurations used are documented within individual studies where available.

## Data Privacy and Licensing

This repository is intended for approved public research materials.

Confidential customer data, personal information, proprietary software source code, credentials and commercial licence keys must not be published.

Licensing and reuse permissions are specified for individual research materials, datasets and supporting code.

Where expressly indicated in the individual research package:

- WinPure-authored research documentation and original benchmark results are licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
- Included WinPure-authored supporting scripts may be licensed separately under the MIT License.
- Proprietary software and third-party data are excluded from these licence grants.

Public availability does not automatically grant unrestricted reuse or redistribution rights.

WinPure's commercial software remains subject to its applicable software licensing terms.

## Citing WinPure Research

When referencing a WinPure study, please include:

- Author or organisation
- Research title
- Publication date
- Research version, where available
- Original publication URL or archival DOI

Use the version-specific DOI when citing results from a particular archived research report.

### Performance benchmark citation

WinPure. (2026). The 10 Million Record Data Matching Challenge: A Large-Scale Performance Benchmark on Desktop Hardware (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25731011

[Machine-readable citation metadata](data-matching-performance/CITATION.cff)

### Accuracy benchmark citation

WinPure. (2026). Improving Company Record Matching Accuracy Through Progressive Rule Optimisation: A 100,000-Record Benchmark (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.25756346

[Machine-readable citation metadata](data-matching-accuracy/CITATION.cff)

### Excel Power Query vs AdaptiveMatch benchmark citation

WinPure Research. (2027). Excel Power Query vs WinPure AdaptiveMatch: A 20,000-Record Fuzzy Matching Accuracy Benchmark (Version 1.0.0). https://winpure.com/excel-power-query-vs-adaptivematch/

[Machine-readable citation metadata](excel-power-query-vs-adaptivematch/CITATION.cff)

### General research reference

> WinPure Research. Research into data quality, data matching, entity resolution and identity intelligence. https://winpure.com/research/

## Collaboration and Feedback

WinPure welcomes constructive technical feedback, research collaboration, reproducibility discussions and independent evaluation.

Researchers and data professionals may use [GitHub Issues](https://github.com/winpure/research/issues) to report methodological questions, documentation errors or reproducibility concerns.

For commercial or research partnership enquiries, please contact WinPure through its official website.

## Official Resources

- [WinPure Research Centre](https://winpure.com/research/)
- [WinPure Clean & Match Enterprise](https://winpure.com/clean-match-enterprise/)
- [Entity Resolution Software](https://winpure.com/entity-resolution-ai/)
- [WinPure REST API](https://winpure.com/clean-match-api/)
- [System Requirements](https://winpure.com/system-requirements/)
- [Official WinPure Website](https://winpure.com/)

---

**WinPure Research**

Advancing practical, transparent and reproducible research in data quality, data matching, entity resolution and identity intelligence.

Copyright © 2027 WinPure. All rights reserved unless otherwise specified.
