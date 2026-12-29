# Dataset provenance

Source: UK Companies House free company data product, https://download.companieshouse.gov.uk/en_output.html

Recorded snapshot: BasicCompanyDataAsOneFile-2026-12-17.csv; 5,691,974 source rows; seed 20261217; SHA-256 d865263254e7e6928db472466bfc36879b24c8d4343e2c1f1ed4dba2021fdf96. These values are from supplied metadata; the original snapshot was not supplied or independently hashed.

The supplied generator validates unique company numbers, performs seeded reservoir sampling, generates one variant for each of 43,080 selected companies, shuffles and assigns IDs. Variation counts: multiple, suffix, spelling and address each 6,462; punctuation, postcode, exact and missing each 4,308. 8,465 additional rows remain unchanged including 4,308 intentional exact copies. Missing-value generation removes an address line, town or county; it does not directly remove postcodes.

The existing evidence archive linked from the original article includes matching.csv, ground_truth.csv, variations.csv, metadata.json, nine original exports, six configurations and scripts. The original source snapshot and separate final repeat export are absent. The generator was inspected but not rerun against the original snapshot. Historical snapshot availability is unconfirmed.

Raw records and exports are not mirrored in this repository pending rights and privacy review. No third-party rights are granted by this repository.
