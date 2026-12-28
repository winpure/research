
# Benchmark Reproduction Guide

## 1. Purpose

This guide documents the procedure for attempting to reproduce WinPure's December 2026 ten-million-record data matching performance benchmark.

The objective is to enable transparent technical evaluation of the reported performance under equivalent experimental conditions.

## 2. Reproducibility Status

**Status: Partially documented; full reproduction pending.**

The experimental methodology, dataset description and reported results are publicly documented.

Full reproduction remains dependent on obtaining and verifying the original dataset, generation implementation, complete matching configuration and compatible licensed software.

Independent reproduction has not yet been demonstrated.

## 3. Prerequisites

| Requirement | Original configuration |
|---|---|
| Operating environment | Windows desktop |
| Processor | Intel Core i7-9700 |
| Physical CPU cores | 8 |
| Installed RAM | 32 GB |
| Storage | NVMe SSD and mechanical HDD |
| Virtual memory | NVMe SSD paging |
| Software | WinPure Clean & Match Enterprise |
| Software version | 12.0.1.5 |
| Matching engine | WinPure V2 |
| Input records | 10,000,000 |

A compatible software licence is required.

Alternative hardware or software versions may produce different results.

## 4. Obtain the Source Dataset

Refer to [DATASET.md](DATASET.md) for source provenance, dataset structure, generation parameters and the reported source checksum.

The original experiment used:

- 5,691,974 Companies House source records
- 4,308,026 generated records
- 10,000,000 total input records

Verify the original source file against the documented SHA-256 checksum.

The exact historical source snapshot and generation implementation must be obtained before attempting an equivalent reconstruction.

Do not substitute a newer dataset and describe the resulting experiment as an exact reproduction.

## 5. Prepare the Experimental Environment

1. Record the operating system version and build.
2. Record the processor, installed RAM and storage configuration.
3. Document available physical and virtual memory.
4. Install the specified WinPure software version.
5. Confirm that the V2 matching engine is available.
6. Record relevant background workloads and system conditions.

The original Windows build and precise paging file size remain unconfirmed.

These additional environment checks are recommended for future reproduction attempts.

## 6. Prepare and Import the Dataset

1. Obtain or reconstruct the original benchmark dataset.
2. Verify the total input record count.
3. Confirm the six-field dataset schema.
4. Preserve the original record ordering.
5. Import the dataset into WinPure Clean & Match Enterprise.

The dataset must not be randomly shuffled when attempting to reproduce the original experimental conditions.

Record import duration separately.

## 7. Apply the Cleansing Configuration

Apply the cleansing operations documented in Section 5 of [METHODOLOGY.md](METHODOLOGY.md).

The original study applied transformations to company names and postcodes.

Record the cleansing execution time separately from matching execution time.

The reported reference cleansing duration was 104 seconds.

## 8. Configure the Matching Engine

Use the Match module with the WinPure V2 matching engine.

Configure one matching rule containing the five field conditions documented in Section 6 of [METHODOLOGY.md](METHODOLOGY.md).

Verify:

- Matching algorithms
- Similarity thresholds
- Rule-level settings
- Empty and null value handling
- Knowledge Base settings
- Phonetic matching settings
- Golden Record Identity settings
- Rule flow configuration

Do not introduce additional matching rules or transformations when attempting an equivalent reproduction.

## 9. Execute the Benchmark

Perform three matching runs using the same dataset and unchanged matching configuration.

For each run, record:

- Input record count
- Matching execution time
- Candidate record count
- Candidate group count
- Software version
- Hardware configuration
- Relevant memory and storage observations
- Errors or warnings

Document application restarts, cache conditions and other environmental changes between runs.

The original study did not isolate caching effects.

## 10. Reference Results

| Run | Matching time | Candidate records | Candidate groups |
|---|---:|---:|---:|
| 1 | 148 seconds | 1,564,581 | 771,742 |
| 2 | 148 seconds | 1,564,581 | 771,742 |
| 3 | 146 seconds | 1,564,581 | 771,742 |

| Summary metric | Reported or calculated value |
|---|---:|
| Median matching time | 148 seconds |
| Mean matching time | 147.33 seconds |
| Minimum matching time | 146 seconds |
| Maximum matching time | 148 seconds |
| Median-based input throughput | 67,568 records/second |
| Cleansing time | 104 seconds |
| Combined cleansing and median matching time | 252 seconds |

Machine-readable reference results are available in [RESULTS.csv](RESULTS.csv).

The combined stage time is calculated and does not represent a separately measured end-to-end workflow.

## 11. Evaluate Reproduction Results

Compare the observed results against the published reference values.

Matching execution times may vary due to hardware, operating system, memory availability, storage performance and background activity.

Identical candidate record and group totals alone do not establish identical matching outcomes.

Where possible, compare individual group memberships and record-level outputs.

No formal performance acceptance tolerance has yet been established.

Matching accuracy must be evaluated separately using appropriate ground truth.

## 12. Reporting Independent Results

Researchers attempting to reproduce the benchmark are encouraged to document:

- Dataset provenance and integrity checks
- Complete hardware and software specifications
- Matching configuration
- Individual execution times
- Candidate record and group totals
- Deviations from the original methodology
- Errors, limitations and unsuccessful runs
- Supporting execution logs or screenshots

Both successful and unsuccessful reproduction attempts are valuable.

Results obtained using different datasets or configurations should be identified as separate experiments.

## 13. Outstanding Reproducibility Requirements

- Verified original source dataset
- Verified dataset generation implementation
- Final benchmark dataset checksum
- Exported matching configuration
- Complete experimental environment details
- Original execution evidence
- Independent reproduction

This guide will be updated as additional verified research materials become available.

## 14. References

- [Benchmark overview](README.md)
- [Experimental methodology](METHODOLOGY.md)
- [Dataset documentation](DATASET.md)
- [Machine-readable results](RESULTS.csv)
- [Original benchmark publication](https://winpure.com/data-matching-performance-benchmark/)
- [WinPure Research Centre](https://winpure.com/research/)

---

Copyright © WinPure. All rights reserved unless otherwise specified.
