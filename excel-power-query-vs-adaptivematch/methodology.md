# Benchmark Methodology

## 1. Research Objective

Evaluate the record linkage accuracy of Microsoft Excel Power Query and WinPure AdaptiveMatch when matching customer records containing controlled data inconsistencies.

The study compares specific matching configurations rather than the overall capabilities of either software platform.

## 2. Dataset Design

Two synthetic datasets were used, each containing:

- 5,000 master records.
- 5,000 incoming records.
- 4,000 returning customers with known master relationships.
- 600 new customers.
- 400 lookalike records.

The combined evaluation contains 20,000 input records and 8,000 expected links.

## 3. Error Categories

Each dataset contains the following returning-customer categories:

| Category | Records per dataset |
|---|---:|
| Exact matches | 800 |
| Address variations | 400 |
| Formatting variations | 200 |
| Spelling errors | 600 |
| Reversed names | 400 |
| Missing names | 400 |
| Postcode errors | 400 |
| Combined errors | 800 |
| Total | 4,000 |

## 4. Excel Power Query Configuration

The tested optimised workflow uses four matching rules:

1. Exact email comparison.
2. Fuzzy name comparison at 0.90 with exact postcode filtering.
3. Exact name and address comparison.
4. Fuzzy multi-column comparison at 0.85.

The supporting Excel workbooks and Power Query logic are available in the published evidence package.

## 5. WinPure AdaptiveMatch Configuration

Software version: WinPure Clean & Match Enterprise v12.0.1.9.

The tested configuration uses six rules:

| Rule | Matching conditions |
|---|---|
| 1 | Exact email |
| 2 | Token Sort name (90%) and exact postcode |
| 3 | Exact address and exact name |
| 4 | WinPure Fuzzy name (90%) and exact postcode |
| 5 | Double Metaphone name, exact postcode and exact address |
| 6 | WinPure Fuzzy name (85%), Token Sort address (90%) and Levenshtein postcode (85%) |

The configuration uses Mixed Flow logic and matching against a trusted master source.

Golden record processing was disabled.

## 6. Evaluation Protocol

Matching outputs are evaluated against known ground-truth relationships.

An incoming record is assigned a predicted link only when exactly one distinct candidate master record is identified.

Records with no candidate or multiple distinct candidates are treated as abstentions.

- True positive: a predicted link agrees with ground truth.
- False positive: a predicted link is incorrect or links a record that should remain unmatched.
- False negative: an expected relationship is not correctly recovered.

An incorrect link for a returning customer contributes both a false positive and a false negative.

## 7. Evaluation Metrics

Precision = TP / (TP + FP)

Recall = TP / (TP + FN)

F1 = 2 × Precision × Recall / (Precision + Recall)

Combined results are calculated using pooled counts across both datasets rather than averaging individual dataset percentages.

## 8. Optimisation and Validation

Nine WinPure configurations and two Excel configurations were evaluated during development.

The selected configurations were subsequently evaluated on the second synthetic dataset.

The validation dataset uses a related generation methodology and should not be interpreted as independent real-world validation.

## 9. Limitations

- Vendor-conducted research.
- Synthetic datasets.
- Unequal configuration optimisation effort.
- Non-equivalent matching algorithms and candidate-generation methods.
- Group-derived WinPure links versus Excel candidate pairs.
- Exact Excel software build was not recorded.
- WinPure configuration documentation was reconstructed from experimental notes and subsequently captured in screenshots.
- No evaluation of processing speed, memory consumption, cost or usability.
- No independent reproduction or real-world validation established.

## 10. Supporting Materials

- [Published benchmark](https://winpure.com/excel-power-query-vs-adaptivematch/)
- [Download evidence package](https://winpure.com/wp-content/uploads/2026/12/WinPure_Excel_Benchmark_Evidence_v1.zip)
- [Combined benchmark results](results.csv)
- [WinPure Research Centre](https://winpure.com/research/)
