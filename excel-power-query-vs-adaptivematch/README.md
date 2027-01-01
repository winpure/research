# Excel Power Query vs WinPure AdaptiveMatch™

## A 20,000-Record Fuzzy Matching Accuracy Benchmark

**Published:** 1 January 2027  
**Research organisation:** WinPure Research  
**Research type:** Vendor-conducted synthetic record linkage benchmark  
**Software:** Microsoft Excel Power Query and WinPure Clean & Match Enterprise v12.0.1.9

## Overview

This study examines how Microsoft Excel Power Query and WinPure AdaptiveMatch™ perform when matching customer records containing realistic data inconsistencies.

The benchmark evaluates two synthetic datasets containing a combined 20,000 input records, including spelling variations, missing values, inconsistent addresses, postcode errors and multiple simultaneous field errors.

The objective is to examine the accuracy of the tested matching configurations rather than processing speed or general software superiority.

## Key Results

| Metric | Excel Power Query | WinPure AdaptiveMatch™ |
|---|---:|---:|
| Correct links | 6,052 | 7,332 |
| Incorrect links | 353 | 45 |
| Missed expected links | 1,948 | 668 |
| Precision | 94.49% | 99.39% |
| Recall | 75.65% | 91.65% |
| F1 score | 84.03% | 95.36% |
| Combined-error recall | 20.38% | 99.38% |

Under the tested conditions, AdaptiveMatch achieved:

- 21.15% more correct links.
- 87.25% fewer incorrect links.
- An 11.33 percentage-point improvement in F1 score.

These results apply to the specific datasets and configurations evaluated.

## Experimental Design

The study uses two synthetic datasets, each containing:

- 5,000 master records.
- 5,000 incoming records.
- 4,000 expected returning-customer relationships.
- 600 new customers.
- 400 lookalike records.

The Excel Power Query workflow uses four matching rules combining exact and fuzzy comparisons.

The WinPure AdaptiveMatch configuration uses six matching rules with field-specific algorithms and thresholds.

Both workflows are evaluated against known ground-truth relationships.

A predicted link requires exactly one distinct candidate master record. Ambiguous and unmatched records are treated as abstentions.

## Published Research

- [Full benchmark article](https://winpure.com/excel-power-query-vs-adaptivematch/)
- [WinPure Research Centre](https://winpure.com/research/)
- [Download benchmark evidence package](https://winpure.com/wp-content/uploads/2026/12/WinPure_Excel_Benchmark_Evidence_v1.zip)

## Supporting Evidence

The downloadable evidence package includes:

- Synthetic benchmark datasets.
- Ground-truth relationships.
- Matching result exports.
- Excel Power Query workbooks.
- Supporting scripts and evaluation code.
- File checksums.

These materials support independent examination and re-scoring of the reported results.

## Research Limitations

- The research was conducted by WinPure, the developer of AdaptiveMatch.
- Both datasets are synthetic.
- The validation dataset uses a related generation methodology.
- The workflows received different levels of configuration optimisation.
- The matching algorithms and candidate-generation methods are not equivalent.
- Independent real-world validation has not been established.
- Processing speed, memory consumption, implementation cost and usability were not evaluated.
- The results do not establish universal superiority or guarantee equivalent outcomes on other datasets.

## Suggested Citation

WinPure Research (2027). *Excel Power Query vs WinPure AdaptiveMatch: A 20,000-Record Fuzzy Matching Accuracy Benchmark.*

https://winpure.com/excel-power-query-vs-adaptivematch/

## About WinPure Research

WinPure Research publishes evidence-led experiments investigating data quality, data matching, entity resolution and identity intelligence.

Official Research Centre: https://winpure.com/research/

Official website: https://winpure.com/
