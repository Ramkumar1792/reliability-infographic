# Methodology and interpretation

## Pipeline
1. Load CSV and verify the required schema.
2. Convert required fields to numeric values and reject missing/invalid records.
3. Sort by flight cycle.
4. Calculate transparent demonstration flags and rolling means.
5. Export a review CSV and trend visualization.

## Demonstration rules
The values in `DEMO_LIMITS` are fabricated software-demo thresholds. They are not OEM limits, maintenance limits, dispatch criteria, alert thresholds or airworthiness criteria. Do not transfer them to an operational engine dataset.

## Data-quality assumptions
The sample expects one row per flight cycle and numeric fields in the documented units. The starter pipeline does not infer units, normalize across engine variants, compensate for ambient/operating conditions, or establish causal relationships.

## Interpretation
A flagged row means only that a synthetic sample crossed a demonstration rule. It does not establish a defect, root cause, unsafe condition or maintenance action. Engineering conclusions require approved technical data and qualified review.
