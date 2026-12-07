# Q2 2027 Retail Drug Authentication Trends Across Nigeria

> **Disclaimer:** This release documents the open telemetry schema, analytical pipeline, and baseline structure ahead of official licensing and live production launch. Baseline/sample records are for schema and pipeline verification and do not represent live regulatory findings.

## Executive Summary
- Nationwide schema and automated analysis pipeline structured across all six Nigerian geopolitical zones: **North-Central**, **South-East**, **South-West**, **South-South**, **North-West**, and **North-East**.
- Reproducible analysis script located at `2027-Q2/notebooks/analyze_q2.py`.
- Privacy safeguards strip vendor names, patient/user identifiers, and exact GPS coordinates.

## Charts
![Outcomes by Drug Class](charts/fig1_outcome_by_drug_class.png)

![Scan Volume by Geopolitical Zone](charts/fig2_monthly_scan_volume.png)

## Data & Methodology
See [the dataset](data/q2_2027_nigeria_scans.csv) and [DATASHEET.md](data/DATASHEET.md) for schema fields, disclaimer metadata, privacy protections, and limitations.
