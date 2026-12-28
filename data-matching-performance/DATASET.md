
# Benchmark Dataset Documentation

## 1. Dataset Overview

The dataset was prepared for WinPure's December 2026 large-scale data matching performance benchmark.

Its purpose was to evaluate record matching performance on a ten-million-row company dataset using conventional desktop hardware.

## 2. Source Data

| Property | Details |
|---|---|
| Source organisation | UK Companies House |
| Source dataset | Basic Company Data |
| Source filename | BasicCompanyDataAsOneFile-2026-12-17.csv |
| Original records | 5,691,974 |
| Generated records | 4,308,026 |
| Total benchmark records | 10,000,000 |

Official source:

https://download.companieshouse.gov.uk/en_output.html

The benchmark combines publicly available company records with generated record variations.

It does not represent ten million distinct companies and is not an entirely synthetic dataset.

## 3. Source File Integrity

The original study reports the following SHA-256 checksum for the source file:

```text
d865263254e7e6928db472466bfc36879b24c8d4343e2c1f1ed4dba2021fdf96
```

Researchers should verify the checksum before attempting to reconstruct the original dataset.

A newer Companies House snapshot should not be assumed to produce equivalent results.

## 4. Dataset Schema

| Field | Description |
|---|---|
| RecordID | Record identifier used for traceability |
| CompanyName | Registered company name or generated variation |
| RegAddressAddressLine1 | Registered address first line |
| RegAddressPostTown | Registered address town |
| RegAddressCounty | Registered address county |
| RegAddressPostCode | Registered address postcode |

Company registration numbers were retained separately and excluded from the matching configuration.

## 5. Dataset Generation

| Parameter | Value |
|---|---|
| Original records | 5,691,974 |
| Additional generated records | 4,308,026 |
| Final dataset size | 10,000,000 |
| Generator seed | 30261217 |
| Random shuffling | No |

Generated records introduce variations into the source data to create a larger record matching workload.

The exact generation implementation and transformation parameters must be verified before the dataset can be reconstructed reliably.

The random seed alone is insufficient to reproduce the dataset.

## 6. Intended Use

The dataset is intended to support research into:

- Large-scale record matching performance
- Local data processing
- Fuzzy matching scalability
- Hardware and memory requirements
- Enterprise data quality processing

The published benchmark does not establish matching accuracy.

Candidate match groups must not be interpreted as verified duplicate entities.

## 7. Dataset Availability

| Resource | Status |
|---|---|
| Original Companies House data service | Public source |
| Exact historical source snapshot | Availability not confirmed |
| Complete benchmark dataset | Not distributed in this repository |
| Dataset generation implementation | Pending verification |
| Ground truth labels | Not published |
| Final dataset checksum | Pending verification |
| Experimental methodology | Available |
| Machine-readable results | Available |

The complete ten-million-record dataset is not currently included in this repository.

## 8. Licensing and Data Governance

Source data remains subject to the applicable Companies House terms, licensing conditions and legal requirements.

Generated variations may retain information derived from the original public records.

Public availability does not automatically establish unrestricted redistribution rights.

Dataset redistribution will be considered following verification of applicable licensing, privacy and data governance requirements.

No additional rights over third-party source data are granted by this repository.

## 9. Known Limitations

- The dataset is based on UK company records.
- Generated variations may not represent real-world error distributions.
- The dataset was not randomly shuffled.
- Matching accuracy was not evaluated.
- Candidate groups are not independently validated.
- Full dataset reconstruction has not yet been independently demonstrated.

Results should not be generalised to unrelated datasets without further testing.

## 10. Related Research Resources

- [Benchmark overview](README.md)
- [Experimental methodology](METHODOLOGY.md)
- [Machine-readable results](RESULTS.csv)
- [Original benchmark publication](https://winpure.com/data-matching-performance-benchmark/)
- [WinPure Research Centre](https://winpure.com/research/)

---

Copyright © WinPure. Third-party data remains subject to its applicable terms.
