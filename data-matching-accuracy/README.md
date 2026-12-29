# Improving Company Record Matching Accuracy Through Progressive Rule Optimisation

## A 100,000-Record Benchmark

**WinPure Original Research | Version 1.0 | December 2026**

[Original Research Article](https://winpure.com/data-matching-accuracy-benchmark/) | [WinPure Research Centre](https://winpure.com/research/)

## Research Overview

This study evaluates nine successive matching configurations on a labelled dataset of 100,000 company records derived from UK Companies House data.

The objective was to investigate how progressive data preparation and matching rule optimisation could improve the recovery of genuine matching pairs while maintaining high precision.

## Key Findings

| Metric | Baseline | Final |
|---|---:|---:|
| True positives | 7,838 | 39,416 |
| False positives | 30 | 148 |
| False negatives | 35,242 | 3,664 |
| Pairwise precision | 99.62% | 99.63% |
| Pairwise recall | 18.19% | 91.49% |
| F1 score | 30.77% | 95.39% |

The final configuration recovered 5.03 times as many genuine matching pairs as the baseline, reducing missed pairs by 89.6%.

## Experimental Results

| Experiment | Precision | Recall | F1 |
|---|---:|---:|---:|
| 1. Baseline | 99.62% | 18.19% | 30.77% |
| 2. Empty values | 94.25% | 58.41% | 72.12% |
| 3. Postcode standardisation | 94.93% | 70.09% | 80.64% |
| 4. Knowledge Base | 96.66% | 71.08% | 81.92% |
| 5. Higher name similarity | 99.30% | 63.20% | 77.24% |
| 6. Multi-rule matching | 99.40% | 73.15% | 84.28% |
| 7. Spelling recovery | 99.32% | 83.93% | 90.98% |
| 8. Company name standardisation | 99.62% | 89.35% | 94.20% |
| 9. Missing postcodes | 99.63% | 91.49% | 95.39% |

## Dataset

- 100,000 total records
- 56,920 original company records
- 43,080 generated additional records
- 43,080 genuine matching pairs
- Company registration numbers retained separately as ground truth
- Registration numbers excluded from matching inputs

The generated variations simulate spelling errors, punctuation differences, company suffix variations, missing values and address inconsistencies.

## Reproducibility

The original article reports that the final experiment was repeated on 18 December 2026 using WinPure Clean & Match Enterprise v12.0.1.6.

The internal replication achieved identical membership across all 39,564 candidate pairs.

The supplied evaluation script enables independent recalculation of the reported pairwise accuracy metrics from the original exports and ground truth without requiring a WinPure software licence.

The separate replication export is not included in the original evidence archive.

## Research Materials

| File | Description |
|---|---|
| METHODOLOGY.md | Experimental design and evaluation methodology |
| DATASET.md | Dataset provenance and limitations |
| REPRODUCE.md | Reproduction instructions |
| RESULTS.csv | Results from all nine experiments |
| CITATION.cff | Citation metadata |
| LICENSE.md | Licensing and redistribution conditions |
| evaluate.py | Pairwise accuracy evaluation script |
| generate_dataset.py | Dataset generation script |
| metadata.json | Recorded dataset provenance |

The original research article provides access to the existing evidence package.

Raw company records, matching exports and configuration files are not mirrored in this repository pending redistribution and disclosure review. Publication of the scripts is subject to licensing approval.

## Research Limitations

- This is vendor-conducted research, not independent validation.
- Matching rules were optimised and evaluated on the same labelled dataset.
- No independent holdout dataset was evaluated.
- Generated variations may differ from operational data.
- Complete historical configurations are unavailable for some experiments.
- No competing software was evaluated.
- Results do not establish universal matching accuracy.
- No processing-speed benchmark is reported.

## Related Research

- [10 Million Record Data Matching Performance Benchmark](../data-matching-performance/)
- [WinPure Research Centre](https://winpure.com/research/)
- [WinPure Data Matching Software](https://winpure.com/data-matching-software/)

## Citation

WinPure (2026). Improving Company Record Matching Accuracy Through Progressive Rule Optimisation: A 100,000-Record Benchmark. Version 1.0.

A permanent DOI will be added following archival publication.

## About WinPure Research

WinPure Research is an industry research initiative focused on data quality, data matching, entity resolution and identity intelligence.

Our objective is to publish transparent methodologies, measurable results and supporting evidence that enable technical evaluation and reproducibility.

Official website: [winpure.com](https://winpure.com/)
