# Data card: French motor insurance teaching sample

## Source and rights

Public sources: OpenML [41214, freMTPL2freq](https://www.openml.org/search?type=data&id=41214) and [41215, freMTPL2sev](https://www.openml.org/search?type=data&id=41215), both **version 1**, sourced from the CASdatasets motor third-party liability data. Both OpenML API metadata records specify **CC0**. This sample is derived from real data, not synthetic. The source attribution and immutable file checksums are in `manifest.json`.

The downloaded frequency file contains **678,013 rows** and the severity file **26,639 claim-cost rows**. Some descriptive web text quotes 677,991 policies; the manifest records the actual downloaded version, not that older descriptive count.

## A deliberate, consistent target

The original frequency field `ClaimNb` does not always agree with the number of corresponding rows in the severity file. We retain it as **ReportedClaimCount** for audit only. In the full frequency file, **9,117 policies** have a disagreement. We do not silently overwrite it, discard all disagreements, cap counts, or claim that the two source tables perfectly reconcile.

For this workshop:

- **ClaimCount** = number of severity-file records matched to a policy ID.
- **ClaimAmount** = sum of those matched monetary amounts.
- A policy with no matching severity record gets zero **recorded** count and cost. This is not proof that no claim occurred or that the ultimate cost is zero.
- **195 severity records** have no matching frequency policy; they cannot be assigned risk factors and are excluded from the join.
- All matched costs are nonnegative in this source. No count or cost is clipped, winsorised or inflation-adjusted.
- All positive exposures are retained, including **1,224 source policies with exposure over one year**. Exposure is years of cover, not a probability; we do not clip it to one.

Thus the target is **claims represented in this historical cost extract**, rather than all reported claims or ultimate incurred losses. The pricing exercise is internally consistent but simplified. Real pricing would need reconciled claim definitions, development, coverage, inflation and underwriting-time information.

## Sampling and splitting

1. Join the full version-1 sources by policy ID and derive the target above.
2. Draw 50,000 policies uniformly with random seed 2026. Do not oversample claimants; doing so would distort the claim rate.
3. Hash all nine original risk fields (area, vehicle power/age, driver age, bonus–malus, brand, fuel, density and region) to define `GroupID`. Every identical risk profile stays in one partition.
4. Assign groups by a deterministic hash rule to roughly 60% training, 20% validation and 20% test. The exact split is **30,050 / 9,942 / 10,008**.

Grouping is a conservative proxy for possible repeated risks. It can group unrelated drivers with identical features and cannot identify every repeated driver, because no reliable driver identifier or calendar sequence is supplied. This is a teaching split, not a certified out-of-time validation.

The final test file omits outcome labels. The instructor labels are generated in ignored `private/`. Anyone could reconstruct labels from these open sources; this is an educational holdout by agreement, not a secure competition benchmark.

## Data dictionary

| Column | Meaning | Use |
|---|---|---|
| IDpol | Source policy identifier | Join/submission only; never a predictor |
| Exposure | Duration of cover in years | Training weight and expected-count conversion; never a risk feature |
| ClaimCount | Number of matched cost-table claim records | Frequency target |
| ClaimAmount | Sum of matched costs, historical EUR | Severity calculation / cost diagnostics |
| ReportedClaimCount | Original `ClaimNb` | Source reconciliation only; excluded from test features and models |
| DrivAge | Driver age, years | Predictor; fixed age bands for GLM |
| VehAge | Vehicle age, years | Predictor; fixed age bands for GLM |
| BonusMalus | Prior insurance rating score, assumed available at inception | Optional predictor; timing cannot be audited in this extract |
| VehGas | Fuel category | Predictor |
| VehPower | Coded vehicle power | Extended predictor; do not interpret as horsepower |
| Density | Population density for area of residence | Extended predictor; log(1+density) transformation |
| Area | Ordered area code | Extended categorical predictor |
| VehBrand | Anonymised vehicle brand code | Extended categorical predictor |
| Region | French region code | Extended categorical predictor |
| GroupID | Hash of original risk fields | Partition control only; never a predictor |
| DrivAgeBand, VehAgeBand, LogDensity | Fixed derived features created on load | No outcome information or fitted cross-split statistics |

## Limits to discuss

This historical French third-party liability extract does not establish present-day Chinese car insurance prices. It lacks a reliable time split, mileage, complete claim development and documented feature timestamps. The shared global severity ignores severity differences between drivers and heavy-tail risk. Association is not causation; geographic or rating factors can proxy other characteristics. A better global metric does not establish fairness or reliable performance for every subgroup.

## Reproduce

From the repository root, in the prepared environment:

```sh
python scripts/prepare_data.py
```

This downloads the two source files, verifies the expected version/licence and source checksums, writes the three teaching partitions, and creates instructor labels under `private/test_labels.csv.gz`. It requires internet and can take a few minutes. Do not rerun it during the student practical. Changing seed or row count creates a different exercise; keep the supplied files for shared comparisons.
