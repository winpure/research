# Reproduction and Verification Guide

## 1. Purpose

This guide describes how to inspect, verify and attempt to reproduce the reported Excel Power Query versus WinPure AdaptiveMatch benchmark results.

Independent re-scoring of existing matching outputs and full experimental reproduction are distinct activities.

## 2. Download the Evidence

Download the published evidence package:

[WinPure Excel Benchmark Evidence v1](https://winpure.com/wp-content/uploads/2026/12/WinPure_Excel_Benchmark_Evidence_v1.zip)

The package contains synthetic datasets, ground truth, matching outputs, Excel workbooks, supporting scripts, evaluation code and file checksums.

Extract the archive and consult its accompanying documentation.

## 3. Verify File Integrity

Compare the extracted files against the supplied checksums using the documented checksum method.

Record any missing files or checksum discrepancies before proceeding.

## 4. Independently Re-score Existing Results

1. Identify the original and validation datasets.
2. Locate the corresponding ground-truth files.
3. Locate the Excel and WinPure matching exports.
4. Inspect the supplied evaluation code and its instructions.
5. Run the evaluation against the corresponding matching outputs.
6. Compare the calculated metrics with the published results.

This activity does not require rerunning the original matching engines.

## 5. Expected Combined Results

| Metric | Excel Power Query | WinPure AdaptiveMatch |
|---|---:|---:|
| True positives | 6052 | 7332 |
| False positives | 353 | 45 |
| False negatives | 1948 | 668 |
| Precision | 94.49% | 99.39% |
| Recall | 75.65% | 91.65% |
| F1 score | 84.03% | 95.36% |
| Combined-error recall | 20.38% | 99.38% |

Percentages are rounded to two decimal places.

Machine-readable results are available in [results.csv](results.csv).

## 6. Full Experimental Reproduction

To attempt reproduction of the original matching workflows:

- Use the supplied synthetic datasets.
- Inspect the original Excel Power Query workbooks and matching logic.
- Use WinPure Clean & Match Enterprise v12.0.1.9 where available.
- Reconstruct the documented six-rule AdaptiveMatch configuration.
- Preserve the original master and incoming record roles.
- Export the matching results.
- Apply the documented evaluation protocol.
- Compare the results with the published benchmark.

See [methodology.md](methodology.md) for matching configurations and scoring definitions.

Access to the appropriate software and licences may be required.

## 7. Reproduction Limitations

The exact Excel build was not recorded.

The WinPure configuration was documented from experimental notes and subsequently captured in screenshots.

Differences in software versions, configuration, data handling or candidate generation may affect reproduced results.

Independent re-scoring can verify reported metrics from supplied outputs but does not independently establish that the original software generated those outputs.

Full independent experimental reproduction and real-world validation have not been established.

## 8. Reporting Discrepancies

Researchers identifying discrepancies are encouraged to document:

- Software versions.
- Dataset and evidence package versions.
- Matching configurations.
- Evaluation procedures.
- Expected and observed results.

Questions or documented discrepancies may be submitted through the GitHub repository Issues section or directly to WinPure.

## 9. Research References

- [Published benchmark](https://winpure.com/excel-power-query-vs-adaptivematch/)
- [Benchmark methodology](methodology.md)
- [Machine-readable results](results.csv)
- [WinPure Research Centre](https://winpure.com/research/)
- [Contact WinPure](https://winpure.com/contact/)
