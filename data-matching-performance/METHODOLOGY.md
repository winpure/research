
# Experimental Methodology

## 1. Study Identification

- Study: The 10 Million Record Data Matching Challenge
- Research organisation: WinPure
- Published: 18 December 2026
- Updated: 22 December 2026
- Study type: Vendor-conducted performance benchmark
- Original publication: https://winpure.com/data-matching-performance-benchmark/

## 2. Experimental Objective

Measure large-scale local record matching performance under a defined hardware, dataset and matching configuration.

The experiment evaluates processing performance rather than matching accuracy.

## 3. Dataset Preparation

The benchmark dataset combines UK Companies House records with generated variations.

| Parameter | Value |
|---|---|
| Source file | BasicCompanyDataAsOneFile-2026-12-17.csv |
| Original records | 5,691,974 |
| Generated records | 4,308,026 |
| Total records | 10,000,000 |
| Generator seed | 30261217 |
| Random shuffling | No |

Source file SHA-256:

```text
d865263254e7e6928db472466bfc36879b24c8d4343e2c1f1ed4dba2021fdf96
```

The dataset contains six fields:

- RecordID
- CompanyName
- RegAddressAddressLine1
- RegAddressPostTown
- RegAddressCounty
- RegAddressPostCode

RecordID supports traceability. Company registration numbers were retained separately and excluded from matching.

## 4. Experimental Environment

| Component | Configuration |
|---|---|
| Processor | Intel Core i7-9700 |
| Physical cores | 8 |
| Logical processors | 8 |
| Base clock | 3.00 GHz |
| Installed RAM | 32 GB |
| Storage | NVMe SSD and mechanical HDD |
| Operating environment | Windows desktop |
| Application | WinPure Clean & Match Enterprise |
| Application version | 12.0.1.5 |
| Matching module | Match |
| Matching engine | WinPure V2 |
| Processing location | Local desktop |

An earlier four-rule experiment encountered memory pressure.

Before the successful single-rule experiments, virtual memory was configured to use the NVMe SSD for paging.

The precise paging file size and Windows build are not documented in this package.

## 5. Cleansing Configuration

| Field | Operations |
|---|---|
| CompanyName | Trim surrounding spaces; remove repeated spaces, commas, periods and apostrophes |
| RegAddressPostCode | Remove spaces |

No other cleansing transformations were applied.

The cleansing stage was measured separately and took 104 seconds.

## 6. Matching Configuration

One matching rule containing five field conditions was used.

| Field | Algorithm | Similarity | Rule level |
|---|---|---:|---:|
| CompanyName | WinPure Fuzzy | 95% | 90% |
| RegAddressAddressLine1 | WinPure Fuzzy | 95% | 95% |
| RegAddressPostTown | WinPure Fuzzy | 95% | 90% |
| RegAddressCounty | Exact | 100% | 100% |
| RegAddressPostCode | Exact | 100% | 100% |

### Additional Settings

| Setting | Value |
|---|---|
| Number of matching rules | 1 |
| Rule flow | Direct |
| Knowledge Base libraries | Disabled |
| Phonetic matching | Disabled |
| Empty and null value inclusion | Disabled |
| Golden Record Identity | Disabled |

These settings describe the benchmark configuration, not a generally recommended company matching policy.

## 7. Experimental Procedure

The reported procedure comprised:

1. Preparing the ten-million-row dataset.
2. Loading the dataset into the application.
3. Applying the specified cleansing operations.
4. Configuring the V2 matching engine.
5. Executing three matching runs with unchanged rules.
6. Recording displayed execution times and candidate totals.

## 8. Measurement Definitions

| Metric | Definition |
|---|---|
| Matching time | Application-reported execution duration |
| Candidate records | Records assigned to proposed match groups |
| Candidate groups | Groups proposed by the matching engine |
| Throughput | Input row count divided by median matching duration |
| Combined stage time | Cleansing duration plus median matching duration |

The combined stage time is a calculated total, not an independently timed complete workflow.

Import, export and human review are outside the measurement scope.

Throughput does not represent pairwise comparisons per second.

## 9. Reported Results

Individual matching run results are available in [RESULTS.csv](RESULTS.csv).

The median matching duration was 148 seconds.

The candidate record and group totals were identical across the three reported runs.

## 10. Experimental Limitations

- Vendor-produced study without independent replication.
- Hybrid source and generated dataset.
- Non-random record ordering.
- Single successful matching rule configuration.
- Unisolated caching effects.
- No verification of pair-level equivalence between runs.
- No measured precision, recall or F1 score.
- No controlled comparison against competing products.
- No complete end-to-end workflow timing.

The findings must be interpreted within the documented experimental conditions.

## 11. Reproducibility Status

The published study provides the basis for this methodology.

Full reproduction remains dependent on access to the appropriate source dataset, generator implementation, matching configuration and compatible licensed software.

Additional materials will be published subject to verification and applicable reuse permissions.

## 12. References

- [Original performance benchmark](https://winpure.com/data-matching-performance-benchmark/)
- [Benchmark overview](README.md)
- [Machine-readable results](RESULTS.csv)
- [WinPure Research Centre](https://winpure.com/research/)

---

Copyright © WinPure. All rights reserved unless otherwise specified.
