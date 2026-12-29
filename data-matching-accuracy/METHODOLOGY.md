# Methodology

## Design
56,920 original Companies House records and 43,080 generated variants form a shuffled dataset of 100,000 rows. Each selected company receives one additional record. Registration numbers define ground truth and are excluded from matching inputs. RecordID is an evaluation identifier. Matching fields: company name, address line 1, town, county and postcode.

## Configurations
Nine stages are named in RESULTS.csv. Names describe intended changes, not isolated causal effects. The baseline uses four fuzzy comparisons at 95% and exact postcode, with empty/null inclusion and Knowledge Base disabled. The article reports reconstructed final cleansing: remove postcode spaces; remove leading, trailing and repeated company-name spaces, commas, dots and apostrophes (postcode operation remains selected).

Recovered final configuration (saved with application version 12.0.1.5, used in reported v12.0.1.6 repeat): four rules, 13 conditions. Rule 1: company name fuzzy 98% with Company Type dictionary; address line 1, town and county fuzzy 95% with Address Part dictionary and empty allowed; postcode exact. Rule 2: exact name and postcode. Rule 3: fuzzy name 95%, exact address line 1 and postcode. Rule 4: exact name, address line 1 and town. Null inclusion and Golden Records disabled. See original article for full table. Saved configurations exist for stages 1, 4, 5, 6, 7 and recovered final; exact historical settings for all stages are not established.

## Evaluation
For each exported group, enumerate unique unordered RecordID pairs and deduplicate across groups. A true positive shares a registration number; a false positive does not. False negatives are genuine pairs absent from candidate output. Precision = TP/(TP+FP); recall = TP/(TP+FN); F1 = 2TP/(2TP+FP+FN). The evaluator reports percentages rounded to two decimals. Total genuine pairs: 43,080. Candidate groups are not authorised merges.

## Limitations
Same-dataset tuning and evaluation, generated errors, registration-number identity definition, incomplete historical settings, no independent holdout or competitor comparison. The reported final repeat is not independently checked here because its separate export was not supplied. No general accuracy or performance guarantee.
