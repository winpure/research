
# Data Matching Performance Benchmark

## The 10 Million Record Data Matching Challenge

**Research organisation:** WinPure  
**Published:** 18 December 2026  
**Original study updated:** 22 December 2026  
**Research type:** Vendor-conducted performance benchmark  
**Software:** WinPure Clean & Match Enterprise v12.0.1.5  
**Engine:** WinPure V2 Matching Engine  
**Reproducibility package:** In preparation

## Research Objective

Evaluate the processing performance of large-scale company record matching on conventional desktop hardware without relying on cloud processing infrastructure.

## Key Results

| Metric | Result |
|---|---:|
| Input records | 10,000,000 |
| Median matching time | 148 seconds |
| Cleansing time | 104 seconds |
| Input records per second | 67,568 |
| Candidate records | 1,564,581 |
| Candidate groups | 771,742 |
| Installed RAM | 32 GB |

## Experimental Environment

| Component | Specification |
|---|---|
| Processor | Intel Core i7-9700 |
| CPU cores | 8 |
| RAM | 32 GB |
| Storage | NVMe SSD and mechanical HDD |
| Platform | Windows desktop |
| Software version | 12.0.1.5 |
| Matching rules | 1 |
| Field conditions | 5 |

## Dataset

The experiment used UK Companies House data supplemented with generated record variations.

| Dataset component | Records |
|---|---:|
| Original records | 5,691,974 |
| Generated records | 4,308,026 |
| Total | 10,000,000 |

The dataset includes repeated records and artificial variations. It does not represent ten million distinct companies.

## Repeated Matching Runs

| Run | Execution time (seconds) |
|---|---:|
| 1 | 148 |
| 2 | 148 |
| 3 | 146 |

The reported candidate record and group totals remained consistent across the three runs.

## Interpretation and Limitations

- The results apply to the specific dataset, hardware and matching configuration tested.
- Matching accuracy was not evaluated in this experiment.
- Candidate groups are not confirmed duplicate entities.
- Import, export and manual review were excluded from the timings.
- The cleansing and matching stages were timed separately.
- An earlier configuration involving four rules experienced memory constraints.
- The dataset was not randomly shuffled.
- The study was conducted by WinPure and has not been independently validated.
- These results do not constitute a comparative benchmark against competing products.

## Reproducibility Resources

The following supporting materials are planned for this directory:

- Detailed experimental methodology
- Machine-readable benchmark results
- Dataset provenance and generation instructions
- Matching configuration
- Step-by-step reproduction instructions
- Citation metadata
- Applicable licensing and reuse terms

The complete reproducibility package is not yet available.

## Original Publication

[The 10 Million Record Data Matching Challenge](https://winpure.com/data-matching-performance-benchmark/)

The original publication contains the detailed methodology, experimental screenshots, configuration settings and research limitations.

## Suggested Citation

WinPure (2026). The 10 Million Record Data Matching Challenge. WinPure Research.

https://winpure.com/data-matching-performance-benchmark/

## Related Resources

- [WinPure Research Centre](https://winpure.com/research/)
- [WinPure Research Repository](https://github.com/winpure/research)
- [WinPure Clean & Match Enterprise](https://winpure.com/clean-match-enterprise/)

---

Copyright © WinPure. All rights reserved unless otherwise specified.
