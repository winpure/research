# Reproduction instructions

## Recalculate scores (no WinPure licence needed)
Obtain the existing evidence archive linked in the [original study](https://winpure.com/data-matching-accuracy-benchmark/), subject to applicable rights. Extract locally. Place evaluate.py, ground_truth.csv and all nine Experiment-*.csv files in the same directory. Run Python 3 (standard library only):

```sh
python evaluate.py > recalculated.csv
```

Compare the output with RESULTS.csv. All nine rows were reproduced from the supplied archive on 29 December 2026. This checks scoring from exports, not matching engine execution. The script uses unique unordered group pairs and registration-number labels.

## Regenerate inputs
Obtain the exact historical Companies House snapshot, verify its SHA-256 against metadata.json, then run `python generate_dataset.py /path/to/source.csv` in a writable directory without an existing winpure_benchmark_100k folder. Compare generated files against the retained originals. This step has not been executed in this review. A newer snapshot is not an exact substitute.

## Repeat matching
Use licensed WinPure Clean & Match Enterprise v12.0.1.6, the original dataset and available configurations. Map imported column names to the configuration fields (the generator uses dotted address headers; saved configurations use undotted headers). Exclude registration numbers from matching. Apply reconstructed cleansing in METHODOLOGY.md for the final repeat. Export group membership with RecordID and Group ID, score against ground truth and compare candidate pair sets to the original final export. The article reports exact agreement, but the repeat export is absent from the supplied archive. Baseline aggregate agreement is reported; baseline pair membership was not compared. Exact reproduction of every intermediate stage is not established. Record software build, environment, configuration and deviations. No timing or independent holdout claim is made.
